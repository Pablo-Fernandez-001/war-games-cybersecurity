# 23 — Multi-point regression

**Team:** Purple Team validation.<br>
**Lab difficulty:** D3 — Practical: multiple independent steps and problem-solving.<br>
**Demonstrated professional depth:** T2 — Local operational practice: executable task with reproducible result and verification.<br>
**Suggested certification path:** MITRE ATT&CK Defender Purple Teaming Methodology and Red/Blue cross-validation; Purple 00–29 provides methodological practice, not equivalence. See `src\CERTIFICATIONS.md`; this is not an official equivalence.<br>

**Estimated time:** 90 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Docker Compose, HTTP, and local positive/negative tests.<br>
**Objective:** Verify positive and negative controls across two local applications.

## Preparation

Read `../../src/SAFETY.md`. The exclusive Compose profile is `purple-23`. From the repository root, run `src\scripts\start-lab.ps1 -Team purple -Number 23`. The launcher stops other services in this project before starting this lab. Training target: `http://127.0.0.1:8080`. Hardened reference: `http://127.0.0.1:8081`. Practice API: `http://127.0.0.1:8082`. Corrected reference API: `http://127.0.0.1:8083`. Stop the lab with `src\scripts\stop-lab.ps1`. Artifact: `../../src/labs/cert-prep/README.md`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Start `purple-23`; run the full fixed verifier and explain each practice/reference web/API difference with evidence.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Checklist — what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Scope confirmed; time, source, and synthetic evidence recorded
- [ ] Objective met: Verify positive and negative controls across two local applications.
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
