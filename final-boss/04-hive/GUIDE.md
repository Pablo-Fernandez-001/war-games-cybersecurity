# FINAL BOSS 04 - botnet and C2

**Difficulty D4 / Depth T3 (maximum) - ~240 min - all three teams, phased**

> *Spartan rule:* The hive beats like a clock. Hear the rhythm the noise hides, then silence it.

RED maps the C2 and beacon; BLUE eradicates the bot; PURPLE validates the block and that detection beats the NTP near-miss.

> **Scope and safety.** Every engine this mission drives is synthetic and loopback-only;
> nothing here is malware or reaches off your machine. Read the root `DISCLAIMER.md`.
> Attack only this range.

## How this mission is scored

You work it as **RED, then BLUE, then PURPLE** (mission 03 runs RED and BLUE in
parallel). Dependent phases are **gated**: a phase will not grade until the phases it
depends on pass. The runner prints a live checklist of what is done and what is missing.

```powershell
python .\src\labs\final-boss\mission.py 04 --brief            # brief + empty checklist
python .\src\labs\final-boss\mission.py 04 --submit answers.json
```

`answers.json` maps each phase to that team's findings: `{ "red": {...}, "blue": {...}, "purple": {...} }`.
Exit 0 and **MISSION CLEARED** only when all phases pass. The exact answer shapes are in
`surrender/SOLUTION.md` (spoiler).

## Kali toolchain (the real-world way to produce each answer)

- **RITA / Zeek** - beacon analysis - period and jitter over the capture window
- **Wireshark I/O graphs** - separate the ~60s C2 from the 64s NTP near-miss
- **pi-hole / DNS sink (concept)** - model blocking the C2 destination

The runner grades the *findings*, not the tool - produce them however a professional
would; the engines let you verify your result deterministically and offline.

## Phase RED - offense (can start immediately)

Identify the C2 destination and measure the ~60s beacon period, distinguishing it from the NTP decoy.

Checklist:
- [ ] Identify the C2 destination
- [ ] Measure the beacon period (~60s)

## Phase BLUE - defense (gated: finish red first)

Eradicate the bot end to end: process, persistence, BOTH C2 channels, and re-enable the firewall.

Checklist:
- [ ] Eradicate the bot: process, persistence, both C2 channels, firewall

## Phase PURPLE - validation & documentation (gated: finish blue first)

Validate the C2 block and that detection keys on period/jitter/byte-size, not destination alone.

Checklist:
- [ ] Block the C2 destination
- [ ] Detection distinguishes C2 from the NTP near-miss

## Clear condition

`python .\src\labs\final-boss\mission.py 04 --submit answers.json` prints **MISSION
CLEARED** (exit 0): every box above checked, with no false accusations and no collateral
damage. Then write the one-page after-action (what each team did, evidence, residual risk)
- that report is your real deliverable.
