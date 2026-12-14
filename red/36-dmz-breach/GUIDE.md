# Red 36 — Breach the DMZ: reach the private API through the gateway

**Difficulty D4 · Depth T2 · ~150 min**

A segmented DMZ: a loopback-only **gateway** is the only published surface; the
**private API** has no published port and lives on an internal Docker network. Your job
is the offensive breach narrative — map the zones, reach the private API *through* the
gateway, exploit its cross-owner authorization flaw, and scope the blast radius.

> **Scope and safety.** Synthetic range on `127.0.0.1` only; the API is reachable solely
> through its documented gateway. Attack only this range. Read the root `DISCLAIMER.md`.

## 1. Stand up the DMZ and map it

```powershell
.\src\scripts\start-lab.ps1 -Team red -Number 36   # gateway :8084, private API (unpublished)
```

From `compose.yaml` and [`src/labs/dmz-range/README.md`](../../src/labs/dmz-range/README.md),
diagram the zones: which service is multi-homed (the gateway, on both `dmz` and
`application`), and confirm the API has **no** host port — you can only reach it via the
gateway.

## 2. Breach: cross-owner read through the gateway

Run the fixed authorization matrix against the practice target:

```powershell
python .\src\labs\dmz-range\verify_matrix.py --mode practice
```

The practice API returns **200** for a synthetic **cross-owner** read that should be
denied — that is the breach. Reproduce it, capture the request/response as evidence, and
trace the path: client → gateway (`:8084`) → internal `application` network → private API.

## 3. Scope the blast radius

Document: what data a cross-owner read exposes, why the unpublished API is still
reachable (the gateway is the pivot), and what an attacker who owns the gateway could
reach next. Keep evidence minimal and synthetic; attribute nothing.

**Acceptance:** `verify_matrix.py --mode practice` reproduces the cross-owner `200`, and
you have written the breach path + blast-radius note. Hand it to Purple 35 to harden.

## Expert gauntlet (optional, D4/T3)

Write the finding as a bug-bounty/pentest report: title, severity (broken object-level
authorization reachable through a DMZ gateway), reproduction, impact, and the exact
remediation you expect the reference to implement. Chain it with Red 32's web findings
into one assessment narrative.
## Checklist - what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Prerequisites met; scope and synthetic evidence recorded
- [ ] Objective completed (the steps above carried out end to end)
- [ ] Acceptance met: `verify_matrix.py --mode practice` reproduces the cross-owner `200`, and
- [ ] Result checked against `surrender/SOLUTION.md`
- [ ] Short write-up: what you did, the evidence, and the residual risk
