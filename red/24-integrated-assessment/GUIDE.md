# 24 — Integrated assessment and handoff

**Team:** Authorized Red Team.<br>
**Lab difficulty:** D4 — Advanced: multiple components, ambiguous evidence, and consequential decisions.<br>
**Demonstrated professional depth:** T3 — Integrated: evidence across systems/roles, handoff, remediation, and independent retest.<br>
**Suggested certification path:** CREST CCRTS, OffSec OSEP/PEN-300, and relevant Black Hat Training with an optional exam where offered; Red 00–29 is supplementary, not complete preparation. See `src\CERTIFICATIONS.md`; this is not an official equivalence.<br>

**Estimated time:** 240 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Complete Red/Blue/Purple 21–23 and produce reproducible evidence.<br>
**Objective:** Combine scope, web/API evidence, uncertainty, and coordinated retest in a local exercise.

## Preparation

Read `../../src/SAFETY.md`. The exclusive Compose profile is `red-24`. From the repository root, run `src\scripts\start-lab.ps1 -Team red -Number 24`. The launcher stops other services in this project before starting this lab. Training target: `http://127.0.0.1:8080`. Practice API: `http://127.0.0.1:8082`. Stop the lab with `src\scripts\stop-lab.ps1`. Artifact: `../../src/labs/cert-prep/README.md`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. In `red-24`, run the fixed verifier, correlate traces only with the synthetic package, write a reproducible finding, hand it to Blue 24, and complete Purple 24 retest.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Checklist — what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Scope confirmed; time, source, and synthetic evidence recorded
- [ ] Objective met: Combine scope, web/API evidence, uncertainty, and coordinated retest in a local exercise.
- [ ] Impact and limits explained; no unrelated systems or devices touched
- [ ] Mitigation or detection proposed, with a defined retest
- [ ] Result verified (the lab's verifier/acceptance passes, or your evidence is reproducible) and checked against `surrender/`
- [ ] Deliverable written: objective, observation, evidence, risk, control, closure

## Expert gauntlet — provisional D4/T3 stretch

This optional extension is intentionally harder than the base lab; its local D4/T3 rating is provisional, not a certification equivalence. First reproduce the base result. Then create a benign near-match and one missing, delayed, or contradictory evidence item in a disposable copy or worksheet—never alter source evidence or use real systems.

Defend the finding against the strongest plausible benign explanation. State what evidence would falsify it, choose the least-impact authorized control test, and define positive and negative retests without creating payloads or expanding scope.

Pass only when a second reviewer can reproduce your evidence, the positive and negative cases meet their stated criteria, and the remediation does not create an unexplained regression. Record assumptions and residual uncertainty.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
