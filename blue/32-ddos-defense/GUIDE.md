# Blue 32 — DDoS: separate attack from flash crowd and defend

**Difficulty D4 · Depth T3 · ~150 min**

Your synthetic service `web-01` got slow. The request log holds **two** attack
shapes and one trap: a *volumetric flood*, a *low-and-slow slowloris*, and a
**benign flash crowd** (a real promo spike). The hard, career-defining skill is
dropping the attack **without** dropping paying customers.

> **Scope and safety.** The input is a synthetic in-memory request log. Nothing is
> sent anywhere; the container is networkless. This lab builds *defense*, not a
> flooding tool — there is no traffic generator here, by design.

## 1. Capture the log

```powershell
.\src\scripts\start-lab.ps1 -Team blue -Number 32
python .\src\labs\malware-range\simulator.py --scenario ddos > ddos.json
```

Each row: `{t, src, kind, bytes}` (and `held` for `kind: "partial"`), over a 60 s window.

## 2. Profile every source IP

Group by `src`. For each IP compute: request **count**, whether it sent **partial**
requests and how long they were **held**, and typical **bytes**. Then reason:

- **Volumetric attacker:** huge per-IP request count in a tiny window.
- **Slowloris attacker:** very few requests but **partial**, holding the connection
  open far too long. A pure rate limit never catches these — you need a slow-request
  timeout.
- **Flash crowd (trap):** many *distinct* IPs, each making only a handful of
  **complete** requests. Globally it looks like a flood; per-IP it is normal. Block
  it and you have DoS'd your own customers.

## 3. Write the mitigation and validate

Write `rule.json`:

```json
{ "per_ip_rate_limit": 20, "slowloris_timeout": 60 }
```

`per_ip_rate_limit` = max requests one IP may send in the window; `slowloris_timeout`
= max seconds a partial request may be held. Then:

```powershell
python .\src\labs\malware-range\verify.py ddos --rule rule.json
```

**Acceptance:** `PASS` — every attacker (volumetric **and** slowloris) blocked, and
**zero** legitimate IPs blocked (flash crowd included). If the flash crowd shows up
as "wrongly blocked", your per-IP limit is too tight; if attackers are "missed", you
forgot the slowloris timeout.

## Expert gauntlet (optional, D4/T3)

Write the incident runbook: the detection signal that fires early, the layered
mitigation (per-IP limit, connection/slow-request timeout, upstream scrubbing/anycast
for volumetric), and the business rule that protects a legitimate flash crowd.
Hand the thresholds to Purple 31 for independent validation.
## Checklist - what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Prerequisites met; scope and synthetic evidence recorded
- [ ] Objective completed (the steps above carried out end to end)
- [ ] Acceptance met: `PASS` — every attacker (volumetric **and** slowloris) blocked, and
- [ ] Result checked against `surrender/SOLUTION.md`
- [ ] Short write-up: what you did, the evidence, and the residual risk
