"""FINAL BOSS - integrated red + blue + purple missions with phase gates.

Eight escalating missions (00..07). Each is worked as all three teams in phases:
RED breaches/assesses, BLUE detects/eradicates/recovers, PURPLE validates/documents.
Dependent phases are GATED: a phase does not grade until the phases it depends on
pass. Every mission prints a CHECKLIST of what is required and what you got right.

It reuses the range's own engines in-process (no live services needed to grade):
nothing here is malware or reaches off the machine.

  python mission.py --list
  python mission.py 05 --brief              # the mission brief + the checklist skeleton
  python mission.py 05 --submit answers.json

answers.json maps phase -> that team's findings, e.g.
  {"red": {...}, "blue": {...}, "purple": {...}}
Exit 0 = mission cleared (all phases pass), 1 = not yet.
"""

import argparse
import json
import sys
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
for _d in ("malware-range", "compromised-host", "vuln-web", "web-detect", "phishing", "triage", "puzzle"):
    sys.path.insert(0, str(LABS / _d))

import simulator as mr          # noqa: E402  malware-range
import host as ch               # noqa: E402  compromised-host model
import ir as chir               # noqa: E402  compromised-host remediation grader
import app as vw                # noqa: E402  vuln-web constants
import web_log as wd            # noqa: E402  web-detect grader
import phishing as ph           # noqa: E402
import triage as tr             # noqa: E402
import puzzle as pz             # noqa: E402

# ---- ground-truth constants pulled from the engines -------------------------
RANSOM_SEED = "3f91a2c7d05e4b16"
RANSOM_KEY = ch.derive_key(RANSOM_SEED).hex()
RANSOM_FOOTHOLDS = chir.malicious_ids(ch.build_host("ransomware"))
BOTNET_FOOTHOLDS = chir.malicious_ids(ch.build_host("botnet"))
ADMIN_TOKEN = dict((u[0], u[1]) for u in vw.USERS)["admin"]
SECRET_FLAG_MARK = "SYNTHETIC-FLAG-7a1c9e2b"
BEACON_C2 = mr.build_scenario("beacon")["_ground_truth"]["c2_dst"]
APT = mr.build_scenario("apt")["_ground_truth"]
WORM_PZ = mr.build_scenario("worm")["_ground_truth"]["patient_zero"]
PHISH_SET = ph._ground_phishing()
CONTROLS = ph.REQUIRED_CONTROLS
TRIAGE_CAPS = tr.CAPABILITIES
PUZZLE_FLAG = pz.FLAG

RANSOM_PLAN = {"kill_pids": [4821], "remove_persistence": ["run-updatesync"],
               "block_connections": ["c1"], "restore_hosts": True,
               "enable_defenses": ["realtime_protection"], "decrypt_key": RANSOM_KEY}
BOTNET_PLAN = {"kill_pids": [2075], "remove_persistence": ["run-botclient"],
               "block_connections": ["b1", "b2"], "restore_hosts": True,
               "enable_defenses": ["firewall"]}
WEB_RULES = ["union select", "' or '", "../", "<script"]


def _set(x):
    return set(x or [])


def _anykw(text, keywords):
    low = (text or "").lower()
    return any(k in low for k in keywords)


def _remediate_ok(scenario, plan):
    return chir.remediate(ch.build_host(scenario), plan or {})[0]


# ---- phase graders: each returns (passed, [(label, ok, detail), ...]) -------
def chk(items):
    return all(ok for _, ok, _ in items), items


# Mission 00 - ransomware on one host
def m00_red(a):
    return chk([
        ("Enumerate every foothold (no false accusations)",
         _set(a.get("footholds")) == RANSOM_FOOTHOLDS, f"expected {sorted(RANSOM_FOOTHOLDS)}"),
        ("Recover the encryption key seed from telemetry",
         a.get("seed") == RANSOM_SEED, "in the malicious process commandline"),
    ])


def m00_blue(a):
    ok = _remediate_ok("ransomware", a.get("plan"))
    return chk([("Eradicate, restore defenses, and DECRYPT all files (clean + recovered)",
                 ok, "ir.remediate must report no missed, no collateral, files recovered")])


