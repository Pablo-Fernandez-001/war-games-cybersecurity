# FINAL BOSS 03 - Solution (spoiler)

Only open this after you have cleared the mission yourself.

## Reference submission (`answers.json`)

Save this and run
`python .\src\labs\final-boss\mission.py 03 --submit answers.json` -> **MISSION CLEARED**.

```json
{
  "red": {
    "patient_zero": "H3",
    "decoy": "ADMIN"
  },
  "blue": {
    "infected_count": 8,
    "contain": "H3"
  },
  "purple": {
    "contain": "H3",
    "control": "network segmentation"
  }
}
```

## Why each phase passes

- **RED** - Find patient zero (the only host with no inbound infection edge) and reject the benign high-fan-out decoy (ADMIN).
- **BLUE** - Size the uncontained blast radius and choose the one host whose isolation stops everything.
- **PURPLE** - Prove isolating patient zero halts the spread, and recommend segmentation as the durable control. (Gated on BOTH red and blue.)

Every value above comes from the range's own engines (`host.py`, `simulator.py`,
`app.py`, `phishing.py`, `triage.py`, `puzzle.py`), so the grade is deterministic. The
gate means a team's work is only credited once the work it depends on is correct - exactly
how a real incident hands off from offense to defense to validation.

**Spartan close:** Fire spreads while you deliberate. Red and Blue fight in parallel; only together do you prove it is out.
