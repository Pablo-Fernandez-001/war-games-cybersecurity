# Synthetic package for advanced practice

This case is shared by Red 22–24, Blue 22–24, and Purple 22–24. It contains only fictional identities, responses, traces, and records; it does not represent real traffic or an organization.

- `evidence/scope.json`: local scope, expected access policy, and scenario version.
- `evidence/web-events.jsonl`, `evidence/api-events.jsonl`: practice/reference observations with noise and incomplete correlations.
- `evidence/flows.csv`: synthetic summary to treat as limited corroboration, not proof of identity.
- `verify_controls.py`: fixed matrix for `127.0.0.1:8080–8083`. It accepts only `--practice` or `--full`; hosts cannot be configured.

The practice case intentionally exposes a cross-owner authorization flaw and fictional public configuration. The hardened reference preserves owner reads and denies cross-owner/anonymous access. Exercises require no payloads, real credentials, evasion, persistence, or access to external networks.
