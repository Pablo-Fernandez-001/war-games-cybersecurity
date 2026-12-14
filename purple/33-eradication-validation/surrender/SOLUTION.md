# Purple 33 — Solution (spoiler)

Only open this after attempting the lab.

## Compromised inventory

- Bot **process**: `pid 2075` `wscript.exe` (`bot.js`). Legitimate: `pid 410 svchost.exe`.
- **Persistence**: `run-botclient`.
- **C2 connections**: `b1` and `b2`, both `203.0.113.9:6667` (IRC-like).
- **Tampered hosts**: `timeserver.example → 203.0.113.9`.
- **Disabled defense**: `firewall`.

## Validation matrix

| Plan | missed | collateral | Result |
|---|---|---|---|
| kill 2075 · rm run-botclient · block b1,b2 · restore_hosts · enable firewall | none | none | **PASS** |
| block only `b1` | connection b2 | none | FAIL |
| also kill `410` | none | killed legit pid 410 | FAIL |

```powershell
python .\src\labs\compromised-host\ir.py botnet --plan plan.json   # the full plan -> PASS
```

## Sign-off criterion

Clean = every malicious process/persistence/connection removed **and** hosts restored
**and** firewall re-enabled **and** no legitimate artifact touched — proven
independently. Re-compromise risk: a surviving persistence entry or the still-open
firewall is enough for the bot to return; monitor for the Run-key recreation and
outbound `:6667` to catch re-infection fast.

**Lesson:** "we remediated" means nothing until validated. Partial eradication (missing
one of two C2 channels) and collateral damage (killing real `svchost`) are the two most
common real-world failures — your validation must catch both.
