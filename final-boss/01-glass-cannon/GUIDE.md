# FINAL BOSS 01 - web app breach, detect, patch

**Difficulty D4 / Depth T3 (maximum) - ~150 min - all three teams, phased**

> *Spartan rule:* A single web form is the whole kingdom's gate. Open it, then weld it shut.

RED exploits the vulnerable web app (SQLi + traversal); BLUE writes detections; PURPLE specifies the correct class-level fixes.

> **Scope and safety.** Every engine this mission drives is synthetic and loopback-only;
> nothing here is malware or reaches off your machine. Read the root `DISCLAIMER.md`.
> Attack only this range.

## How this mission is scored

You work it as **RED, then BLUE, then PURPLE** (mission 03 runs RED and BLUE in
parallel). Dependent phases are **gated**: a phase will not grade until the phases it
depends on pass. The runner prints a live checklist of what is done and what is missing.

```powershell
python .\src\labs\final-boss\mission.py 01 --brief            # brief + empty checklist
python .\src\labs\final-boss\mission.py 01 --submit answers.json
```

`answers.json` maps each phase to that team's findings: `{ "red": {...}, "blue": {...}, "purple": {...} }`.
Exit 0 and **MISSION CLEARED** only when all phases pass. The exact answer shapes are in
`surrender/SOLUTION.md` (spoiler).

## Kali toolchain (the real-world way to produce each answer)

- **Burp Suite / sqlmap** - confirm and automate the UNION-based SQLi
- **ffuf** - fuzz the file parameter for path traversal
- **Wireshark** - capture the exact malicious requests for the Blue handoff

The runner grades the *findings*, not the tool - produce them however a professional
would; the engines let you verify your result deterministically and offline.

## Phase RED - offense (can start immediately)

Exploit the live vuln-web target (lab red/32): extract the admin credential via SQLi and read the out-of-webroot secret via path traversal.

Checklist:
- [ ] Exfiltrate the admin credential via SQLi
- [ ] Reach the secret file via path traversal

## Phase BLUE - defense (gated: finish red first)

Write SIEM detection rules (web-detect) that catch every attack class with ZERO false positives.

Checklist:
- [ ] Write detection rules: catch every attack, zero false positives

## Phase PURPLE - validation & documentation (gated: finish blue first)

Specify the correct class-level fix for each of the four bugs and prove the exploit dies without breaking the feature.

Checklist:
- [ ] Fix SQLi with parameterized queries
- [ ] Fix IDOR with object-level authorization
- [ ] Fix traversal with normalize + allowlist
- [ ] Fix reflected XSS with output encoding

## Clear condition

`python .\src\labs\final-boss\mission.py 01 --submit answers.json` prints **MISSION
CLEARED** (exit 0): every box above checked, with no false accusations and no collateral
damage. Then write the one-page after-action (what each team did, evidence, residual risk)
- that report is your real deliverable.
