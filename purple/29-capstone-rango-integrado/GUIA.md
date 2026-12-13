# 29 — Purple capstone: multi-zone range

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Purple Team validation.<br>
**Lab difficulty:** D4 — Advanced: multiple components, ambiguous evidence, and consequential decisions.<br>
**Demonstrated professional depth:** T3 — Integrated: evidence across systems/roles, handoff, remediation, and independent retest.<br>
**Suggested certification path:** MITRE ATT&CK Defender Purple Teaming Methodology and Red/Blue cross-validation; Purple 00–29 provides methodological practice, not equivalence. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>
**Suggested lab focus:** MITRE Purple topics: integrated Red/Blue/retest cycle in isolated local infrastructure.<br>

**Estimated time:** 240 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Complete Red/Blue/Purple 25–28 with handoff, remediation, and retest.<br>
**Objective:** Integrate authorized assessment, monitoring, remediation, and independent retest in a segmented Docker range.

## Preparation

Read `../../src/REGLAS.md`. The exclusive Compose profile is `purple-29`. From the repository root, run `src\scripts\iniciar-laboratorio.ps1 -Team purple -Number 29`. The launcher stops other services in this project before starting this lab. DMZ practice gateway: `http://127.0.0.1:8084`; the backend API publishes no ports. Hardened gateway: `http://127.0.0.1:8085`; the backend API publishes no ports. Stop the lab with `src\scripts\detener-laboratorio.ps1`. Artifact: `../../src/laboratorio/dmz-range/README.md`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Start `purple-29`; run the fixed full matrix, correlate traces with logs, hand a ticket to Blue, and verify the corrected control against acceptance criteria.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