def m00_purple(a):
    cf = not _remediate_ok("ransomware", a.get("counterfactual"))
    gap = _anykw(a.get("control_gap"), ("backup", "realtime", "real-time", "immutable"))
    return chk([
        ("Prove an incomplete plan FAILS validation", cf, "submit a plan missing a step"),
        ("Name the root-cause control gap", gap, "offline/immutable backups or disabled AV"),
    ])


# Mission 01 - web breach
def m01_red(a):
    return chk([
        ("Exfiltrate the admin credential via SQLi", a.get("admin_token") == ADMIN_TOKEN, ""),
        ("Reach the secret file via path traversal", SECRET_FLAG_MARK in (a.get("flag") or ""), ""),
    ])


def m01_blue(a):
    ok = wd.grade(a.get("rules", []))[0]
    return chk([("Write detection rules: catch every attack, zero false positives", ok, "")])


def m01_purple(a):
    fixes = " ".join(a.get("fixes", [])).lower()
    return chk([
        ("Fix SQLi with parameterized queries", "parameter" in fixes, ""),
        ("Fix IDOR with object-level authorization", _anykw(fixes, ("authoriz", "ownership", "owner")), ""),
        ("Fix traversal with normalize + allowlist", _anykw(fixes, ("normal", "allowlist", "canonical")), ""),
        ("Fix reflected XSS with output encoding", _anykw(fixes, ("escap", "encod")), ""),
    ])


# Mission 02 - DMZ intrusion
def m02_red(a):
    return chk([
        ("Reach the private API through the gateway (cross-owner read)",
         a.get("practice_status") == 200, "practice returns 200 for cross-owner"),
        ("Document the breach path client -> gateway -> internal API",
         _anykw(a.get("path"), ("gateway",)) and _anykw(a.get("path"), ("api", "internal")), ""),
    ])


def m02_blue(a):
    return chk([("Correlate the hardened reference denies the same request (403)",
                 a.get("reference_status") == 403, "")])


def m02_purple(a):
    return chk([
        ("Cross-owner denied on reference", a.get("cross_owner_denied") == 403, ""),
        ("Owner access preserved", a.get("owner_preserved") == 200, ""),
        ("Backend remains unpublished", a.get("backend_unpublished") is True, ""),
    ])


# Mission 03 - worm outbreak (red & blue parallel, purple gated on both)
def m03_red(a):
    return chk([
        ("Identify patient zero", a.get("patient_zero") == WORM_PZ, ""),
        ("Reject the benign fan-out decoy", (a.get("decoy") or "").upper() == "ADMIN", ""),
    ])


def m03_blue(a):
    full = len(mr.spread(mr.WORM_EDGES))
    return chk([
        ("Confirm the uncontained blast radius", a.get("infected_count") == full, f"= {full}"),
        ("Choose the containment host", a.get("contain") == WORM_PZ, ""),
    ])


def m03_purple(a):
    halted = len(mr.spread(mr.WORM_EDGES, contained={a.get("contain")})) <= 1
    return chk([
        ("Prove containment halts the spread", halted, "isolating patient zero -> 0 infected"),
        ("Recommend segmentation as the durable control", _anykw(a.get("control"), ("segment",)), ""),
    ])


# Mission 04 - botnet + C2
def m04_red(a):
    period = a.get("beacon_period", 0)
    return chk([
        ("Identify the C2 destination", a.get("c2") == BEACON_C2, ""),
        ("Measure the beacon period (~60s)", 55 <= period <= 65, ""),
    ])


def m04_blue(a):
    return chk([("Eradicate the bot: process, persistence, both C2 channels, firewall",
                 _remediate_ok("botnet", a.get("plan")), "both b1 and b2 must be blocked")])


def m04_purple(a):
    return chk([
        ("Block the C2 destination", a.get("block_c2") == BEACON_C2, ""),
        ("Detection distinguishes C2 from the NTP near-miss", _anykw(a.get("detection"), ("period", "jitter", "byte")), ""),
    ])


# Mission 05 - Hijacked Day: APT (the long-dwell DFIR centerpiece)
def m05_red(a):
    return chk([
        ("Initial access host", a.get("initial_access_host") == APT["initial_access_host"], ""),
        ("Persistence mechanism", a.get("persistence_mechanism") == APT["persistence_mechanism"], ""),
        ("Exfiltration destination", a.get("exfil_dest") == APT["exfil_dest"], ""),
        ("Dwell time (days)", a.get("dwell_days") == APT["dwell_days"], ""),
    ])


