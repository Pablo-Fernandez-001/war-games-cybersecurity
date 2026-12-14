# Purple 31 — Validate a DDoS mitigation without harming legitimate users

**Difficulty D4 · Depth T3 · ~120 min**

Blue 32 proposed a mitigation rule. Your job as Purple is to **independently prove**
it works: it must stop every attacker *and* leave every legitimate user — including
the flash crowd — untouched. A mitigation that passes only the first half is an
outage you caused yourself.

> **Scope and safety.** Synthetic in-memory request log; networkless container.

## 1. Reproduce the evidence

```powershell
.\src\scripts\start-lab.ps1 -Team purple -Number 31
python .\src\labs\malware-range\simulator.py --scenario ddos > ddos.json
```

## 2. Design positive and negative test cases

- **Positive (must block):** the volumetric IPs and the slowloris IPs.
- **Negative (must allow):** normal users **and** the flash crowd.

Take the rule from Blue 32 (or write your own `rule.json`) and validate:

```powershell
python .\src\labs\malware-range\verify.py ddos --rule rule.json
```

**Acceptance:** `PASS` with zero "wrongly blocked" and zero "missed". Then run two
**counterfactuals** and record the result of each:

1. A too-tight rule (e.g. `per_ip_rate_limit: 4`) — confirm it now blocks the flash
   crowd (a regression you must catch).
2. A rule without `slowloris_timeout` — confirm the slowloris attackers slip through.

## 3. Report

Write the validation matrix: rule under test, positive cases blocked, negative cases
preserved, and the two counterfactuals with their outcomes. State the residual risk:
what attacker behavior (e.g. a botnet staying just under the per-IP limit) would
still evade this rule, and the next control you would add.

## Expert gauntlet (optional, D4/T3)

Define the SLO: maximum acceptable false-positive rate on legitimate users during an
active mitigation, and the monitoring that proves you stay within it in production.
## Checklist - what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Prerequisites met; scope and synthetic evidence recorded
- [ ] Objective completed (the steps above carried out end to end)
- [ ] Acceptance met: `PASS` with zero "wrongly blocked" and zero "missed". Then run two
- [ ] Result checked against `surrender/SOLUTION.md`
- [ ] Short write-up: what you did, the evidence, and the residual risk
