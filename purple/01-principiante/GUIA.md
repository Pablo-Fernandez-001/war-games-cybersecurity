# 01 — Web acceptance test

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Purple Team validation.<br>
**Lab difficulty:** D2 — Applied: bounded evidence and limited alternatives.<br>
**Demonstrated professional depth:** T1 — Work sample: bounded analysis; full operation is not demonstrated.<br>
**Suggested certification path:** MITRE ATT&CK Defender Purple Teaming Methodology and Red/Blue cross-validation; Purple 00–29 provides methodological practice, not equivalence. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>

**Estimated time:** 30 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Know acceptance criteria and reproducible evidence.<br>
**Objective:** Define one shared test for finding and remediation.

## Preparation

Read `../../src/REGLAS.md`. The exclusive Compose profile is `purple-01`. From the repository root, run `src\scripts\iniciar-laboratorio.ps1 -Team purple -Number 01`. The launcher stops other services in this project before starting this lab. Training target: `http://127.0.0.1:8080`. Hardened reference: `http://127.0.0.1:8081`. Stop the lab with `src\scripts\detener-laboratorio.ps1`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Agree on observed result, expected signal, and closure evidence across teams.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
