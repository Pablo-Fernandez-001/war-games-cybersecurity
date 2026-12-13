# 21 — Guided Red→Blue→Purple cycle

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Purple Team validation.<br>
**Lab difficulty:** D1 — Guided: known operation with explicit steps.<br>
**Demonstrated professional depth:** T3 — Integrated: evidence across systems/roles, handoff, remediation, and independent retest.<br>
**Suggested certification path:** MITRE ATT&CK Defender Purple Teaming Methodology and Red/Blue cross-validation; Purple 00–29 provides methodological practice, not equivalence. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>

**Estimated time:** 60 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Know Red/Blue 20 and follow the Purple 21 runbook.<br>
**Objective:** Complete a runbook-driven known test, defensive signal, fix, and retest.

## Preparation

Read `../../src/REGLAS.md`. The exclusive Compose profile is `purple-21`. From the repository root, run `src\scripts\iniciar-laboratorio.ps1 -Team purple -Number 21`. The launcher stops other services in this project before starting this lab. Practice API: `http://127.0.0.1:8082`. Corrected reference API: `http://127.0.0.1:8083`. Stop the lab with `src\scripts\detener-laboratorio.ps1`. Artifact: `../../src/laboratorio/api-lab/README.md`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Start `purple-21`, run the fixed API comparison from the root, and match each result to synthetic events using the documented handoff order.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
