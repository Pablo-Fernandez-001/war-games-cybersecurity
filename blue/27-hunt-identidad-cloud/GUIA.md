# 27 — Cloud identity hunt

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Defensive Blue Team.<br>
**Lab difficulty:** D4 — Advanced: multiple components, ambiguous evidence, and consequential decisions.<br>
**Demonstrated professional depth:** T1 — Work sample: bounded analysis; full operation is not demonstrated.<br>
**Suggested certification path:** GIAC GSE as a broad expert path; GCFA/GCIA for defensive specializations and relevant Black Hat Training; Blue 00–29 provides partial practice. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>
**Suggested lab focus:** GSE/GCIH/GCFA topics: investigate identity changes and approval in synthetic logs.<br>

**Estimated time:** 90 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Know IAM, approvals, and structured cloud events.<br>
**Objective:** Detect privilege changes and approval gaps in fictional cloud events.

## Preparation

Read `../../src/REGLAS.md`. This is an offline/tabletop lab: it needs no container and consumes no Docker resources. Analyze only the specified artifact. Artifact: `../../src/laboratorio/cert-prep/evidence/cloud-identity-events.jsonl`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Group `cloud-identity-events.jsonl` by principal; compare permissions, time window, and change ticket.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
