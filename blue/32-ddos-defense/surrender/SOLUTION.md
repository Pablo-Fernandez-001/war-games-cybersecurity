# Blue 32 — Solution (spoiler)

Only open this after attempting the lab.

## Classification

- **Volumetric attackers:** `203.0.113.1`–`203.0.113.50` — 60 complete requests each
  inside ~10 s. Per-IP count is an order of magnitude above any legit user.
- **Slowloris attackers:** `198.51.100.1`–`198.51.100.6` — only 2 requests each, but
  `kind: "partial"` with `held: 180`. Invisible to a rate limit; caught by timeout.
- **Flash crowd (do NOT block):** `192.0.2.100`–`192.0.2.139` — 5 complete requests
  each. Higher aggregate volume than normal, but per-IP it is ordinary human traffic.
- **Normal users:** `192.0.2.1`–`192.0.2.25` — 3 complete requests each.

## Rule that passes

```json
{ "per_ip_rate_limit": 20, "slowloris_timeout": 60 }
```

```powershell
python .\src\labs\malware-range\verify.py ddos --rule rule.json
# attackers blocked: 56/56 ; flash crowd wrongly blocked: none ; PASS
```

Why these numbers: legit/flash peak at 5 requests/IP, volumetric sits at 60, so any
limit in `(5, 60)` works — `20` leaves margin. Slowloris holds 180 s, so any timeout
below 180 catches it — `60` is safe. A limit of `4` would block the flash crowd
(FAIL); omitting the timeout misses all slowloris IPs (FAIL).

**Real-world lesson:** rate-limit **per client**, never globally, or you turn a flash
crowd into a self-inflicted outage. Volumetric and low-and-slow are different attacks
needing different controls; defense is layered (edge rate limits + connection
timeouts + upstream scrubbing/anycast for large volumetric floods).
