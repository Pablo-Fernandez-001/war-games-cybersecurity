# 12 — Purple containment and recovery validation

**Team:** Purple Team validation.<br>
**Lab difficulty:** D4 — Advanced: multiple components, ambiguous evidence, and consequential decisions.<br>
**Demonstrated professional depth:** T3 — Integrated: evidence across systems/roles, handoff, remediation, and independent retest.<br>
**Suggested certification path:** MITRE ATT&CK Defender Purple Teaming Methodology and Red/Blue cross-validation; Purple 00–29 provides methodological practice, not equivalence. See `src\CERTIFICATIONS.md`; this is not an official equivalence.<br>
**Suggested lab focus:** MITRE Purple topics: independently validate detection, containment, backup controls, and recovery.<br>

**Estimated time:** 180 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Know incident roles, evidence preservation, network segmentation, backups, and restoration validation.<br>
**Objective:** Independently verify that simulated controls reduce virtual impact without isolating unrelated assets.

## Preparation

Read `../../src/SAFETY.md`. The exclusive Compose profile is `purple-12`. From the repository root, run `src\scripts\start-lab.ps1 -Team purple -Number 12`. The launcher stops other services in this project before starting this lab. This one-shot container replays fixed fictional events entirely in memory; it has no network or host-file access and executes no malware. Rerun a stage with `docker compose --profile purple-12 run --rm behavior-sim-purple --role purple --stage D1`; add `--isolate WS-01 --protect-backup` to compare virtual controls. Artifact: `../../src/labs/behavior-sim/README.md`.

> **Windows antivirus notice:** This lab contains no executable ransomware; its container replays fixed synthetic events only. Defender or another antivirus may still flag ransomware-themed files. Do not disable protection, add exclusions, or restore/run a quarantined file; check the exact alert and path first. See `../../src/SAFETY.md`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Run stages D1–D4 in baseline and controlled modes; test positive, negative, benign-noise, delayed-event, and recovery cases.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Checklist — what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Scope confirmed; time, source, and synthetic evidence recorded
- [ ] Objective met: Independently verify that simulated controls reduce virtual impact without isolating unrelated assets.
- [ ] Impact and limits explained; no unrelated systems or devices touched
- [ ] Mitigation or detection proposed, with a defined retest
- [ ] Result verified (the lab's verifier/acceptance passes, or your evidence is reproducible) and checked against `surrender/`
- [ ] Deliverable written: objective, observation, evidence, risk, control, closure

## Expert gauntlet — provisional D4/T3 stretch

This optional extension is intentionally harder than the base lab; its local D4/T3 rating is provisional, not a certification equivalence. First reproduce the base result. Then create a benign near-match and one missing, delayed, or contradictory evidence item in a disposable copy or worksheet—never alter source evidence or use real systems.

Run a blind control validation with one legitimate positive, one denied negative, and one benign near-match. Require an independent retest, regression check, evidence trail, and explicit residual-risk decision.

Pass only when a second reviewer can reproduce your evidence, the positive and negative cases meet their stated criteria, and the remediation does not create an unexplained regression. Record assumptions and residual uncertainty.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
