# 24 — Integrated assessment and handoff

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Authorized Red Team.<br>
**Lab difficulty:** D4 — Advanced: multiple components, ambiguous evidence, and consequential decisions.<br>
**Demonstrated professional depth:** T3 — Integrated: evidence across systems/roles, handoff, remediation, and independent retest.<br>
**Suggested certification path:** CREST CCRTS, OffSec OSEP/PEN-300, and relevant Black Hat Training with an optional exam where offered; Red 00–29 is supplementary, not complete preparation. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>

**Estimated time:** 240 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Complete Red/Blue/Purple 21–23 and produce reproducible evidence.<br>
**Objective:** Combine scope, web/API evidence, uncertainty, and coordinated retest in a local exercise.

## Preparation

Read `../../src/REGLAS.md`. The exclusive Compose profile is `red-24`. From the repository root, run `src\scripts\iniciar-laboratorio.ps1 -Team red -Number 24`. The launcher stops other services in this project before starting this lab. Training target: `http://127.0.0.1:8080`. Practice API: `http://127.0.0.1:8082`. Stop the lab with `src\scripts\detener-laboratorio.ps1`. Artifact: `../../src/laboratorio/cert-prep/README.md`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. In `red-24`, run the fixed verifier, correlate traces only with the synthetic package, write a reproducible finding, hand it to Blue 24, and complete Purple 24 retest.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