def m05_blue(a):
    iocs = " ".join(a.get("iocs", [])).lower()
    return chk([
        ("Reconstruct the kill chain (host + dwell match)",
         a.get("initial_access_host") == APT["initial_access_host"] and a.get("dwell_days") == APT["dwell_days"], ""),
        ("Extract IOCs incl. exfil dest and persistence",
         APT["exfil_dest"] in iocs and _anykw(iocs, ("scheduled", "task", "updatesync")), ""),
    ])


def m05_purple(a):
    return chk([
        ("Validate detection fires on the chain", a.get("detection_validated") is True, ""),
        ("Name the control gap that enabled 17-day dwell",
         _anykw(a.get("control_gap"), ("scheduled", "task", "egress", "baseline")), ""),
    ])


# Mission 06 - social engineering -> ransomware
def m06_red(a):
    return chk([
        ("Classify the phishing emails", _set(a.get("phishing")) == PHISH_SET, f"expected {sorted(PHISH_SET)}"),
        ("Triage the dropped sample's family", (a.get("family") or "").lower() == tr.FAMILY, ""),
    ])


def m06_blue(a):
    return chk([
        ("Eradicate and recover the ransomware host", _remediate_ok("ransomware", a.get("plan")), ""),
        ("List the sample's true capabilities (no over-claim)", _set(a.get("capabilities")) == TRIAGE_CAPS, ""),
    ])


def m06_purple(a):
    return chk([("Design the full control program (all required controls)",
                 CONTROLS.issubset(_set(a.get("controls"))), f"need {sorted(CONTROLS)}")])


# Mission 07 - MORDOR: full-spectrum chain
def m07_red(a):
    return chk([
        ("Social-engineering foothold identified (BEC)", "e2" in _set(a.get("phishing")), ""),
        ("Web exploitation yields the admin token", a.get("admin_token") == ADMIN_TOKEN, ""),
        ("DMZ breached (cross-owner 200)", a.get("dmz_status") == 200, ""),
        ("Final flag recovered (puzzle chain)", a.get("flag") == PUZZLE_FLAG, ""),
    ])


def m07_blue(a):
    return chk([
        ("Detect the web attacks (rules pass)", wd.grade(a.get("rules", []))[0], ""),
        ("Eradicate + recover the ransomware host", _remediate_ok("ransomware", a.get("plan")), ""),
        ("Reconstruct the APT facts", a.get("exfil_dest") == APT["exfil_dest"] and a.get("dwell_days") == APT["dwell_days"], ""),
    ])


def m07_purple(a):
    fixes = " ".join(a.get("fixes", [])).lower()
    return chk([
        ("All web fixes correct (4 classes)",
         "parameter" in fixes and _anykw(fixes, ("authoriz", "owner")) and _anykw(fixes, ("normal", "allowlist")) and _anykw(fixes, ("escap", "encod")), ""),
        ("DMZ hardened (cross-owner 403)", a.get("dmz_hardened") == 403, ""),
        ("Phishing controls complete", CONTROLS.issubset(_set(a.get("controls"))), ""),
        ("Balanced reflection: one lesson per team", len(a.get("lessons", {})) >= 3, "red/blue/purple each"),
    ])


