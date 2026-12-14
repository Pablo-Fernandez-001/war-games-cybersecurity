# Purple 33 — Validate eradication: prove the host is clean

**Difficulty D4 · Depth T3 · ~150 min**

A host (`WS-BOT`) was part of a botnet and the responders say they cleaned it. Your job
as Purple is to **independently prove** it: every foothold removed, defenses restored,
and — critically — **no collateral damage** (they must not have killed a real process).
Then show that a *partial* plan is correctly rejected, so "we remediated" is never taken
on faith.

> **Scope and safety.** Synthetic host model; `ir.py` only grades a plan. Read the root
> `DISCLAIMER.md`.

## 1. Review the compromised host

```powershell
.\src\scripts\start-lab.ps1 -Team purple -Number 33
python .\src\labs\compromised-host\ir.py botnet --show > host.json
```

Note the bot process, its persistence, the **two** C2 connections, the tampered hosts
entry, and the **opened firewall**. Note also the legitimate `svchost.exe` (`pid 410`)
— a trap: the bot ran under `wscript.exe`, not `svchost`.

## 2. Validate the remediation plan

Build (or take from Blue) `plan.json` and confirm it fully cleans the host:

```json
{ "kill_pids": [2075], "remove_persistence": ["run-botclient"],
  "block_connections": ["b1", "b2"], "restore_hosts": true,
  "enable_defenses": ["firewall"] }
```

```powershell
python .\src\labs\compromised-host\ir.py botnet --plan plan.json
```

**Acceptance:** `PASS` — missed IOCs: none, collateral damage: none.

## 3. Prove validation has teeth (counterfactuals)

Run and record each failure:

1. Drop one C2 connection (`"block_connections": ["b1"]`) → must **FAIL** (bot can still
   beacon on `b2`). Partial eradication is not eradication.
2. Add `410` to `kill_pids` → must **FAIL** for collateral (you killed real `svchost`).

## 4. Report

Write the validation matrix (plan, positive result, two counterfactuals) and the
sign-off criterion: a host is declared clean only when every foothold is gone, defenses
are restored, and nothing legitimate was harmed — verified independently, not asserted.

## Expert gauntlet (optional, D4/T3)

Define the re-compromise check: after remediation, which single surviving artifact
(persistence, credential, or open firewall) would let the botnet return, and the
monitoring that would catch re-infection within minutes.
## Checklist - what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Prerequisites met; scope and synthetic evidence recorded
- [ ] Objective completed (the steps above carried out end to end)
- [ ] Acceptance met: `PASS` — missed IOCs: none, collateral damage: none.
- [ ] Result checked against `surrender/SOLUTION.md`
- [ ] Short write-up: what you did, the evidence, and the residual risk
