# 25 — Purple: independent DMZ validation

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Purple Team validation.<br>
**Lab difficulty:** D4 — Advanced: multiple components, ambiguous evidence, and consequential decisions.<br>
**Demonstrated professional depth:** T3 — Integrated: evidence across systems/roles, handoff, remediation, and independent retest.<br>
**Suggested certification path:** MITRE ATT&CK Defender Purple Teaming Methodology and Red/Blue cross-validation; Purple 00–29 provides methodological practice, not equivalence. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>
**Suggested lab focus:** MITRE ATT&CK Defender Purple Teaming: test, signal, corrected control, and retest.<br>

**Estimated time:** 180 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Know internal Docker networks, HTTP, and authorization controls.<br>
**Objective:** Validate DMZ topology, detection, and authorization using evidence from both sides.

## Preparation

Read `../../src/REGLAS.md`. The exclusive Compose profile is `purple-25`. From the repository root, run `src\scripts\iniciar-laboratorio.ps1 -Team purple -Number 25`. The launcher stops other services in this project before starting this lab. DMZ practice gateway: `http://127.0.0.1:8084`; the backend API publishes no ports. Hardened gateway: `http://127.0.0.1:8085`; the backend API publishes no ports. Stop the lab with `src\scripts\detener-laboratorio.ps1`. Artifact: `../../src/laboratorio/dmz-range/README.md`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Start `purple-25`; run the full matrix, capture synthetic logs, define detection criteria, and verify owner/cross-owner behavior on the reference.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
