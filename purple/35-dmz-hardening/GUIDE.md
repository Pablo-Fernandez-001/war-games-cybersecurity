# Purple 35 — Harden the DMZ: prove segmentation plus authorization closes the breach

**Difficulty D4 · Depth T3 · ~150 min**

Red 36 breached the DMZ: the private API returned a cross-owner `200`. Segmentation hid
the port but did not stop the read. Your job is to **validate the fix**: the hardened
reference must deny cross-owner access (`403`) while preserving the owner's access and
keeping the backend unpublished — and you must prove all three with a repeatable test.

> **Scope and safety.** Synthetic range, loopback only. Read the root `DISCLAIMER.md`.

## 1. Stand up practice + reference

```powershell
.\src\scripts\start-lab.ps1 -Team purple -Number 35   # practice :8084 and hardened reference :8085
```

## 2. Run the full comparison

```powershell
python .\src\labs\dmz-range\verify_matrix.py --mode full
docker compose logs dmz-gateway-practice dmz-api-practice dmz-gateway-reference dmz-api-reference
```

Confirm, with evidence, three facts:

1. **Breach closed:** the practice API returns `200` for the cross-owner read; the
   hardened reference returns `403`.
2. **No regression:** the owner can still read their own object on the reference (`200`).
3. **Still segmented:** neither API is published to the host; only the gateways expose a
   loopback port. Authorization is enforced *in addition to* segmentation, not instead.

## 3. Write the acceptance test and sign-off

Produce the retest matrix: case (owner read / cross-owner read / anonymous) × target
(practice / reference) × expected status, and a sign-off criterion. State the residual
risk: segmentation alone is not access control, and the gateway remains the pivot to
protect.

**Acceptance:** `verify_matrix.py --mode full` passes, and your matrix shows cross-owner
denied on the reference, owner preserved, and backend unpublished.

## Expert gauntlet (optional, D4/T3)

Add a defense-in-depth note: even with authorization fixed, what gateway-level control
(rate limiting, request validation, mTLS to the backend) further reduces risk, and how
you would detect an attacker probing the gateway for the next flaw.
## Checklist - what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Prerequisites met; scope and synthetic evidence recorded
- [ ] Objective completed (the steps above carried out end to end)
- [ ] Acceptance met: `verify_matrix.py --mode full` passes, and your matrix shows cross-owner
- [ ] Result checked against `surrender/SOLUTION.md`
- [ ] Short write-up: what you did, the evidence, and the residual risk
