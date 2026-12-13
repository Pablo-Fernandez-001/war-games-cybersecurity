# Shared lab resources

This directory contains support shared by all three tracks:

- `labs/web-demo/`: practice target and hardened reference.
- `labs/api-lab/`: authorization API with synthetic data and a corrected reference.
- `labs/cert-prep/`: synthetic multi-source case and fixed local verification matrix.
- `labs/dmz-range/`: loopback gateways and private APIs for multi-zone practice, with one synthetic authorization flaw and a corrected reference.
- `labs/behavior-sim/`: D1–D4 in-memory incident replay with virtual containment controls; no malware or real host/network effects.
- `labs/blue/`: synthetic events and a defensive analyzer.
- `labs/synthetic/`: offline network, DNS, BLE, assembly, data, and incident samples.
- `scripts/`: one-lab launcher and catalog generator.
- `RUBRIC.md`: local rubric and international framework references.
- `CERTIFICATIONS.md`: suggested paths toward legitimate penetration-testing/Red Team credentials and coverage limits.
- `SAFETY.md`: scope and safety.
- `CONTRIBUTING.md`: contribution guidance.

The root Compose file points to these paths. Labs and their indexes live outside `src/`, directly under `red/`, `blue/`, and `purple/`.
