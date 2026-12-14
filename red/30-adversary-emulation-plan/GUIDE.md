# Red 30 — Adversary emulation: scope a three-stage campaign

**Difficulty D4 · Depth T3 · ~180 min**

This is the Red half of the malware-range campaign. You do **not** write or run any
payload. You produce a professional **adversary-emulation plan** for the three
synthetic behaviors (ransomware, worm, C2 beacon), map each observable to MITRE
ATT&CK, and specify the detections the defenders (Blue 30/31, Purple 30) must pass.
Emulation is about reproducing *observable behavior under authorization*, not
building weapons.

> **Scope and safety.** The only artifact you may run is the synthetic simulator,
> which prints telemetry in a networkless container. No payload development, no real
> targets. Read `src/SAFETY.md`.

## 1. Study the behaviors

```powershell
.\src\scripts\start-lab.ps1 -Team red -Number 30
python .\src\labs\malware-range\simulator.py --scenario ransomware
python .\src\labs\malware-range\simulator.py --scenario worm
python .\src\labs\malware-range\simulator.py --scenario beacon
```

## 2. Build the emulation plan

For each scenario, write a row with:

- **Objective & scope** — authorized, loopback/synthetic only, stop conditions.
- **Observable behaviors** — process tree, lateral `virtual_contact`, impact burst,
  propagation edges, beacon timing. Cite the telemetry fields.
- **ATT&CK mapping** — e.g. Initial Access, Execution, Lateral Movement, Impact
  (ransomware); the relevant tactic per observable. Name tactics/techniques you can
  justify from the evidence; do not over-claim.
- **Expected detection** — the signal a defender should catch, stated precisely
  enough that Blue/Purple can turn it into a rule.

## 3. Define the acceptance handoff

State, per scenario, the exact pass criterion the defender must meet:

- Blue 30: patient zero `WS-01`, encryption start, key recovery of all files.
- Blue 31: patient zero `H3`, containment collapses the infected set.
- Purple 30: beacon rule with recall 1.0 and no NTP false positive.

**Acceptance:** a written plan (table) covering all three scenarios with
scope, observables, ATT&CK mapping, and a testable detection + pass criterion for
each. Hand it to the defenders as the emulation brief.

## Expert gauntlet (optional, D4/T3)

Add an evasion appendix: for each detection, state one realistic behavior change
(e.g. widening beacon jitter, slowing propagation, clearing the key from process
args) that would defeat it, and the compensating control the defender should add.
This closes the purple loop: your plan must survive its own evasion analysis.
## Checklist - what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Prerequisites met; scope and synthetic evidence recorded
- [ ] Objective completed (the steps above carried out end to end)
- [ ] Acceptance met: a written plan (table) covering all three scenarios with
- [ ] Result checked against `surrender/SOLUTION.md`
- [ ] Short write-up: what you did, the evidence, and the residual risk
