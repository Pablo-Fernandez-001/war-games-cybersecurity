# 02 — Headers and hardening

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Defensive Blue Team.<br>
**Lab difficulty:** D1 — Guided: known operation with explicit steps.<br>
**Demonstrated professional depth:** T0 — Exposure: recognition or guided reading.<br>
**Suggested certification path:** GIAC GSE as a broad expert path; GCFA/GCIA for defensive specializations and relevant Black Hat Training; Blue 00–29 provides partial practice. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>

**Estimated time:** 20 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Know the purpose of HTTP headers.<br>
**Objective:** Verify controls in a local web response.

## Preparation

Read `../../src/REGLAS.md`. The exclusive Compose profile is `blue-02`. From the repository root, run `src\scripts\iniciar-laboratorio.ps1 -Team blue -Number 02`. The launcher stops other services in this project before starting this lab. Hardened reference: `http://127.0.0.1:8081`. Stop the lab with `src\scripts\detener-laboratorio.ps1`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Inspect the hardened response at `127.0.0.1:8081` and note present headers.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
