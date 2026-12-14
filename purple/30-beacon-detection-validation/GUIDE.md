# Purple 30 — C2 beacon: build and validate a detection

**Difficulty D4 · Depth T3 · ~180 min**

One host beacons to a command-and-control address on a roughly fixed interval with
jitter, hidden inside an hour of bursty benign traffic — plus a periodic **NTP
near-miss** that will trip a lazy rule. Your job is to engineer a detection that
catches the C2 with **full recall and zero false positives**, then validate it.

> **Scope and safety.** The input is a synthetic connection log (in-memory). No
> real traffic, no network access from the container.

## 1. Detonate and capture

```powershell
.\src\scripts\start-lab.ps1 -Team purple -Number 30
python .\src\labs\malware-range\simulator.py --scenario beacon > connections.json
```

Each row is `{t, src, dst, bytes}` over a 3600-second window. The labels are
hidden — you must find the C2 by its behavior.

## 2. Profile each destination

Group connections by `dst` and compute per-destination features:

- **count** — total connections,
- **mean inter-arrival interval** and its **standard deviation** (jitter),
- **mean bytes**.

Then reason:

- The **C2** beacons many times at ~60 s with small jitter and a consistent payload size.
- **Benign web** traffic is bursty: high jitter, irregular intervals.
- The **NTP near-miss** is *also* periodic and frequent — but at a different period
  and a much smaller payload. A rule using only "periodic + frequent" flags it too.
  Separate the two using period **and** payload size.

## 3. Express the rule and validate

Write `rule.json` with any of these threshold fields (all are AND-ed):

```json
{ "min_count": 30, "min_mean_interval": 50, "max_mean_interval": 70,
  "max_interval_stdev": 10, "min_bytes": 200 }
```

```powershell
python .\src\labs\malware-range\verify.py beacon --rule rule.json
```

**Acceptance:** `PASS` — the rule flags the C2 destination (`recall=1.00`) and
**nothing else** (`precision=1.00`). If the NTP address appears in the false
positives, tighten the period window or raise `min_bytes`.

## Expert gauntlet (optional, D4/T3)

Cross-validate the full campaign: confirm this rule, plus the Blue 30 ransomware
detection and Blue 31 worm signal, all fire on malicious input and stay silent on
the benign events. Write the retest matrix (rule, positive case, negative case,
result) and a residual-risk note on what jitter range would evade your thresholds.
## Checklist - what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Prerequisites met; scope and synthetic evidence recorded
- [ ] Objective completed (the steps above carried out end to end)
- [ ] Acceptance met: `PASS` — the rule flags the C2 destination (`recall=1.00`) and
- [ ] Result checked against `surrender/SOLUTION.md`
- [ ] Short write-up: what you did, the evidence, and the residual risk
