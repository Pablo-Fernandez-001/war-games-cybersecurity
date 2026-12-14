# FINAL BOSS 02 - DMZ intrusion

**Difficulty D4 / Depth T3 (maximum) - ~180 min - all three teams, phased**

> *Spartan rule:* The wall hid the keep's door; it did not lock it. Walk in, then make the lock real.

RED reaches the private API through the gateway; BLUE correlates the hardened reference; PURPLE validates segmentation + authorization.

> **Scope and safety.** Every engine this mission drives is synthetic and loopback-only;
> nothing here is malware or reaches off your machine. Read the root `DISCLAIMER.md`.
> Attack only this range.

## How this mission is scored

You work it as **RED, then BLUE, then PURPLE** (mission 03 runs RED and BLUE in
parallel). Dependent phases are **gated**: a phase will not grade until the phases it
depends on pass. The runner prints a live checklist of what is done and what is missing.

```powershell
python .\src\labs\final-boss\mission.py 02 --brief            # brief + empty checklist
python .\src\labs\final-boss\mission.py 02 --submit answers.json
```

`answers.json` maps each phase to that team's findings: `{ "red": {...}, "blue": {...}, "purple": {...} }`.
Exit 0 and **MISSION CLEARED** only when all phases pass. The exact answer shapes are in
`surrender/SOLUTION.md` (spoiler).

## Kali toolchain (the real-world way to produce each answer)

- **nmap** - map the only published surface (the gateway) and prove the API has no port
- **curl / Burp** - pivot through the gateway to the private API and force the cross-owner read
- **mitmproxy** - compare practice vs hardened-reference responses side by side

The runner grades the *findings*, not the tool - produce them however a professional
would; the engines let you verify your result deterministically and offline.

## Phase RED - offense (can start immediately)

Through the DMZ gateway reach the unpublished private API and demonstrate the cross-owner (broken object-level authorization) read.

Checklist:
- [ ] Reach the private API through the gateway (cross-owner read)
- [ ] Document the breach path client -> gateway -> internal API

## Phase BLUE - defense (gated: finish red first)

Correlate that the hardened reference denies the identical request, confirming the fix.

Checklist:
- [ ] Correlate the hardened reference denies the same request (403)

## Phase PURPLE - validation & documentation (gated: finish blue first)

Validate the triad: cross-owner denied, owner preserved, backend still unpublished - segmentation is NOT access control.

Checklist:
- [ ] Cross-owner denied on reference
- [ ] Owner access preserved
- [ ] Backend remains unpublished

## Clear condition

`python .\src\labs\final-boss\mission.py 02 --submit answers.json` prints **MISSION
CLEARED** (exit 0): every box above checked, with no false accusations and no collateral
damage. Then write the one-page after-action (what each team did, evidence, residual risk)
- that report is your real deliverable.
