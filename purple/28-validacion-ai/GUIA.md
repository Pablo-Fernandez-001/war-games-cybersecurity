# 28 — Purple validation of AI controls

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Purple Team validation.<br>
**Lab difficulty:** D3 — Practical: multiple independent steps and problem-solving.<br>
**Demonstrated professional depth:** T1 — Work sample: bounded analysis; full operation is not demonstrated.<br>
**Suggested certification path:** MITRE ATT&CK Defender Purple Teaming Methodology and Red/Blue cross-validation; Purple 00–29 provides methodological practice, not equivalence. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>
**Suggested lab focus:** MITRE Purple topics: validate AI-service controls and telemetry; not an AI certification.<br>

**Estimated time:** 75 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Know trust boundaries, authorization, and privacy in AI applications.<br>
**Objective:** Validate tenant isolation, tool authorization, and data minimization using synthetic events.

## Preparation

Read `../../src/REGLAS.md`. This is an offline/tabletop lab: it needs no container and consumes no Docker resources. Analyze only the specified artifact. Artifact: `../../src/laboratorio/cert-prep/evidence/ai-service-events.jsonl`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Review `ai-service-events.jsonl`; define positive/negative cases for scope, tool authorization, redaction, and human escalation.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
