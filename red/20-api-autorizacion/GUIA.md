# 20 — Local API authorization matrix

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Authorized Red Team.<br>
**Lab difficulty:** D2 — Applied: bounded evidence and limited alternatives.<br>
**Demonstrated professional depth:** T2 — Local operational practice: executable task with reproducible result and verification.<br>
**Suggested certification path:** CREST CCRTS, OffSec OSEP/PEN-300, and relevant Black Hat Training with an optional exam where offered; Red 00–29 is supplementary, not complete preparation. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>

**Estimated time:** 90 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Know HTTP, lab authentication, and basic authorization criteria.<br>
**Objective:** Verify four authorization decisions on a local target with fictional identities and records.

## Preparation

Read `../../src/REGLAS.md`. The exclusive Compose profile is `red-20`. From the repository root, run `src\scripts\iniciar-laboratorio.ps1 -Team red -Number 20`. The launcher stops other services in this project before starting this lab. Practice API: `http://127.0.0.1:8082`. Stop the lab with `src\scripts\detener-laboratorio.ps1`. Artifact: `../../src/laboratorio/api-lab/README.md`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Run `python src\laboratorio\api-lab\check_matrix.py`; classify responses with the access matrix and document synthetic evidence. A nonzero exit is expected when the cross-owner case is detected.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
