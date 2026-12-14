# FINAL BOSS 05 - Solution (spoiler)

Only open this after you have cleared the mission yourself.

## Reference submission (`answers.json`)

Save this and run
`python .\src\labs\final-boss\mission.py 05 --submit answers.json` -> **MISSION CLEARED**.

```json
{
  "red": {
    "initial_access_host": "WS-07",
    "persistence_mechanism": "scheduled_task",
    "exfil_dest": "203.0.113.200",
    "dwell_days": 17
  },
  "blue": {
    "initial_access_host": "WS-07",
    "dwell_days": 17,
    "iocs": [
      "203.0.113.200",
      "scheduled_task UpdateSync"
    ]
  },
  "purple": {
    "detection_validated": true,
    "control_gap": "no scheduled-task alerting; no egress baseline"
  }
}
```

## Why each phase passes

- **RED** - Emulate and state the APT kill chain: initial-access host, persistence mechanism, exfil destination, and the dwell time in days.
- **BLUE** - Reconstruct the chain from noisy multi-source telemetry and extract IOCs (incl. the exfil destination and the scheduled task).
- **PURPLE** - Validate the detection fires on the chain and name the control gap (no scheduled-task alerting, no egress baseline) that enabled 17-day dwell.

Every value above comes from the range's own engines (`host.py`, `simulator.py`,
`app.py`, `phishing.py`, `triage.py`, `puzzle.py`), so the grade is deterministic. The
gate means a team's work is only credited once the work it depends on is correct - exactly
how a real incident hands off from offense to defense to validation.

**Spartan close:** Seventeen days they lived in your walls. Reconstruct every step, or they return tomorrow. This is the proving ground.
