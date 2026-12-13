# 25 — Multi-zone DMZ assessment

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Authorized Red Team.<br>
**Lab difficulty:** D4 — Advanced: multiple components, ambiguous evidence, and consequential decisions.<br>
**Demonstrated professional depth:** T2 — Local operational practice: executable task with reproducible result and verification.<br>
**Suggested certification path:** CREST CCRTS, OffSec OSEP/PEN-300, and relevant Black Hat Training with an optional exam where offered; Red 00–29 is supplementary, not complete preparation. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>
**Suggested lab focus:** CCRTS/OSEP topics: scope, DMZ architecture, finding, and retest; partial coverage, loopback only.<br>

**Estimated time:** 120 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Know HTTP, internal Docker networks, and local DMZ boundaries.<br>
**Objective:** Assess a local service with a loopback-only gateway and private API.

## Preparation

Read `../../src/REGLAS.md`. The exclusive Compose profile is `red-25`. From the repository root, run `src\scripts\iniciar-laboratorio.ps1 -Team red -Number 25`. The launcher stops other services in this project before starting this lab. DMZ practice gateway: `http://127.0.0.1:8084`; the backend API publishes no ports. Stop the lab with `src\scripts\detener-laboratorio.ps1`. Artifact: `../../src/laboratorio/dmz-range/README.md`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Start `red-25`; diagram the DMZ/application zones from Compose and run `verify_matrix.py --mode practice`. Do not scan or change the fixed target.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
