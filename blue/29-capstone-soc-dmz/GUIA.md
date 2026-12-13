# 29 — Blue capstone: DMZ incident

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Defensive Blue Team.<br>
**Lab difficulty:** D4 — Advanced: multiple components, ambiguous evidence, and consequential decisions.<br>
**Demonstrated professional depth:** T3 — Integrated: evidence across systems/roles, handoff, remediation, and independent retest.<br>
**Suggested certification path:** GIAC GSE as a broad expert path; GCFA/GCIA for defensive specializations and relevant Black Hat Training; Blue 00–29 provides partial practice. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>
**Suggested lab focus:** GSE/GCFA/GCIH topics: multi-source investigation, handoff, and verifiable closure.<br>

**Estimated time:** 240 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Complete Red/Blue/Purple 25–28 and close a verifiable multi-zone case.<br>
**Objective:** Lead triage, correlation, handoff, and retest in an isolated multi-zone application.

## Preparation

Read `../../src/REGLAS.md`. The exclusive Compose profile is `blue-29`. From the repository root, run `src\scripts\iniciar-laboratorio.ps1 -Team blue -Number 29`. The launcher stops other services in this project before starting this lab. DMZ practice gateway: `http://127.0.0.1:8084`; the backend API publishes no ports. Hardened gateway: `http://127.0.0.1:8085`; the backend API publishes no ports. Stop the lab with `src\scripts\detener-laboratorio.ps1`. Artifact: `../../src/laboratorio/dmz-range/README.md`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Start `blue-29`, run the full verifier, correlate logs by trace ID, and give Purple 29 a control recommendation and closure criterion.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
