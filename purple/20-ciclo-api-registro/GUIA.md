# 20 — API record cycle: test, event, fix

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Purple Team validation.<br>
**Lab difficulty:** D3 — Practical: multiple independent steps and problem-solving.<br>
**Demonstrated professional depth:** T2 — Local operational practice: executable task with reproducible result and verification.<br>
**Suggested certification path:** MITRE ATT&CK Defender Purple Teaming Methodology and Red/Blue cross-validation; Purple 00–29 provides methodological practice, not equivalence. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>

**Estimated time:** 120 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** HTTP, JSON log reading, automated tests, and Red/Blue 20.<br>
**Objective:** Demonstrate the Red→Blue→Purple cycle on a local fictional-data API.

## Preparation

Read `../../src/REGLAS.md`. The exclusive Compose profile is `purple-20`. From the repository root, run `src\scripts\iniciar-laboratorio.ps1 -Team purple -Number 20`. The launcher stops other services in this project before starting this lab. Practice API: `http://127.0.0.1:8082`. Corrected reference API: `http://127.0.0.1:8083`. Stop the lab with `src\scripts\detener-laboratorio.ps1`. Artifact: `../../src/laboratorio/api-lab/README.md`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Run `compare_matrix.py`; correlate results with Compose logs, identify the missing control, and verify the reference preserves owner access while denying cross-owner access.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
