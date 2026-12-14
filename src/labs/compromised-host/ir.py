"""Remediate and grade a compromised synthetic host (incident response + recovery).

Imports `host.py` in-process; it never touches the network or your real files — it
mutates an in-memory model of the infected host and checks the result.

  python ir.py <scenario> --show                 # print the infected snapshot
  python ir.py <scenario> --plan plan.json       # Blue/Purple: remediate + recover
  python ir.py <scenario> --assess answers.json  # Red: compromise assessment + decrypt

Exit 0 = objective met, 1 = not met.
"""

import argparse
import json
import sys

from host import build_host, decrypt_config, derive_key, public_host, xor_bytes


def _result(passed, lines):
    print("\n".join(lines))
    print("PASS" if passed else "FAIL")
    return 0 if passed else 1


def malicious_ids(state):
    ids = set()
    for proc in state["processes"]:
        if proc.get("_malicious"):
            ids.add("pid:%d" % proc["pid"])
    for item in state["persistence"]:
        if item.get("_malicious"):
            ids.add("persist:" + item["id"])
    for conn in state["connections"]:
        if conn.get("_malicious"):
            ids.add("conn:" + conn["id"])
    for entry in state["hosts_file"]:
        if entry.get("_malicious"):
            ids.add("hosts:" + entry["domain"])
    for name, enabled in state["defenses"].items():
        if not enabled:
            ids.add("defense:" + name)
    return ids


def remediate(state, plan):
    """Apply a remediation plan; return (passed, report lines)."""
    legit_pids = {p["pid"] for p in state["processes"] if not p.get("_malicious")}
    mal_pids = {p["pid"] for p in state["processes"] if p.get("_malicious")}
    legit_persist = {p["id"] for p in state["persistence"] if not p.get("_malicious")}
    mal_persist = {p["id"] for p in state["persistence"] if p.get("_malicious")}
    mal_conn = {c["id"] for c in state["connections"] if c.get("_malicious")}
    tampered = any(h.get("_malicious") for h in state["hosts_file"])
    disabled = {k for k, v in state["defenses"].items() if not v}

    killed = set(plan.get("kill_pids", []))
    removed = set(plan.get("remove_persistence", []))
    blocked = set(plan.get("block_connections", []))
    enabled = set(plan.get("enable_defenses", []))

    missed = []
    missed += [f"process {p}" for p in sorted(mal_pids - killed)]
    missed += [f"persistence {p}" for p in sorted(mal_persist - removed)]
    missed += [f"connection {c}" for c in sorted(mal_conn - blocked)]
    missed += [f"defense {d}" for d in sorted(disabled - enabled)]
    if tampered and not plan.get("restore_hosts"):
        missed.append("hosts file not restored")

    collateral = []
    collateral += [f"killed legit pid {p}" for p in sorted(killed & legit_pids)]
    collateral += [f"removed legit persistence {p}" for p in sorted(removed & legit_persist)]

    recovered = True
    if state["files"]:
        key_hex = plan.get("decrypt_key", "")
        try:
            key = bytes.fromhex(key_hex)
        except ValueError:
            key = b""
        truth = build_host(state["scenario"])["_ground_truth"]["plaintext"]
        for item in state["files"]:
            plain = xor_bytes(bytes.fromhex(item["cipher_hex"]), key).decode("utf-8", "replace") if key else ""
            if plain != truth[item["name"]]:
                recovered = False

    lines = []
    lines.append("missed IOCs: " + (", ".join(missed) if missed else "none"))
    lines.append("collateral damage: " + (", ".join(collateral) if collateral else "none"))
    if state["files"]:
        lines.append("files recovered (decrypted): " + ("yes" if recovered else "no"))
    passed = not missed and not collateral and recovered
    return passed, lines


def grade_plan(args):
    state = build_host(args.scenario)
    with open(args.plan, encoding="utf-8") as handle:
        plan = json.load(handle)
    passed, lines = remediate(state, plan)
    return _result(passed, lines)


def grade_assess(args):
    state = build_host(args.scenario)
    truth = build_host(args.scenario)["_ground_truth"]
    with open(args.assess, encoding="utf-8") as handle:
        answer = json.load(handle)
    found = set(answer.get("footholds", []))
    real = malicious_ids(state)
    missed = real - found
    false_pos = found - real
    lines = [
        "footholds missed: " + (", ".join(sorted(missed)) or "none"),
        "false accusations: " + (", ".join(sorted(false_pos)) or "none"),
    ]
    config_ok = True
    if "config_plain" in truth:
        submitted = answer.get("config_plaintext", "")
        config_ok = submitted == truth["config_plain"]
        lines.append("config decrypted: " + ("correct" if config_ok else "incorrect"))
    passed = not missed and not false_pos and config_ok
    return _result(passed, lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("scenario", choices=("ransomware", "trojan", "botnet", "worm"))
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--show", action="store_true")
    group.add_argument("--plan")
    group.add_argument("--assess")
    args = parser.parse_args()
    if args.show:
        print(json.dumps(public_host(args.scenario), indent=2, sort_keys=True))
        return
    if args.plan:
        sys.exit(grade_plan(args))
    sys.exit(grade_assess(args))


if __name__ == "__main__":
    main()
