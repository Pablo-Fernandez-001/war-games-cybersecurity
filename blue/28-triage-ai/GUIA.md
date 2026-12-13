# 28 — AI service triage

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Defensive Blue Team.<br>
**Lab difficulty:** D3 — Practical: multiple independent steps and problem-solving.<br>
**Demonstrated professional depth:** T1 — Work sample: bounded analysis; full operation is not demonstrated.<br>
**Suggested certification path:** GIAC GSE as a broad expert path; GCFA/GCIA for defensive specializations and relevant Black Hat Training; Blue 00–29 provides partial practice. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>
**Suggested lab focus:** Black Hat Training AI-security topics; defensive triage without evasion tests.<br>

**Estimated time:** 75 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Understand authorization, privacy, and AI telemetry.<br>
**Objective:** Assess synthetic retrieval, tool authorization, and data-redaction events.

## Preparation

Read `../../src/REGLAS.md`. This is an offline/tabletop lab: it needs no container and consumes no Docker resources. Analyze only the specified artifact. Artifact: `../../src/laboratorio/cert-prep/evidence/ai-service-events.jsonl`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Analyze `ai-service-events.jsonl`; identify safe decisions, missing context, and the point requiring human review.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
