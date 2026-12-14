# 24 — Integrated response and retest

**Team:** Defensive Blue Team.<br>
**Lab difficulty:** D4 — Advanced: multiple components, ambiguous evidence, and consequential decisions.<br>
**Demonstrated professional depth:** T3 — Integrated: evidence across systems/roles, handoff, remediation, and independent retest.<br>
**Suggested certification path:** GIAC GSE as a broad expert path; GCFA/GCIA for defensive specializations and relevant Black Hat Training; Blue 00–29 provides partial practice. See `src\CERTIFICATIONS.md`; this is not an official equivalence.<br>

**Estimated time:** 240 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Complete Blue/Red/Purple 21–23 and write a verifiable closure.<br>
**Objective:** Lead reproducible triage across services through closure and Purple retest.

## Preparation

Read `../../src/SAFETY.md`. This is an offline/tabletop lab: it needs no container and consumes no Docker resources. Analyze only the specified artifact. Artifact: `../../src/labs/cert-prep/README.md`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Run the Blue 23 parser solution on the package, compare Red 24's matrix, write timeline/impact/reversible containment, and hand retest criteria to Purple 24.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Checklist — what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Scope confirmed; time, source, and synthetic evidence recorded
- [ ] Objective met: Lead reproducible triage across services through closure and Purple retest.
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
