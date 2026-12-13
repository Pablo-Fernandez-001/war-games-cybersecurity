# 00 — Duckling: Red ↔ Blue

**Team:** Purple Team validation.<br>
**Lab difficulty:** D2 — Applied: bounded evidence and limited alternatives.<br>
**Demonstrated professional depth:** T1 — Work sample: bounded analysis; full operation is not demonstrated.<br>
**Suggested certification path:** MITRE ATT&CK Defender Purple Teaming Methodology and Red/Blue cross-validation; Purple 00–29 provides methodological practice, not equivalence. See `src\CERTIFICATIONS.md`; this is not an official equivalence.<br>

**Estimated time:** 25 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Complete the Red 00 and Blue 00 guides.<br>
**Objective:** Correlate a local observation with telemetry and a control.

## Preparation

Read `../../src/SAFETY.md`. The exclusive Compose profile is `purple-00`. From the repository root, run `src\scripts\start-lab.ps1 -Team purple -Number 00`. The launcher stops other services in this project before starting this lab. Training target: `http://127.0.0.1:8080`. Hardened reference: `http://127.0.0.1:8081`. Stop the lab with `src\scripts\stop-lab.ps1`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Compare `/public-config` on the training target and hardened reference.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
