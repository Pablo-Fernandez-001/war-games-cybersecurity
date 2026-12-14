# FINAL BOSS 02 - Solution (spoiler)

Only open this after you have cleared the mission yourself.

## Reference submission (`answers.json`)

Save this and run
`python .\src\labs\final-boss\mission.py 02 --submit answers.json` -> **MISSION CLEARED**.

```json
{
  "red": {
    "practice_status": 200,
    "path": "client -> gateway -> internal api"
  },
  "blue": {
    "reference_status": 403
  },
  "purple": {
    "cross_owner_denied": 403,
    "owner_preserved": 200,
    "backend_unpublished": true
  }
}
```

## Why each phase passes

- **RED** - Through the DMZ gateway reach the unpublished private API and demonstrate the cross-owner (broken object-level authorization) read.
- **BLUE** - Correlate that the hardened reference denies the identical request, confirming the fix.
- **PURPLE** - Validate the triad: cross-owner denied, owner preserved, backend still unpublished - segmentation is NOT access control.

Every value above comes from the range's own engines (`host.py`, `simulator.py`,
`app.py`, `phishing.py`, `triage.py`, `puzzle.py`), so the grade is deterministic. The
gate means a team's work is only credited once the work it depends on is correct - exactly
how a real incident hands off from offense to defense to validation.

**Spartan close:** The wall hid the keep's door; it did not lock it. Walk in, then make the lock real.
