# 27 — Kubernetes posture review

**Spanish:** [Lab guide](GUIA.es.md) · [Spoiler solution](surrender/SOLUCION.es.md)

**Team:** Authorized Red Team.<br>
**Lab difficulty:** D4 — Advanced: multiple components, ambiguous evidence, and consequential decisions.<br>
**Demonstrated professional depth:** T1 — Work sample: bounded analysis; full operation is not demonstrated.<br>
**Suggested certification path:** CREST CCRTS, OffSec OSEP/PEN-300, and relevant Black Hat Training with an optional exam where offered; Red 00–29 is supplementary, not complete preparation. See `src\CERTIFICACIONES.md`; this is not an official equivalence.<br>
**Suggested lab focus:** Black Hat Training topics in Kubernetes/container hardening; defensive analysis, no cluster operations.<br>

**Estimated time:** 90 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Understand Kubernetes workloads, RBAC, identities, and network policies.<br>
**Objective:** Prioritize identity, workload, and network controls from synthetic cluster evidence.

## Preparation

Read `../../src/REGLAS.md`. This is an offline/tabletop lab: it needs no container and consumes no Docker resources. Analyze only the specified artifact. Artifact: `../../src/laboratorio/cert-prep/evidence/kubernetes-audit.jsonl`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Review `kubernetes-audit.jsonl`; rank excessive permissions, mounted token, unsigned image, and missing policy by impact and evidence.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
