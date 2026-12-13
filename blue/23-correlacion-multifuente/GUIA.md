# 23 — Multi-source correlation

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Defensive Blue Team.<br>
**Lab difficulty:** D3 — Practical: multiple independent steps and problem-solving.<br>
**Demonstrated professional depth:** T2 — Local operational practice: executable task with reproducible result and verification.<br>
**Suggested certification path:** GIAC GSE as a broad expert path; GCFA/GCIA for defensive specializations and relevant Black Hat Training; Blue 00–29 provides partial practice. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>

**Estimated time:** 180 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Python, unit tests, JSONL, and correlation keys.<br>
**Objective:** Build a parser to normalize and correlate synthetic web/API events.

## Preparation

Read `../../src/REGLAS.md`. This is an offline/tabletop lab: it needs no container and consumes no Docker resources. Analyze only the specified artifact. Artifact: `../../src/laboratorio/cert-prep/evidence`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Complete `starter.py` under `blue/23-correlacion-multifuente`; normalize UTC, deduplicate per source, and correlate only matching run and trace IDs.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
