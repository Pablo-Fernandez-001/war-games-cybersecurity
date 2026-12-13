# 29 — Red capstone: DMZ, evidence, and retest

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Authorized Red Team.<br>
**Lab difficulty:** D4 — Advanced: multiple components, ambiguous evidence, and consequential decisions.<br>
**Demonstrated professional depth:** T3 — Integrated: evidence across systems/roles, handoff, remediation, and independent retest.<br>
**Suggested certification path:** CREST CCRTS, OffSec OSEP/PEN-300, and relevant Black Hat Training with an optional exam where offered; Red 00–29 is supplementary, not complete preparation. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>
**Suggested lab focus:** CCRTS/OSEP topics: assessment methodology and integrated reporting; no exam or target replication.<br>

**Estimated time:** 240 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Complete Red/Blue/Purple 25–28 and produce local evidence, handoff, and retest.<br>
**Objective:** Complete a scoped multi-zone assessment with finding, communication, and controlled retest.

## Preparation

Read `../../src/REGLAS.md`. The exclusive Compose profile is `red-29`. From the repository root, run `src\scripts\iniciar-laboratorio.ps1 -Team red -Number 29`. The launcher stops other services in this project before starting this lab. DMZ practice gateway: `http://127.0.0.1:8084`; the backend API publishes no ports. Hardened gateway: `http://127.0.0.1:8085`; the backend API publishes no ports. Stop the lab with `src\scripts\detener-laboratorio.ps1`. Artifact: `../../src/laboratorio/dmz-range/README.md`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Start `red-29`, run the full fixed matrix, correlate only selected-profile logs, hand off to Blue 29 and Purple 29 for decision and retest.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
