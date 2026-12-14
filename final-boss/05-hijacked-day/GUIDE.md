# FINAL BOSS 05 - long-dwell APT

**Difficulty D4 / Depth T3 (maximum) - ~300 min - all three teams, phased**

> *Spartan rule:* Seventeen days they lived in your walls. Reconstruct every step, or they return tomorrow. This is the proving ground.

The centerpiece DFIR. RED emulates the APT kill chain; BLUE reconstructs it and extracts IOCs; PURPLE validates detection and names the dwell-enabling gap.

> **Scope and safety.** Every engine this mission drives is synthetic and loopback-only;
> nothing here is malware or reaches off your machine. Read the root `DISCLAIMER.md`.
> Attack only this range.

## How this mission is scored

You work it as **RED, then BLUE, then PURPLE** (mission 03 runs RED and BLUE in
parallel). Dependent phases are **gated**: a phase will not grade until the phases it
depends on pass. The runner prints a live checklist of what is done and what is missing.

```powershell
python .\src\labs\final-boss\mission.py 05 --brief            # brief + empty checklist
python .\src\labs\final-boss\mission.py 05 --submit answers.json
```

`answers.json` maps each phase to that team's findings: `{ "red": {...}, "blue": {...}, "purple": {...} }`.
Exit 0 and **MISSION CLEARED** only when all phases pass. The exact answer shapes are in
`surrender/SOLUTION.md` (spoiler).

## Kali toolchain (the real-world way to produce each answer)

- **Volatility 3 + plaso** - build the super-timeline across EDR, auth, netflow and DNS
- **YARA + Sigma** - turn the kill-chain facts into portable detections
- **jq / pandas** - pivot the multi-source telemetry to find the dwell window

The runner grades the *findings*, not the tool - produce them however a professional
would; the engines let you verify your result deterministically and offline.

## Phase RED - offense (can start immediately)

Emulate and state the APT kill chain: initial-access host, persistence mechanism, exfil destination, and the dwell time in days.

Checklist:
- [ ] Initial access host
- [ ] Persistence mechanism
- [ ] Exfiltration destination
- [ ] Dwell time (days)

## Phase BLUE - defense (gated: finish red first)

Reconstruct the chain from noisy multi-source telemetry and extract IOCs (incl. the exfil destination and the scheduled task).

Checklist:
- [ ] Reconstruct the kill chain (host + dwell match)
- [ ] Extract IOCs incl. exfil dest and persistence

## Phase PURPLE - validation & documentation (gated: finish blue first)

Validate the detection fires on the chain and name the control gap (no scheduled-task alerting, no egress baseline) that enabled 17-day dwell.

Checklist:
- [ ] Validate detection fires on the chain
- [ ] Name the control gap that enabled 17-day dwell

## Clear condition

`python .\src\labs\final-boss\mission.py 05 --submit answers.json` prints **MISSION
CLEARED** (exit 0): every box above checked, with no false accusations and no collateral
damage. Then write the one-page after-action (what each team did, evidence, residual risk)
- that report is your real deliverable.
