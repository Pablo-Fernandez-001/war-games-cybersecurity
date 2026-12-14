# 27 — Kubernetes posture review

**Team:** Authorized Red Team.<br>
**Lab difficulty:** D4 — Advanced: multiple components, ambiguous evidence, and consequential decisions.<br>
**Demonstrated professional depth:** T1 — Work sample: bounded analysis; full operation is not demonstrated.<br>
**Suggested certification path:** CREST CCRTS, OffSec OSEP/PEN-300, and relevant Black Hat Training with an optional exam where offered; Red 00–29 is supplementary, not complete preparation. See `src\CERTIFICATIONS.md`; this is not an official equivalence.<br>
**Suggested lab focus:** Black Hat Training topics in Kubernetes/container hardening; defensive analysis, no cluster operations.<br>

**Estimated time:** 90 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Understand Kubernetes workloads, RBAC, identities, and network policies.<br>
**Objective:** Prioritize identity, workload, and network controls from synthetic cluster evidence.

## Preparation

Read `../../src/SAFETY.md`. This is an offline/tabletop lab: it needs no container and consumes no Docker resources. Analyze only the specified artifact. Artifact: `../../src/labs/cert-prep/evidence/kubernetes-audit.jsonl`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Review `kubernetes-audit.jsonl`; rank excessive permissions, mounted token, unsigned image, and missing policy by impact and evidence.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Checklist — what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Scope confirmed; time, source, and synthetic evidence recorded
- [ ] Objective met: Prioritize identity, workload, and network controls from synthetic cluster evidence.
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
