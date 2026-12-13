# 14 — Web policy

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Purple Team validation.<br>
**Lab difficulty:** D1 — Guided: known operation with explicit steps.<br>
**Demonstrated professional depth:** T0 — Exposure: recognition or guided reading.<br>
**Suggested certification path:** MITRE ATT&CK Defender Purple Teaming Methodology and Red/Blue cross-validation; Purple 00–29 provides methodological practice, not equivalence. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>

**Estimated time:** 25 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Know the purpose of CSP, nosniff, and framing controls.<br>
**Objective:** Validate header policy without introducing executable content.

## Preparation

Read `../../src/REGLAS.md`. The exclusive Compose profile is `purple-14`. From the repository root, run `src\scripts\iniciar-laboratorio.ps1 -Team purple -Number 14`. The launcher stops other services in this project before starting this lab. Hardened reference: `http://127.0.0.1:8081`. Stop the lab with `src\scripts\detener-laboratorio.ps1`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Review CSP, nosniff, and framing protection on the hardened service.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
