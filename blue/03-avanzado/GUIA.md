# 03 — Event quality

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Defensive Blue Team.<br>
**Lab difficulty:** D2 — Applied: bounded evidence and limited alternatives.<br>
**Demonstrated professional depth:** T1 — Work sample: bounded analysis; full operation is not demonstrated.<br>
**Suggested certification path:** GIAC GSE as a broad expert path; GCFA/GCIA for defensive specializations and relevant Black Hat Training; Blue 00–29 provides partial practice. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>

**Estimated time:** 25 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Understand JSON and required event fields.<br>
**Objective:** Validate basic integrity of structured logs.

## Preparation

Read `../../src/REGLAS.md`. The exclusive Compose profile is `blue-03`. From the repository root, run `src\scripts\iniciar-laboratorio.ps1 -Team blue -Number 03`. The launcher stops other services in this project before starting this lab. The analyzer runs once and exits after displaying its result. Stop the lab with `src\scripts\detener-laboratorio.ps1`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Review JSONL, identify missing fields, and propose validation without storing secrets.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
