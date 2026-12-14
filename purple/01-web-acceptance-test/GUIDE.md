# 01 — Web acceptance test

**Team:** Purple Team validation.<br>
**Lab difficulty:** D2 — Applied: bounded evidence and limited alternatives.<br>
**Demonstrated professional depth:** T1 — Work sample: bounded analysis; full operation is not demonstrated.<br>
**Suggested certification path:** MITRE ATT&CK Defender Purple Teaming Methodology and Red/Blue cross-validation; Purple 00–29 provides methodological practice, not equivalence. See `src\CERTIFICATIONS.md`; this is not an official equivalence.<br>

**Estimated time:** 30 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Know acceptance criteria and reproducible evidence.<br>
**Objective:** Define one shared test for finding and remediation.

## Preparation

Read `../../src/SAFETY.md`. The exclusive Compose profile is `purple-01`. From the repository root, run `src\scripts\start-lab.ps1 -Team purple -Number 01`. The launcher stops other services in this project before starting this lab. Training target: `http://127.0.0.1:8080`. Hardened reference: `http://127.0.0.1:8081`. Stop the lab with `src\scripts\stop-lab.ps1`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Agree on observed result, expected signal, and closure evidence across teams.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Checklist — what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Scope confirmed; time, source, and synthetic evidence recorded
- [ ] Objective met: Define one shared test for finding and remediation.
- [ ] Impact and limits explained; no unrelated systems or devices touched
- [ ] Mitigation or detection proposed, with a defined retest
- [ ] Result verified (the lab's verifier/acceptance passes, or your evidence is reproducible) and checked against `surrender/`
- [ ] Deliverable written: objective, observation, evidence, risk, control, closure

## Expert gauntlet — provisional D4/T3 stretch

This optional extension is intentionally harder than the base lab; its local D4/T3 rating is provisional, not a certification equivalence. First reproduce the base result. Then create a benign near-match and one missing, delayed, or contradictory evidence item in a disposable copy or worksheet—never alter source evidence or use real systems.

Run a blind control validation with one legitimate positive, one denied negative, and one benign near-match. Require an independent retest, regression check, evidence trail, and explicit residual-risk decision.

Pass only when a second reviewer can reproduce your evidence, the positive and negative cases meet their stated criteria, and the remediation does not create an unexplained regression. Record assumptions and residual uncertainty.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
