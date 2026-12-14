# Red 30 — Solution (spoiler / reference plan)

Only open this after attempting the lab. This is a reference emulation brief, not
the only correct answer.

| Scenario | Key observables (telemetry) | ATT&CK tactic (example) | Expected detection | Pass criterion |
|---|---|---|---|---|
| Ransomware | `winword→wscript→svohost` on WS-01; lateral `virtual_contact` WS-01→FILE-01; `virtual_file_impact` burst; seed in `commandline` | Initial Access, Execution, Lateral Movement, Impact | Office app spawning a scripting host, then a file-rewrite burst on a share | Blue 30: patient zero WS-01, start 09:02:10Z, recover all files |
| Worm | infection edges from H3; no inbound edge to H3; `ADMIN` benign fan-out | Lateral Movement, Propagation | New-host-to-new-host contacts over a vulnerable service, excluding ADMIN pushes | Blue 31: patient zero H3; isolating H3 → infected set empty |
| C2 beacon | periodic ~60 s connections to `203.0.113.47` with jitter and consistent bytes | Command and Control | Periodic egress with low jitter and consistent payload, period ≠ NTP | Purple 30: recall 1.0, no NTP false positive |

## Evasion appendix (expert)

- **Ransomware:** clear key material from process args / keep it only in memory →
  compensating control: memory capture in live response; immutable offline backups.
- **Worm:** slow propagation below the correlation window → control: segmentation
  caps blast radius regardless of timing.
- **Beacon:** widen jitter beyond the `max_interval_stdev` → control: long-window
  periodicity analysis (FFT/autocorrelation) and destination reputation, not a
  single stdev threshold.

**Lesson:** a good emulation plan specifies the *detection and its pass criterion*
up front, and survives its own evasion analysis before handoff.
