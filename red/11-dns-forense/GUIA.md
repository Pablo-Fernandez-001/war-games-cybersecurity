# 11 — DNS log forensics

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Authorized Red Team.<br>
**Lab difficulty:** D2 — Applied: bounded evidence and limited alternatives.<br>
**Demonstrated professional depth:** T1 — Work sample: bounded analysis; full operation is not demonstrated.<br>
**Suggested certification path:** CREST CCRTS, OffSec OSEP/PEN-300, and relevant Black Hat Training with an optional exam where offered; Red 00–29 is supplementary, not complete preparation. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>

**Estimated time:** 20 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Read event tables and timestamps.<br>
**Objective:** Interpret synthetic DNS records offline.

## Preparation

Read `../../src/REGLAS.md`. This is an offline/tabletop lab: it needs no container and consumes no Docker resources. Analyze only the specified artifact. Artifact: `../../src/laboratorio/sintetico/dns/queries.csv`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Group queries by name and client; identify repeated timing and separate observation from hypothesis.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
