# Blue 33 — APT hunt capstone: reconstruct a long-dwell intrusion

**Difficulty D4 · Depth T3 · ~240 min**

This is the defensive capstone of the malware range and the closest thing here to a
nation-grade threat hunt. An adversary was inside for weeks, used built-in tools, and
left quietly with data. You get noisy multi-source telemetry and must reconstruct the
**entire kill chain** and measure how long they dwelled.

> **Scope and safety.** Synthetic multi-source telemetry, in-memory, networkless
> container. Read the root `DISCLAIMER.md`.

## 1. Pull the telemetry

```powershell
.\src\scripts\start-lab.ps1 -Team blue -Number 33
python .\src\labs\malware-range\simulator.py --scenario apt > apt.json
```

Events span `edr`, `auth`, `netflow`, and `dns` over several weeks, padded with benign
activity — including a benign patch reboot that resembles attacker action.

## 2. Hunt the kill chain

Reconstruct, with the timestamp and evidence for each:

1. **Initial access** — how and on which host did execution begin?
2. **Persistence** — what mechanism did they plant?
3. **Discovery → lateral movement** — how did they move, and to where?
4. **Collection / staging** — where was data gathered?
5. **Exfiltration** — when, how much, and to what destination?
6. **Dwell time** — days from initial access to exfiltration.

Discard the noise: the benign patch reboot and unrelated logons are not part of the
chain. Attribute nothing beyond what the evidence supports.

## 3. Report and verify

Write `answers.json`:

```json
{ "initial_access_host": "...", "initial_access_time": "...",
  "persistence_mechanism": "...", "exfil_dest": "...", "dwell_days": 0 }
```

```powershell
python .\src\labs\malware-range\verify.py apt --answers answers.json
```

**Acceptance:** `PASS` — all five facts correct. Then write the executive summary:
scope, timeline, data lost, root-cause control gap, and eradication/recovery plan.

## Expert gauntlet (optional, D4/T3)

Produce the full incident report (technical + executive) and a detection-engineering
appendix: one detection per kill-chain stage, each with a positive and a negative test,
and the single control whose absence allowed 17 days of dwell. Cross-check your
detections against Red 31's evasion appendix.
## Checklist - what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Prerequisites met; scope and synthetic evidence recorded
- [ ] Objective completed (the steps above carried out end to end)
- [ ] Acceptance met: `PASS` — all five facts correct. Then write the executive summary:
- [ ] Result checked against `surrender/SOLUTION.md`
- [ ] Short write-up: what you did, the evidence, and the residual risk
