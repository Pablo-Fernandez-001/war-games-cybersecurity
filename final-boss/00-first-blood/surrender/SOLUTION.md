# FINAL BOSS 00 - Solution (spoiler)

Only open this after you have cleared the mission yourself.

## Reference submission (`answers.json`)

Save this and run
`python .\src\labs\final-boss\mission.py 00 --submit answers.json` -> **MISSION CLEARED**.

```json
{
  "red": {
    "footholds": [
      "conn:c1",
      "defense:realtime_protection",
      "hosts:backup.example",
      "persist:run-updatesync",
      "pid:4821"
    ],
    "seed": "3f91a2c7d05e4b16"
  },
  "blue": {
    "plan": {
      "kill_pids": [
        4821
      ],
      "remove_persistence": [
        "run-updatesync"
      ],
      "block_connections": [
        "c1"
      ],
      "restore_hosts": true,
      "enable_defenses": [
        "realtime_protection"
      ],
      "decrypt_key": "b52d336c12e449731b52a22fdd051d1e"
    }
  },
  "purple": {
    "counterfactual": {
      "kill_pids": [
        4821
      ],
      "remove_persistence": [
        "run-updatesync"
      ],
      "block_connections": [
        "c1"
      ],
      "restore_hosts": true,
      "enable_defenses": [
        "realtime_protection"
      ]
    },
    "control_gap": "no offline/immutable backups; realtime protection disabled"
  }
}
```

## Why each phase passes

- **RED** - Treat it as a compromise assessment: enumerate every foothold (process, persistence, C2, hosts-file, disabled defense) and recover the key seed the dropper leaked in its command line.
- **BLUE** - Eradicate exactly the malicious artifacts (never the legit PID), re-enable the disabled defense, restore the hosts file, and DECRYPT the files with the recovered key.
- **PURPLE** - Prove a plan missing one step FAILS, and name the control gap (offline/immutable backups + disabled AV) that let impact happen.

Every value above comes from the range's own engines (`host.py`, `simulator.py`,
`app.py`, `phishing.py`, `triage.py`, `puzzle.py`), so the grade is deterministic. The
gate means a team's work is only credited once the work it depends on is correct - exactly
how a real incident hands off from offense to defense to validation.

**Spartan close:** One locked host. If you cannot cleanly recover one machine, you cannot recover a fleet.
