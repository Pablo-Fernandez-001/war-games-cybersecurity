# FINAL BOSS 07 - full-spectrum chain

**Difficulty D4 / Depth T3 (maximum) - ~420 min - all three teams, phased**

> *Spartan rule:* Mordor. Everything at once, no map, strict gates. Barefoot and legless - and still you walk. If you clear this, the certifications will feel like a rest.

Everything at once: phishing -> web exploit -> DMZ -> ransomware -> exfil, with a puzzle flag. Strict gates. RED breaches end to end; BLUE detects, eradicates, reconstructs; PURPLE hardens, controls, and signs off a balanced after-action.

> **Scope and safety.** Every engine this mission drives is synthetic and loopback-only;
> nothing here is malware or reaches off your machine. Read the root `DISCLAIMER.md`.
> Attack only this range.

## How this mission is scored

You work it as **RED, then BLUE, then PURPLE** (mission 03 runs RED and BLUE in
parallel). Dependent phases are **gated**: a phase will not grade until the phases it
depends on pass. The runner prints a live checklist of what is done and what is missing.

```powershell
python .\src\labs\final-boss\mission.py 07 --brief            # brief + empty checklist
python .\src\labs\final-boss\mission.py 07 --submit answers.json
```

`answers.json` maps each phase to that team's findings: `{ "red": {...}, "blue": {...}, "purple": {...} }`.
Exit 0 and **MISSION CLEARED** only when all phases pass. The exact answer shapes are in
`surrender/SOLUTION.md` (spoiler).

## Kali toolchain (the real-world way to produce each answer)

- **the full chain** - phishing triage -> sqlmap/Burp web exploit -> gateway pivot -> IR on the ransomware host -> timeline the exfil
- **CyberChef** - peel the final multi-layer puzzle flag
- **everything above** - this mission reuses every engine in the range at once

The runner grades the *findings*, not the tool - produce them however a professional
would; the engines let you verify your result deterministically and offline.

## Phase RED - offense (can start immediately)

Breach end to end: identify the BEC foothold, exploit the web app for the admin token, breach the DMZ (cross-owner 200), and recover the final puzzle flag.

Checklist:
- [ ] Social-engineering foothold identified (BEC)
- [ ] Web exploitation yields the admin token
- [ ] DMZ breached (cross-owner 200)
- [ ] Final flag recovered (puzzle chain)

## Phase BLUE - defense (gated: finish red first)

Detect the web attacks, eradicate and recover the ransomware host, and reconstruct the APT facts - all three at once.

Checklist:
- [ ] Detect the web attacks (rules pass)
- [ ] Eradicate + recover the ransomware host
- [ ] Reconstruct the APT facts

## Phase PURPLE - validation & documentation (gated: finish blue first)

Harden every layer (web fixes, DMZ 403, phishing controls) and sign off a BALANCED after-action with one lesson per team.

Checklist:
- [ ] All web fixes correct (4 classes)
- [ ] DMZ hardened (cross-owner 403)
- [ ] Phishing controls complete
- [ ] Balanced reflection: one lesson per team

## Clear condition

`python .\src\labs\final-boss\mission.py 07 --submit answers.json` prints **MISSION
CLEARED** (exit 0): every box above checked, with no false accusations and no collateral
damage. Then write the one-page after-action (what each team did, evidence, residual risk)
- that report is your real deliverable.
