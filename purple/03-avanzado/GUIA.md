# 03 — Event correlation

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Purple Team validation.<br>
**Lab difficulty:** D2 — Applied: bounded evidence and limited alternatives.<br>
**Demonstrated professional depth:** T1 — Work sample: bounded analysis; full operation is not demonstrated.<br>
**Suggested certification path:** MITRE ATT&CK Defender Purple Teaming Methodology and Red/Blue cross-validation; Purple 00–29 provides methodological practice, not equivalence. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>

**Estimated time:** 35 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Read JSONL events and assess an alert.<br>
**Objective:** Validate an alert with synthetic evidence.

## Preparation

Read `../../src/REGLAS.md`. The exclusive Compose profile is `purple-03`. From the repository root, run `src\scripts\iniciar-laboratorio.ps1 -Team purple -Number 03`. The launcher stops other services in this project before starting this lab. The analyzer runs once and exits after displaying its result. Stop the lab with `src\scripts\detener-laboratorio.ps1`. Artifact: `../../src/laboratorio/blue/data/events.jsonl`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Compare JSONL, analyzer results, and Red's explanation.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
