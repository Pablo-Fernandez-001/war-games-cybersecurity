# 22 — Contradictory evidence package

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Authorized Red Team.<br>
**Lab difficulty:** D4 — Advanced: multiple components, ambiguous evidence, and consequential decisions.<br>
**Demonstrated professional depth:** T1 — Work sample: bounded analysis; full operation is not demonstrated.<br>
**Suggested certification path:** CREST CCRTS, OffSec OSEP/PEN-300, and relevant Black Hat Training with an optional exam where offered; Red 00–29 is supplementary, not complete preparation. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>

**Estimated time:** 120 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Read JSONL/CSV, normalize times, and reason about scope and versions.<br>
**Objective:** Analyze multi-service evidence with partially inconsistent timestamps, versions, and traces.

## Preparation

Read `../../src/REGLAS.md`. This is an offline/tabletop lab: it needs no container and consumes no Docker resources. Analyze only the specified artifact. Artifact: `../../src/laboratorio/cert-prep/evidence`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Review `scope.json`, web/API events, and `flows.csv`; distinguish observations, hypotheses, and uncorrelatable data. Submit analysis only; do not test or change services.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
