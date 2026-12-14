# FINAL BOSS 07 - Solution (spoiler)

Only open this after you have cleared the mission yourself.

## Reference submission (`answers.json`)

Save this and run
`python .\src\labs\final-boss\mission.py 07 --submit answers.json` -> **MISSION CLEARED**.

```json
{
  "red": {
    "phishing": [
      "e2"
    ],
    "admin_token": "SYNTHETIC-admin-token-7F3A",
    "dmz_status": 200,
    "flag": "SYNTHETIC{the_obscure_path_rewards_the_patient}"
  },
  "blue": {
    "rules": [
      "union select",
      "' or '",
      "../",
      "<script"
    ],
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
    "exfil_dest": "203.0.113.200",
    "dwell_days": 17
  },
  "purple": {
    "fixes": [
      "use parameterized queries",
      "enforce object-level authorization by owner",
      "normalize the path and allowlist",
      "escape/encode output with CSP"
    ],
    "dmz_hardened": 403,
    "controls": [
      "attachment_sandboxing",
      "awareness_training",
      "dmarc_spf_dkim",
      "link_rewriting_or_url_sandboxing",
      "mfa_phishing_resistant",
      "user_reporting_button"
    ],
    "lessons": {
      "red": "chain footholds",
      "blue": "detect+recover",
      "purple": "validate"
    }
  }
}
```

## Why each phase passes

- **RED** - Breach end to end: identify the BEC foothold, exploit the web app for the admin token, breach the DMZ (cross-owner 200), and recover the final puzzle flag.
- **BLUE** - Detect the web attacks, eradicate and recover the ransomware host, and reconstruct the APT facts - all three at once.
- **PURPLE** - Harden every layer (web fixes, DMZ 403, phishing controls) and sign off a BALANCED after-action with one lesson per team.

Every value above comes from the range's own engines (`host.py`, `simulator.py`,
`app.py`, `phishing.py`, `triage.py`, `puzzle.py`), so the grade is deterministic. The
gate means a team's work is only credited once the work it depends on is correct - exactly
how a real incident hands off from offense to defense to validation.

**Spartan close:** Mordor. Everything at once, no map, strict gates. Barefoot and legless - and still you walk. If you clear this, the certifications will feel like a rest.
