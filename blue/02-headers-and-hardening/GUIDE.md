# 02 — Headers and hardening

**Team:** Defensive Blue Team.<br>
**Lab difficulty:** D1 — Guided: known operation with explicit steps.<br>
**Demonstrated professional depth:** T0 — Exposure: recognition or guided reading.<br>
**Suggested certification path:** GIAC GSE as a broad expert path; GCFA/GCIA for defensive specializations and relevant Black Hat Training; Blue 00–29 provides partial practice. See `src\CERTIFICATIONS.md`; this is not an official equivalence.<br>

**Estimated time:** 20 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Know the purpose of HTTP headers.<br>
**Objective:** Verify controls in a local web response.

## Preparation

Read `../../src/SAFETY.md`. The exclusive Compose profile is `blue-02`. From the repository root, run `src\scripts\start-lab.ps1 -Team blue -Number 02`. The launcher stops other services in this project before starting this lab. Hardened reference: `http://127.0.0.1:8081`. Stop the lab with `src\scripts\stop-lab.ps1`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Inspect the hardened response at `127.0.0.1:8081` and note present headers.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Checklist — what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Scope confirmed; time, source, and synthetic evidence recorded
- [ ] Objective met: Verify controls in a local web response.
- [ ] Impact and limits explained; no unrelated systems or devices touched
- [ ] Mitigation or detection proposed, with a defined retest
- [ ] Result verified (the lab's verifier/acceptance passes, or your evidence is reproducible) and checked against `surrender/`
- [ ] Deliverable written: objective, observation, evidence, risk, control, closure

## Expert gauntlet — provisional D4/T3 stretch

This optional extension is intentionally harder than the base lab; its local D4/T3 rating is provisional, not a certification equivalence. First reproduce the base result. Then create a benign near-match and one missing, delayed, or contradictory evidence item in a disposable copy or worksheet—never alter source evidence or use real systems.

Build a detection that catches the lab's signal while rejecting a benign near-match. Add one synthetic evidence gap or time conflict, preserve uncertainty, and justify reversible containment with measurable outcomes.

Pass only when a second reviewer can reproduce your evidence, the positive and negative cases meet their stated criteria, and the remediation does not create an unexplained regression. Record assumptions and residual uncertainty.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
