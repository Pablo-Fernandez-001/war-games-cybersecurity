# 25 — Detection in segmented DMZ

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Defensive Blue Team.<br>
**Lab difficulty:** D4 — Advanced: multiple components, ambiguous evidence, and consequential decisions.<br>
**Demonstrated professional depth:** T2 — Local operational practice: executable task with reproducible result and verification.<br>
**Suggested certification path:** GIAC GSE as a broad expert path; GCFA/GCIA for defensive specializations and relevant Black Hat Training; Blue 00–29 provides partial practice. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>
**Suggested lab focus:** GSE/GCIA topics: telemetry correlation and response across segmented local services.<br>

**Estimated time:** 120 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Read service logs and correlate gateway/API trace IDs.<br>
**Objective:** Correlate gateway and API events in a local topology with practice and hardened reference.

## Preparation

Read `../../src/REGLAS.md`. The exclusive Compose profile is `blue-25`. From the repository root, run `src\scripts\iniciar-laboratorio.ps1 -Team blue -Number 25`. The launcher stops other services in this project before starting this lab. DMZ practice gateway: `http://127.0.0.1:8084`; the backend API publishes no ports. Hardened gateway: `http://127.0.0.1:8085`; the backend API publishes no ports. Stop the lab with `src\scripts\detener-laboratorio.ps1`. Artifact: `../../src/laboratorio/dmz-range/README.md`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Start `blue-25`, run the fixed full matrix, inspect Compose logs, and correlate trace ID, decision, and zone.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
