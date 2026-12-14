# Red 31 — APT emulation: plan a long-dwell intrusion

**Difficulty D4 · Depth T3 · ~180 min**

Advanced adversaries do not smash and grab — they dwell for weeks, blend into normal
activity, and leave quietly with your data. This lab makes you plan that emulation
*as an authorized red teamer*: reproduce the **observable behavior** of a long-dwell
intrusion so the defenders can learn to catch it. You write a plan and detections,
**not** payloads.

> **Scope and safety.** The only runnable artifact is the synthetic simulator, which
> prints a telemetry timeline in a networkless container. No malware, no real targets.
> Read the root `DISCLAIMER.md` and `src/SAFETY.md`.

## 1. Study the campaign

```powershell
.\src\scripts\start-lab.ps1 -Team red -Number 31
python .\src\labs\malware-range\simulator.py --scenario apt
```

The timeline spans several weeks across four sources (`edr`, `auth`, `netflow`, `dns`)
and is padded with benign noise — including one benign patch reboot that looks like
attacker activity.

## 2. Build the emulation plan (per kill-chain stage)

For each stage, write: the **observable** (telemetry evidence), the **ATT&CK tactic**,
and the **expected detection**.

- **Initial access** — macro-enabled attachment executes under an Office parent.
- **Persistence** — a scheduled task is created for recurring execution.
- **Discovery** — living-off-the-land enumeration (built-in tooling).
- **Lateral movement** — reused credential reaches a second host.
- **Collection / staging** — a large synthetic archive is assembled.
- **Exfiltration** — chunked egress to attacker infrastructure.

Note the **dwell time** (initial access → exfiltration) and why long dwell plus
living-off-the-land defeats signature-only defenses.

## 3. Define the acceptance handoff

State the exact facts Blue 33 must recover: initial-access host and time, persistence
mechanism, exfil destination, and dwell in days. These become Blue's pass criteria.

**Acceptance:** a written, stage-by-stage plan with observables, ATT&CK mapping, an
expected detection per stage, and the Blue 33 handoff facts.

## Expert gauntlet (optional, D4/T3)

Add an evasion appendix: for each detection, one realistic adversary change (spread
exfil over more days, rename the scheduled task to mimic a real one, use DNS-over-HTTPS)
and the compensating control. A nation-grade plan survives its own evasion review.
## Checklist - what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Prerequisites met; scope and synthetic evidence recorded
- [ ] Objective completed (the steps above carried out end to end)
- [ ] Acceptance met: a written, stage-by-stage plan with observables, ATT&CK mapping, an
- [ ] Result checked against `surrender/SOLUTION.md`
- [ ] Short write-up: what you did, the evidence, and the residual risk
