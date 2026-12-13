# 26 — Kubernetes audit hunt

**Team:** Defensive Blue Team.<br>
**Lab difficulty:** D4 — Advanced: multiple components, ambiguous evidence, and consequential decisions.<br>
**Demonstrated professional depth:** T1 — Work sample: bounded analysis; full operation is not demonstrated.<br>
**Suggested certification path:** GIAC GSE as a broad expert path; GCFA/GCIA for defensive specializations and relevant Black Hat Training; Blue 00–29 provides partial practice. See `src\CERTIFICATIONS.md`; this is not an official equivalence.<br>
**Suggested lab focus:** GSE/GCFA topics: Kubernetes audit analysis and evidence-based prioritization.<br>

**Estimated time:** 90 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Know Kubernetes audit events and workload controls.<br>
**Objective:** Prioritize identity, permission, and workload signals from synthetic audit data.

## Preparation

Read `../../src/SAFETY.md`. This is an offline/tabletop lab: it needs no container and consumes no Docker resources. Analyze only the specified artifact. Artifact: `../../src/labs/cert-prep/evidence/kubernetes-audit.jsonl`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Analyze `kubernetes-audit.jsonl`, build a timeline, link conclusions to event IDs, and separate risk from confirmed abuse.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Expert gauntlet — provisional D4/T3 stretch

This optional extension is intentionally harder than the base lab; its local D4/T3 rating is provisional, not a certification equivalence. First reproduce the base result. Then create a benign near-match and one missing, delayed, or contradictory evidence item in a disposable copy or worksheet—never alter source evidence or use real systems.

Build a detection that catches the lab's signal while rejecting a benign near-match. Add one synthetic evidence gap or time conflict, preserve uncertainty, and justify reversible containment with measurable outcomes.

Pass only when a second reviewer can reproduce your evidence, the positive and negative cases meet their stated criteria, and the remediation does not create an unexplained regression. Record assumptions and residual uncertainty.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
