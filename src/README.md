# Shared lab resources

This directory contains support shared by all three tracks:

- `laboratorio/web-demo/`: practice target and hardened reference.
- `laboratorio/api-lab/`: authorization API with synthetic data and a corrected reference.
- `laboratorio/cert-prep/`: synthetic multi-source case and fixed local verification matrix.
- `laboratorio/dmz-range/`: loopback gateways and private APIs for multi-zone practice, with one synthetic authorization flaw and a corrected reference.
- `laboratorio/blue/`: synthetic events and a defensive analyzer.
- `laboratorio/sintetico/`: offline network, DNS, BLE, assembly, data, and incident samples.
- `scripts/`: one-lab launcher and catalog generator.
- `ESCALA.md`: local rubric and international framework references.
- `CERTIFICACIONES.md`: suggested paths toward legitimate penetration-testing/Red Team credentials and coverage limits.
- `REGLAS.md`: scope and safety.
- `CONTRIBUTING.md`: contribution guidance.

The root Compose file points to these paths. Labs and their indexes live outside `src/`, directly under `red/`, `blue/`, and `purple/`.
