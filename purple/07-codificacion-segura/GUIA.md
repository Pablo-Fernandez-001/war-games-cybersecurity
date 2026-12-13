# 07 — Controlled decoding

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Purple Team validation.<br>
**Lab difficulty:** D1 — Guided: known operation with explicit steps.<br>
**Demonstrated professional depth:** T0 — Exposure: recognition or guided reading.<br>
**Suggested certification path:** MITRE ATT&CK Defender Purple Teaming Methodology and Red/Blue cross-validation; Purple 00–29 provides methodological practice, not equivalence. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>

**Estimated time:** 15 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** None; knowing Base64 is reversible encoding is helpful.<br>
**Objective:** Validate local handling of encoded data.

## Preparation

Read `../../src/REGLAS.md`. This is an offline/tabletop lab: it needs no container and consumes no Docker resources. Analyze only the specified artifact. Artifact: `../../src/laboratorio/sintetico/decodificacion/mensaje.txt`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Decode the harmless sample locally and review how the finding is reported.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
