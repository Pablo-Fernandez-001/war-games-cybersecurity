# FINAL BOSS 06 - social engineering to ransomware

**Difficulty D4 / Depth T3 (maximum) - ~330 min - all three teams, phased**

> *Spartan rule:* The enemy knocks politely and you open the gate. Read the lie, then build the gate that reads it for you.

RED analyzes the phishing and triages the payload; BLUE eradicates/recovers and lists true capabilities; PURPLE designs the control program.

> **Scope and safety.** Every engine this mission drives is synthetic and loopback-only;
> nothing here is malware or reaches off your machine. Read the root `DISCLAIMER.md`.
> Attack only this range.

## How this mission is scored

You work it as **RED, then BLUE, then PURPLE** (mission 03 runs RED and BLUE in
parallel). Dependent phases are **gated**: a phase will not grade until the phases it
depends on pass. The runner prints a live checklist of what is done and what is missing.

```powershell
python .\src\labs\final-boss\mission.py 06 --brief            # brief + empty checklist
python .\src\labs\final-boss\mission.py 06 --submit answers.json
```

`answers.json` maps each phase to that team's findings: `{ "red": {...}, "blue": {...}, "purple": {...} }`.
Exit 0 and **MISSION CLEARED** only when all phases pass. The exact answer shapes are in
`surrender/SOLUTION.md` (spoiler).

## Kali toolchain (the real-world way to produce each answer)

- **Thunderbird + headers** - analyze the lookalike domain and reply-to mismatch
- **oletools / CyberChef** - inspect the synthetic attachment safely
- **Sigma** - author mail-gateway detections for the pretext

The runner grades the *findings*, not the tool - produce them however a professional
would; the engines let you verify your result deterministically and offline.

## Phase RED - offense (can start immediately)

Classify which emails are phishing and triage the dropped sample's family (ransomware) from its behavior.

Checklist:
- [ ] Classify the phishing emails
- [ ] Triage the dropped sample's family

## Phase BLUE - defense (gated: finish red first)

Eradicate and recover the resulting ransomware host, and list the sample's TRUE capabilities without over-claiming propagation.

Checklist:
- [ ] Eradicate and recover the ransomware host
- [ ] List the sample's true capabilities (no over-claim)

## Phase PURPLE - validation & documentation (gated: finish blue first)

Design the full control program (DMARC/SPF/DKIM, URL + attachment sandboxing, phishing-resistant MFA, reporting, training).

Checklist:
- [ ] Design the full control program (all required controls)

## Clear condition

`python .\src\labs\final-boss\mission.py 06 --submit answers.json` prints **MISSION
CLEARED** (exit 0): every box above checked, with no false accusations and no collateral
damage. Then write the one-page after-action (what each team did, evidence, residual risk)
- that report is your real deliverable.
