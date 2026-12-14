# FINAL BOSS 06 - Solution (spoiler)

Only open this after you have cleared the mission yourself.

## Reference submission (`answers.json`)

Save this and run
`python .\src\labs\final-boss\mission.py 06 --submit answers.json` -> **MISSION CLEARED**.

```json
{
  "red": {
    "phishing": [
      "e1",
      "e2"
    ],
    "family": "ransomware"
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
    },
    "capabilities": [
      "file_encryption",
      "inhibit_recovery",
      "persistence",
      "ransom_note"
    ]
  },
  "purple": {
    "controls": [
      "attachment_sandboxing",
      "awareness_training",
      "dmarc_spf_dkim",
      "link_rewriting_or_url_sandboxing",
      "mfa_phishing_resistant",
      "user_reporting_button"
    ]
  }
}
```

## Why each phase passes

- **RED** - Classify which emails are phishing and triage the dropped sample's family (ransomware) from its behavior.
- **BLUE** - Eradicate and recover the resulting ransomware host, and list the sample's TRUE capabilities without over-claiming propagation.
- **PURPLE** - Design the full control program (DMARC/SPF/DKIM, URL + attachment sandboxing, phishing-resistant MFA, reporting, training).

Every value above comes from the range's own engines (`host.py`, `simulator.py`,
`app.py`, `phishing.py`, `triage.py`, `puzzle.py`), so the grade is deterministic. The
gate means a team's work is only credited once the work it depends on is correct - exactly
how a real incident hands off from offense to defense to validation.

**Spartan close:** The enemy knocks politely and you open the gate. Read the lie, then build the gate that reads it for you.
