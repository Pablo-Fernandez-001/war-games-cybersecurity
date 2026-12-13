# 24 — D4/T3 integrated capstone: assessment and retest

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Purple Team validation.<br>
**Lab difficulty:** D4 — Advanced: multiple components, ambiguous evidence, and consequential decisions.<br>
**Demonstrated professional depth:** T3 — Integrated: evidence across systems/roles, handoff, remediation, and independent retest.<br>
**Suggested certification path:** MITRE ATT&CK Defender Purple Teaming Methodology and Red/Blue cross-validation; Purple 00–29 provides methodological practice, not equivalence. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>

**Estimated time:** 240 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Complete Red/Blue/Purple 21–23 and validate an independent retest.<br>
**Objective:** Combine Red, Blue, and Purple in a local assessment with ambiguous evidence, remediation, and independent retest.

## Preparation

Read `../../src/REGLAS.md`. The exclusive Compose profile is `purple-24`. From the repository root, run `src\scripts\iniciar-laboratorio.ps1 -Team purple -Number 24`. The launcher stops other services in this project before starting this lab. Training target: `http://127.0.0.1:8080`. Hardened reference: `http://127.0.0.1:8081`. Practice API: `http://127.0.0.1:8082`. Corrected reference API: `http://127.0.0.1:8083`. Stop the lab with `src\scripts\detener-laboratorio.ps1`. Artifact: `../../src/laboratorio/cert-prep/README.md`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Complete `starter.py` so only the owner can read a record; run unit tests, fixed Red/Purple matrices, Blue 23 parsing, handoff, and positive/negative checks; submit technical and executive reports.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
