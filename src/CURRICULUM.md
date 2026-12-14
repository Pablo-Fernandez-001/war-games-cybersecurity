# Curriculum — from zero to red/blue/purple, and toward the hard certs

A guided path through the range for someone starting with **no** ethical-hacking
background, aiming to defend an organization, assess it (find and fix weaknesses), and
build toward the most demanding certifications. Read [`../DISCLAIMER.md`](../DISCLAIMER.md)
and [`SAFETY.md`](SAFETY.md) first. The D/T rubric is in [`RUBRIC.md`](RUBRIC.md).

> This is a self-study syllabus, not a guarantee of passing any exam. It maps practice
> to published objectives; it does not reproduce exam content or claim issuer equivalence.

## How to work the range

1. One lab at a time via `src/scripts/start-lab.ps1`. Read the `GUIDE.md`, attempt it,
   and only then open `surrender/SOLUTION.md`.
2. Keep a lab notebook: hypothesis → evidence → finding → fix → retest. This *is* the
   professional workflow and the thing exams actually reward.
3. For every offensive finding, complete the **defensive** half: detect it and fix it.
   The range is built so attack and defense are two sides of one lab.

## Stages

### Stage 0 — Foundations (no experience needed)
Terminal, repo, Docker, HTTP/JSON, reading evidence vs. asserting it.
**Labs:** red/blue/purple `00`–`05`. **Outcome:** you can navigate, read telemetry, and
write a scoped observation.

### Stage 1 — Core defense (Blue)
Triage, detection logic, event quality, incident investigation, data minimization.
**Labs:** blue `06`–`19`. **Outcome:** you can run a triage, write a detection, and lead
a tabletop. *Cert direction:* GCIH, GCIA, Blue Team Level 1/2.

### Stage 2 — Core offense (Red)
Scope, HTTP, threat modeling, input/identity/API review, static analysis, segmentation,
reporting. **Labs:** red `06`–`19`. **Outcome:** you can scope an authorized assessment,
find classes of weakness, and write a professional report. *Cert direction:* eJPT →
PNPT → OSCP groundwork.

### Stage 3 — Applied + Purple validation
Authorization matrices, multi-point verification, ambiguous evidence, DMZ assessment,
Kubernetes/cloud/AI reviews, integrated capstones. **Labs:** `20`–`29` all teams.
**Outcome:** you run the full test → detect → fix → retest loop across services.
*Cert direction:* OSCP, CRTO, GCFA, MITRE ATT&CK Defender.

### Stage 4 — Advanced extension: real-shaped offense, defense, and recovery
The full campaign across all three teams (labs `30+`):
- **Malware behavior:** ransomware recovery, worm containment, C2-beacon detection, DDoS
  defense, long-dwell APT hunt, and the red emulation plans (red 30–31, blue 30–33, purple 30–31).
- **Web exploit & patch:** attack and remediate a real vulnerable target (red 32, purple 32),
  then detect the attacks in logs (blue 35).
- **Incident response & recovery:** repair an already-compromised host — eradicate, restore,
  and **decrypt** (blue 34, red 33 compromise assessment, purple 33 eradication validation).
- **Social engineering, triage, puzzle, DMZ:** phishing defense (blue 36, purple 34), malware
  triage (red 34), a Cicada-style puzzle (red 35), and DMZ build-and-breach (red 36, purple 35).

**Outcome:** you reconstruct real-shaped incidents, attack and fix systems, recover
encrypted data, and validate every control. *Cert direction:* OSCP, OSWE, OSEP, GREM,
GXPN, GCFA, GCIH, CCRTS, and nation-grade DFIR practice.

## Certification map (direction, not equivalence)

| Goal | Certs it points toward | Range coverage |
|---|---|---|
| Entry offense | eJPT, PNPT | red 00–19 |
| Pro pentest | **OSCP (PEN-200)** | red 06–29, purple 20–29, extension red/purple |
| Advanced offense / evasion | **OSEP (PEN-300)**, GXPN, CRTO | red 19, 25, 29, 30–31 |
| Web exploitation | **OSWE (WEB-300)** | api-lab, dmz-range (*web exploit/patch service: wave 2*) |
| Exploit dev | **OSED (EXP-301)** | red 14, 26 (static analysis) → *wave 2 crash/triage labs* |
| Defense / IR | GCIH, GCIA, **GCFA**, BTL1/2 | blue 00–33 |
| Malware/forensics | **GREM** (behavioral) | malware-range, blue 30–33 |
| Red teaming | **CCRTS**, CRTO | red 25, 29, 30–31 |
| Governance/strategy | CISSP | reporting, risk, DATA_POLICY, this curriculum |

See [`CERTIFICATIONS.md`](CERTIFICATIONS.md) for issuer sources and coverage gaps.

## Reporting and disclosure (do this from day one)

Every finding ends in a report: **scope, evidence, impact, severity (CVSS), remediation,
retest**. Practice the executive summary and the technical write-up separately. For real
software, follow **coordinated disclosure**: report privately to the vendor or via a
bug-bounty platform (e.g. HackerOne, Bugcrowd), request a CVE through a CNA when
warranted, and never publish a working exploit against systems that are still unpatched.
The range's capstones (`18`, `24`, `29`, and the extension labs) all require a report.

## Roadmap — status

Built so far: 90 core labs + **20 advanced extension labs** across seven delivered waves.

- **Wave 1 — Malware-behavior campaign (DELIVERED):** ransomware, worm, beacon, DDoS, APT.
- **Wave 2 — Web exploitation & patch (DELIVERED):** `src/labs/vuln-web/` — real SQLi,
  IDOR, path traversal, reflected injection; red 32 exploits, purple 32 patches.
- **Wave 3 — SOC detection (DELIVERED):** `src/labs/web-detect/` — blue 35 writes SIEM
  rules that catch the web attacks in logs with no false positives.
- **Wave 4 — Incident response & recovery (DELIVERED):** `src/labs/compromised-host/` —
  repair an already-breached host and decrypt locked files (blue 34, red 33, purple 33).
- **Wave 5 — Social-engineering defense (DELIVERED):** `src/labs/phishing/` — analyze
  phishing and design controls (blue 36, purple 34); analysis only, no kits.
- **Wave 6 — Malware triage & puzzle (DELIVERED):** `src/labs/triage/` (red 34) and
  `src/labs/puzzle/` (red 35, a Cicada-style chain).
- **Wave 7 — DMZ build-and-breach (DELIVERED):** red 36 breaches the segmented DMZ,
  purple 35 validates the hardening (reuses `src/labs/dmz-range/`).

- **Blue IOC cataloguing (DELIVERED):** `src/labs/compromised-host/detect.py` — blue 37
  builds one IOC catalog detecting every compromised host with zero false positives.
- **THE FINAL BOSS (DELIVERED):** `src/labs/final-boss/mission.py` + `final-boss/00..07` —
  eight escalating D4/T3 missions worked as red + blue + purple in gated phases. The
  capstone that confirms all three disciplines at once.

Every wave shipped verified (self-check tests + a Surrender solution). Future ideas:
crash-triage/exploit-dev fundamentals (OSED) and a cloud-attack range.
