# 14 — Ransomware-like behavior simulation

**Team:** Defensive Blue Team.<br>
**Lab difficulty:** D4 — Advanced: multiple components, ambiguous evidence, and consequential decisions.<br>
**Demonstrated professional depth:** T3 — Integrated: evidence across systems/roles, handoff, remediation, and independent retest.<br>
**Suggested certification path:** GIAC GSE as a broad expert path; GCFA/GCIA for defensive specializations and relevant Black Hat Training; Blue 00–29 provides partial practice. See `src\CERTIFICATIONS.md`; this is not an official equivalence.<br>
**Suggested lab focus:** GSE/GCFA/GCIH topics: behavioral detection, evidence quality, proportional containment, and recovery validation.<br>

**Estimated time:** 180 min (estimate; not yet measured with cohorts).<br>
**Prerequisites:** Read synthetic JSONL, reason about endpoint telemetry gaps, and know incident containment and recovery fundamentals.<br>
**Objective:** Detect and contain a staged fictional incident without executing malware or changing files.

## Preparation

Read `../../src/SAFETY.md`. The exclusive Compose profile is `blue-14`. From the repository root, run `src\scripts\start-lab.ps1 -Team blue -Number 14`. The launcher stops other services in this project before starting this lab. This one-shot container replays fixed fictional events entirely in memory; it has no network or host-file access and executes no malware. Rerun a stage with `docker compose --profile blue-14 run --rm behavior-sim-blue --role blue --stage D1`; add `--isolate WS-01 --protect-backup` to compare virtual controls. Artifact: `../../src/labs/behavior-sim/README.md`.

> **Windows antivirus notice:** This lab contains no executable ransomware; its container replays fixed synthetic events only. Defender or another antivirus may still flag ransomware-themed files. Do not disable protection, add exclusions, or restore/run a quarantined file; check the exact alert and path first. See `../../src/SAFETY.md`.

## Exercise

1. Confirm exact scope and record time, source, and synthetic evidence.
2. Run stages D1–D4; correlate synthetic process, trust-edge, impact, and recovery events. Compare baseline with `--isolate` and `--protect-backup` counterfactuals.
3. Explain impact and limits; do not test unrelated systems or devices.
4. Propose a mitigation or detection and define how to verify the retest.

## Checklist — what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Scope confirmed; time, source, and synthetic evidence recorded
- [ ] Objective met: Detect and contain a staged fictional incident without executing malware or changing files.
- [ ] Impact and limits explained; no unrelated systems or devices touched
- [ ] Mitigation or detection proposed, with a defined retest
- [ ] Result verified (the lab's verifier/acceptance passes, or your evidence is reproducible) and checked against `surrender/`
- [ ] Deliverable written: objective, observation, evidence, risk, control, closure

## Expert gauntlet — provisional D4/T3 stretch

This optional extension is intentionally harder than the base lab; its local D4/T3 rating is provisional, not a certification equivalence. First reproduce the base result. Then create a benign near-match and one missing, delayed, or contradictory evidence item in a disposable copy or worksheet—never alter source evidence or use real systems.

Build a detection that catches the lab's signal while rejecting a benign near-match. Add one synthetic evidence gap or time conflict, preserve uncertainty, and justify reversible containment with measurable outcomes.

Pass only when a second reviewer can reproduce your evidence, the positive and negative cases meet their stated criteria, and the remediation does not create an unexplained regression. Record assumptions and residual uncertainty.

## Deliverable

A concise record of objective, observation, evidence, risk, control, and closure criteria. Do not store secrets or personal data.
