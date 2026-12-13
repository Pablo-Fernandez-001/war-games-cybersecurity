# 23 — Local multi-point verification

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Authorized Red Team.<br>
**Lab difficulty:** D3 — Practical: multiple independent steps and problem-solving.<br>
**Demonstrated professional depth:** T2 — Local operational practice: executable task with reproducible result and verification.<br>
**Suggested certification path:** CREST CCRTS, OffSec OSEP/PEN-300, and relevant Black Hat Training with an optional exam where offered; Red 00–29 is supplementary, not complete preparation. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>

**Estimated time:** 90 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Basic Python and HTTP; run tests only on loopback.<br>
**Objective:** Run fixed tests on two local services and assess results without expanding scope.

## Preparation

Read `../../src/REGLAS.md`. The exclusive Compose profile is `red-23`. From the repository root, run `src\scripts\iniciar-laboratorio.ps1 -Team red -Number 23`. The launcher stops other services in this project before starting this lab. Training target: `http://127.0.0.1:8080`. Practice API: `http://127.0.0.1:8082`. Stop the lab with `src\scripts\detener-laboratorio.ps1`. Artifact: `../../src/laboratorio/cert-prep/README.md`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Start `red-23` and run `python src\laboratorio\cert-prep\verify_controls.py --practice`; compare the known web route and API matrix to acceptance criteria.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
