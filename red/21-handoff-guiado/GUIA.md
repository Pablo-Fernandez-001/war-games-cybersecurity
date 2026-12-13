# 21 — Guided finding handoff

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Authorized Red Team.<br>
**Lab difficulty:** D1 — Guided: known operation with explicit steps.<br>
**Demonstrated professional depth:** T3 — Integrated: evidence across systems/roles, handoff, remediation, and independent retest.<br>
**Suggested certification path:** CREST CCRTS, OffSec OSEP/PEN-300, and relevant Black Hat Training with an optional exam where offered; Red 00–29 is supplementary, not complete preparation. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>

**Estimated time:** 45 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Complete Red 20 and know the handoff format.<br>
**Objective:** Complete an authorized cycle from known test through retest with explicit steps.

## Preparation

Read `../../src/REGLAS.md`. The exclusive Compose profile is `red-21`. From the repository root, run `src\scripts\iniciar-laboratorio.ps1 -Team red -Number 21`. The launcher stops other services in this project before starting this lab. Practice API: `http://127.0.0.1:8082`. Stop the lab with `src\scripts\detener-laboratorio.ps1`. Artifact: `../../src/laboratorio/api-lab/README.md`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Run the fixed Red 20 matrix, hand Blue the observed cross-owner result, then use Purple 21 to verify denial and owner access. Do not change scope or cases.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
