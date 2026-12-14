# FINAL BOSS 01 - Solution (spoiler)

Only open this after you have cleared the mission yourself.

## Reference submission (`answers.json`)

Save this and run
`python .\src\labs\final-boss\mission.py 01 --submit answers.json` -> **MISSION CLEARED**.

```json
{
  "red": {
    "admin_token": "SYNTHETIC-admin-token-7F3A",
    "flag": "SYNTHETIC-FLAG-7a1c9e2b"
  },
  "blue": {
    "rules": [
      "union select",
      "' or '",
      "../",
      "<script"
    ]
  },
  "purple": {
    "fixes": [
      "use parameterized queries",
      "enforce object-level authorization by owner",
      "normalize the path and allowlist",
      "escape/encode output with CSP"
    ]
  }
}
```

## Why each phase passes

- **RED** - Exploit the live vuln-web target (lab red/32): extract the admin credential via SQLi and read the out-of-webroot secret via path traversal.
- **BLUE** - Write SIEM detection rules (web-detect) that catch every attack class with ZERO false positives.
- **PURPLE** - Specify the correct class-level fix for each of the four bugs and prove the exploit dies without breaking the feature.

Every value above comes from the range's own engines (`host.py`, `simulator.py`,
`app.py`, `phishing.py`, `triage.py`, `puzzle.py`), so the grade is deterministic. The
gate means a team's work is only credited once the work it depends on is correct - exactly
how a real incident hands off from offense to defense to validation.

**Spartan close:** A single web form is the whole kingdom's gate. Open it, then weld it shut.
