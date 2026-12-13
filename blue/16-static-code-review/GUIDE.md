# 16 — Static code review

**Team:** Defensive Blue Team.<br>
**Lab difficulty:** D1 — Guided: known operation with explicit steps.<br>
**Demonstrated professional depth:** T0 — Exposure: recognition or guided reading.<br>
**Suggested certification path:** GIAC GSE as a broad expert path; GCFA/GCIA for defensive specializations and relevant Black Hat Training; Blue 00–29 provides partial practice. See `src\CERTIFICATIONS.md`; this is not an official equivalence.<br>

**Estimated time:** 20 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Read simple x86-64 instructions.<br>
**Objective:** Recognize safe practices in a small benign sample.

## Preparation

Read `../../src/SAFETY.md`. This is an offline/tabletop lab: it needs no container and consumes no Docker resources. Analyze only the specified artifact. Artifact: `../../src/labs/synthetic/reverse/sum_x86_64.s`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Read the assembly example and explain its function, registers, and analysis limits.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
