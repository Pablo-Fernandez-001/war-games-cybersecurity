# 28 — Cloud identity assessment

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Authorized Red Team.<br>
**Lab difficulty:** D3 — Practical: multiple independent steps and problem-solving.<br>
**Demonstrated professional depth:** T1 — Work sample: bounded analysis; full operation is not demonstrated.<br>
**Suggested certification path:** CREST CCRTS, OffSec OSEP/PEN-300, and relevant Black Hat Training with an optional exam where offered; Red 00–29 is supplementary, not complete preparation. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>
**Suggested lab focus:** Advanced-path cloud identity topics; synthetic review with no real cloud APIs or accounts.<br>

**Estimated time:** 90 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Read synthetic IAM audit events and reason about least privilege.<br>
**Objective:** Review synthetic permission changes and approvals without accessing cloud providers.

## Preparation

Read `../../src/REGLAS.md`. This is an offline/tabletop lab: it needs no container and consumes no Docker resources. Analyze only the specified artifact. Artifact: `../../src/laboratorio/cert-prep/evidence/cloud-identity-events.jsonl`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Correlate `cloud-identity-events.jsonl` by principal, time, and ticket; report the privilege finding and missing evidence.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
