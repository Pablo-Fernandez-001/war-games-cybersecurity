# Purple 30 — Solution (spoiler)

Only open this after attempting the lab.

## Destination profiles

- **`203.0.113.47` (C2):** ~60 connections at a ~60 s mean interval, jitter stdev
  ~3 s, ~512 bytes each. The beacon.
- **`198.51.100.123` (NTP near-miss):** 56 connections at a 64 s interval, near-zero
  jitter, **76 bytes**. Periodic and frequent — the trap.
- **Benign web addresses:** bursty, random intervals (high jitter), large/variable bytes.

## Rule that passes

```json
{ "min_count": 30, "min_bytes": 200, "max_interval_stdev": 10,
  "min_mean_interval": 50, "max_mean_interval": 70 }
```

```powershell
python .\src\labs\malware-range\verify.py beacon --rule rule.json
# flagged destinations: ['203.0.113.47']
# recall=1.00 precision=1.00
# PASS
```

Two independent features each exclude NTP: its period (64 s) falls outside the
`[50,70]` window, and its payload (76 B) is below `min_bytes: 200`. Either alone
removes the false positive; use both for margin. A rule with only
`{min_count, max_interval_stdev}` flags NTP too and FAILs.

**Real-world lesson:** beacon hunting is feature engineering, not a single
threshold. Period regularity plus payload consistency separates C2 from benign
periodic jobs, and you must measure precision against realistic near-misses before
trusting a rule in production.
