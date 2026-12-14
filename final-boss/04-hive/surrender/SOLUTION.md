# FINAL BOSS 04 - Solution (spoiler)

Only open this after you have cleared the mission yourself.

## Reference submission (`answers.json`)

Save this and run
`python .\src\labs\final-boss\mission.py 04 --submit answers.json` -> **MISSION CLEARED**.

```json
{
  "red": {
    "c2": "203.0.113.47",
    "beacon_period": 60
  },
  "blue": {
    "plan": {
      "kill_pids": [
        2075
      ],
      "remove_persistence": [
        "run-botclient"
      ],
      "block_connections": [
        "b1",
        "b2"
      ],
      "restore_hosts": true,
      "enable_defenses": [
        "firewall"
      ]
    }
  },
  "purple": {
    "block_c2": "203.0.113.47",
    "detection": "fixed period, low jitter, constant bytes"
  }
}
```

## Why each phase passes

- **RED** - Identify the C2 destination and measure the ~60s beacon period, distinguishing it from the NTP decoy.
- **BLUE** - Eradicate the bot end to end: process, persistence, BOTH C2 channels, and re-enable the firewall.
- **PURPLE** - Validate the C2 block and that detection keys on period/jitter/byte-size, not destination alone.

Every value above comes from the range's own engines (`host.py`, `simulator.py`,
`app.py`, `phishing.py`, `triage.py`, `puzzle.py`), so the grade is deterministic. The
gate means a team's work is only credited once the work it depends on is correct - exactly
how a real incident hands off from offense to defense to validation.

**Spartan close:** The hive beats like a clock. Hear the rhythm the noise hides, then silence it.
