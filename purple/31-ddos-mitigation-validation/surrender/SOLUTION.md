# Purple 31 — Solution (spoiler)

Only open this after attempting the lab.

## Validation matrix

| Rule under test | Attackers blocked | Flash crowd preserved | Result |
|---|---|---|---|
| `{per_ip_rate_limit: 20, slowloris_timeout: 60}` | 56/56 | yes | **PASS** |
| `{per_ip_rate_limit: 4, slowloris_timeout: 60}` | 56/56 | **no** (flash crowd blocked) | FAIL |
| `{per_ip_rate_limit: 20}` (no timeout) | 50/56 (6 slowloris missed) | yes | FAIL |

```powershell
python .\src\labs\malware-range\verify.py ddos --rule rule.json   # with the first rule -> PASS
```

## Residual risk

A distributed botnet that keeps each IP **just under** `per_ip_rate_limit` (e.g. 19
requests from thousands of IPs) defeats a per-IP limit — aggregate volume is the
problem but no single IP crosses the line. Next controls: challenge/JS or proof-of-work
for new clients, reputation/ASN filtering, upstream scrubbing/anycast capacity, and
behavioral anomaly detection on aggregate request rate, not per IP alone.

**SLO example:** during an active mitigation, false-positive rate on legitimate users
≤ 0.1%, monitored by comparing blocked-vs-served ratios against a known-good baseline.

**Real-world lesson:** a mitigation is only validated when both halves pass — full
attacker recall **and** near-zero legitimate collateral — and when you have named the
evasion it cannot stop.
