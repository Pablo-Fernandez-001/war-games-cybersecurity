# FINAL BOSS 00 - ransomware on one host

**Difficulty D4 / Depth T3 (maximum) - ~120 min - all three teams, phased**

> *Spartan rule:* One locked host. If you cannot cleanly recover one machine, you cannot recover a fleet.

A workstation is locked. RED assesses the foothold and recovers the key; BLUE eradicates and decrypts; PURPLE proves the fix and names the gap.

> **Scope and safety.** Every engine this mission drives is synthetic and loopback-only;
> nothing here is malware or reaches off your machine. Read the root `DISCLAIMER.md`.
> Attack only this range.

## How this mission is scored

You work it as **RED, then BLUE, then PURPLE** (mission 03 runs RED and BLUE in
parallel). Dependent phases are **gated**: a phase will not grade until the phases it
depends on pass. The runner prints a live checklist of what is done and what is missing.

```powershell
python .\src\labs\final-boss\mission.py 00 --brief            # brief + empty checklist
python .\src\labs\final-boss\mission.py 00 --submit answers.json
```

`answers.json` maps each phase to that team's findings: `{ "red": {...}, "blue": {...}, "purple": {...} }`.
Exit 0 and **MISSION CLEARED** only when all phases pass. The exact answer shapes are in
`surrender/SOLUTION.md` (spoiler).

## Kali toolchain (the real-world way to produce each answer)

- **Volatility 3** - carve the malicious process and its command line from a memory image
- **YARA** - write a rule for the dropper from its strings
- **Autopsy / plaso** - build the filesystem timeline of the encryption burst

The runner grades the *findings*, not the tool - produce them however a professional
would; the engines let you verify your result deterministically and offline.

## Phase RED - offense (can start immediately)

Treat it as a compromise assessment: enumerate every foothold (process, persistence, C2, hosts-file, disabled defense) and recover the key seed the dropper leaked in its command line.

Checklist:
- [ ] Enumerate every foothold (no false accusations)
- [ ] Recover the encryption key seed from telemetry

## Phase BLUE - defense (gated: finish red first)

Eradicate exactly the malicious artifacts (never the legit PID), re-enable the disabled defense, restore the hosts file, and DECRYPT the files with the recovered key.

Checklist:
- [ ] Eradicate, restore defenses, and DECRYPT all files (clean + recovered)

## Phase PURPLE - validation & documentation (gated: finish blue first)

Prove a plan missing one step FAILS, and name the control gap (offline/immutable backups + disabled AV) that let impact happen.

Checklist:
- [ ] Prove an incomplete plan FAILS validation
- [ ] Name the root-cause control gap

## Clear condition

`python .\src\labs\final-boss\mission.py 00 --submit answers.json` prints **MISSION
CLEARED** (exit 0): every box above checked, with no false accusations and no collateral
damage. Then write the one-page after-action (what each team did, evidence, residual risk)
- that report is your real deliverable.
