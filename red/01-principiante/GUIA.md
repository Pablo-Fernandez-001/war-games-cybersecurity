# 01 — HTTP without guessing

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Authorized Red Team.<br>
**Lab difficulty:** D1 — Guided: known operation with explicit steps.<br>
**Demonstrated professional depth:** T0 — Exposure: recognition or guided reading.<br>
**Suggested certification path:** CREST CCRTS, OffSec OSEP/PEN-300, and relevant Black Hat Training with an optional exam where offered; Red 00–29 is supplementary, not complete preparation. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>

**Estimated time:** 15 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Basic familiarity with a browser and URLs.<br>
**Objective:** Document responses from explicitly known routes.

## Preparation

Read `../../src/REGLAS.md`. The exclusive Compose profile is `red-01`. From the repository root, run `src\scripts\iniciar-laboratorio.ps1 -Team red -Number 01`. The launcher stops other services in this project before starting this lab. Training target: `http://127.0.0.1:8080`. Stop the lab with `src\scripts\detener-laboratorio.ps1`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Compare `/` and `/health` locally; record method, status, and content type.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
