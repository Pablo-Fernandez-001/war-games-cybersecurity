# FINAL BOSS 03 - worm outbreak (parallel ops)

**Difficulty D4 / Depth T3 (maximum) - ~210 min - all three teams, phased**

> *Spartan rule:* Fire spreads while you deliberate. Red and Blue fight in parallel; only together do you prove it is out.

RED and BLUE work IN PARALLEL (independent): RED finds patient zero, BLUE sizes the blast radius and picks containment. PURPLE (gated on both) proves it halts.

> **Scope and safety.** Every engine this mission drives is synthetic and loopback-only;
> nothing here is malware or reaches off your machine. Read the root `DISCLAIMER.md`.
> Attack only this range.

## How this mission is scored

You work it as **RED, then BLUE, then PURPLE** (mission 03 runs RED and BLUE in
parallel). Dependent phases are **gated**: a phase will not grade until the phases it
depends on pass. The runner prints a live checklist of what is done and what is missing.

```powershell
python .\src\labs\final-boss\mission.py 03 --brief            # brief + empty checklist
python .\src\labs\final-boss\mission.py 03 --submit answers.json
```

`answers.json` maps each phase to that team's findings: `{ "red": {...}, "blue": {...}, "purple": {...} }`.
Exit 0 and **MISSION CLEARED** only when all phases pass. The exact answer shapes are in
`surrender/SOLUTION.md` (spoiler).

## Kali toolchain (the real-world way to produce each answer)

- **Zeek / Suricata** - reconstruct the lateral-movement graph from flow data
- **GraphViz** - draw the infection tree to find the node with no inbound edge
- **nftables (concept)** - model the isolation that cuts the spread

The runner grades the *findings*, not the tool - produce them however a professional
would; the engines let you verify your result deterministically and offline.

## Phase RED - offense (can start immediately)

Find patient zero (the only host with no inbound infection edge) and reject the benign high-fan-out decoy (ADMIN).

Checklist:
- [ ] Identify patient zero
- [ ] Reject the benign fan-out decoy

## Phase BLUE - defense (can start immediately)

Size the uncontained blast radius and choose the one host whose isolation stops everything.

Checklist:
- [ ] Confirm the uncontained blast radius
- [ ] Choose the containment host

## Phase PURPLE - validation & documentation (gated: finish red, blue first)

Prove isolating patient zero halts the spread, and recommend segmentation as the durable control. (Gated on BOTH red and blue.)

Checklist:
- [ ] Prove containment halts the spread
- [ ] Recommend segmentation as the durable control

## Clear condition

`python .\src\labs\final-boss\mission.py 03 --submit answers.json` prints **MISSION
CLEARED** (exit 0): every box above checked, with no false accusations and no collateral
damage. Then write the one-page after-action (what each team did, evidence, residual risk)
- that report is your real deliverable.