MISSIONS = [
    {"id": "00", "title": "First Blood - ransomware on one host",
     "brief": "A workstation is locked. RED assesses the foothold and recovers the key; "
              "BLUE eradicates and decrypts; PURPLE proves the fix and names the gap.",
     "phases": [("red", m00_red, []), ("blue", m00_blue, ["red"]), ("purple", m00_purple, ["blue"])]},
    {"id": "01", "title": "Glass Cannon - web app breach, detect, patch",
     "brief": "RED exploits the vulnerable web app (SQLi + traversal); BLUE writes detections; "
              "PURPLE specifies the correct class-level fixes.",
     "phases": [("red", m01_red, []), ("blue", m01_blue, ["red"]), ("purple", m01_purple, ["blue"])]},
    {"id": "02", "title": "Siege - DMZ intrusion",
     "brief": "RED reaches the private API through the gateway; BLUE correlates the hardened "
              "reference; PURPLE validates segmentation + authorization.",
     "phases": [("red", m02_red, []), ("blue", m02_blue, ["red"]), ("purple", m02_purple, ["blue"])]},
    {"id": "03", "title": "Wildfire - worm outbreak (parallel ops)",
     "brief": "RED and BLUE work IN PARALLEL (independent): RED finds patient zero, BLUE sizes "
              "the blast radius and picks containment. PURPLE (gated on both) proves it halts.",
     "phases": [("red", m03_red, []), ("blue", m03_blue, []), ("purple", m03_purple, ["red", "blue"])]},
    {"id": "04", "title": "Hive - botnet and C2",
     "brief": "RED maps the C2 and beacon; BLUE eradicates the bot; PURPLE validates the block "
              "and that detection beats the NTP near-miss.",
     "phases": [("red", m04_red, []), ("blue", m04_blue, ["red"]), ("purple", m04_purple, ["blue"])]},
    {"id": "05", "title": "Hijacked Day - long-dwell APT",
     "brief": "The centerpiece DFIR. RED emulates the APT kill chain; BLUE reconstructs it and "
              "extracts IOCs; PURPLE validates detection and names the dwell-enabling gap.",
     "phases": [("red", m05_red, []), ("blue", m05_blue, ["red"]), ("purple", m05_purple, ["blue"])]},
    {"id": "06", "title": "Trojan Horse - social engineering to ransomware",
     "brief": "RED analyzes the phishing and triages the payload; BLUE eradicates/recovers and "
              "lists true capabilities; PURPLE designs the control program.",
     "phases": [("red", m06_red, []), ("blue", m06_blue, ["red"]), ("purple", m06_purple, ["blue"])]},
    {"id": "07", "title": "MORDOR - full-spectrum chain",
     "brief": "Everything at once: phishing -> web exploit -> DMZ -> ransomware -> exfil, with a "
              "puzzle flag. Strict gates. RED breaches end to end; BLUE detects, eradicates, "
              "reconstructs; PURPLE hardens, controls, and signs off a balanced after-action.",
     "phases": [("red", m07_red, []), ("blue", m07_blue, ["red"]), ("purple", m07_purple, ["blue"])]},
]
MISSION_BY_ID = {m["id"]: m for m in MISSIONS}


def run_mission(mission, submission):
    results = {}
    order = []
    for team, grader, deps in mission["phases"]:
        deps_ok = all(results.get(d, {}).get("passed") for d in deps)
        if not deps_ok:
            results[team] = {"locked": True, "passed": False, "items": [], "deps": deps}
        else:
            passed, items = grader(submission.get(team, {}))
            results[team] = {"locked": False, "passed": passed, "items": items, "deps": deps}
        order.append(team)
    cleared = all(results[t]["passed"] for t in order)
    return cleared, order, results


def print_checklist(mission, order, results):
    print(f"=== FINAL BOSS {mission['id']} - {mission['title']} ===")
    for team in order:
        r = results[team]
        if r["locked"]:
            status = f"LOCKED (finish: {', '.join(r['deps'])})"
        else:
            status = "PASS" if r["passed"] else "FAIL"
        print(f"\n[{team.upper()}] {status}")
        for label, ok, detail in r["items"]:
            box = "[x]" if ok else "[ ]"
            tail = "" if ok or not detail else f"  <- {detail}"
            print(f"  {box} {label}{tail}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("mission", nargs="?", help="mission id, e.g. 05")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--brief", action="store_true")
    parser.add_argument("--submit")
    args = parser.parse_args()

    if args.list or not args.mission:
        for m in MISSIONS:
            print(f"{m['id']}  {m['title']}")
        return

    mission = MISSION_BY_ID.get(args.mission)
    if not mission:
        print(f"No such mission: {args.mission}")
        sys.exit(2)

    if args.submit:
        with open(args.submit, encoding="utf-8-sig") as handle:  # tolerate a Windows BOM
            submission = json.load(handle)
    else:
        submission = {}  # --brief / no file: show the empty checklist skeleton

    if args.brief or not args.submit:
        print(mission["brief"] + "\n")
    cleared, order, results = run_mission(mission, submission)
    print_checklist(mission, order, results)
    print("\n" + ("MISSION CLEARED" if cleared else "MISSION NOT CLEARED"))
    sys.exit(0 if cleared else 1)


if __name__ == "__main__":
    main()
