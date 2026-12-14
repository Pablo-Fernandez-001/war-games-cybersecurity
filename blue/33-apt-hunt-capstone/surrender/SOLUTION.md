# Blue 33 — Solution (spoiler)

Only open this after attempting the lab.

## Reconstructed kill chain

1. **Initial access:** `WS-07`, `2026-10-01T13:12:00Z` — `wscript.exe` spawned by
   `outlook.exe` (macro-enabled attachment).
2. **Persistence:** `scheduled_task` — `\Microsoft\Windows\UpdateSync` created 13:15Z,
   masquerading as a system task.
3. **Discovery:** `net group /domain` on WS-07, 2026-10-05 (living-off-the-land).
4. **Lateral movement:** WS-07 → `FILE-03`, 2026-10-09 (reused credential).
5. **Collection/staging:** ~700 MB archive on FILE-03, 2026-10-14.
6. **Exfiltration:** chunked egress to `203.0.113.200`, `2026-10-18`.
7. **Dwell time:** 2026-10-01 → 2026-10-18 = **17 days**.

Noise to discard: the 2026-10-02 benign patch reboot, and logons on 2026-09-14 and
2026-11-02.

## answers.json

```json
{ "initial_access_host": "WS-07",
  "initial_access_time": "2026-10-01T13:12:00Z",
  "persistence_mechanism": "scheduled_task",
  "exfil_dest": "203.0.113.200",
  "dwell_days": 17 }
```

```powershell
python .\src\labs\malware-range\verify.py apt --answers answers.json
# -> PASS
```

## Root-cause control gap

No alert on **scheduled-task creation** and no **egress-volume baseline** let the
intrusion persist and exfiltrate unseen for 17 days. Eradication: remove the task,
rotate the reused credential, rebuild FILE-03 from known-good, and block the exfil
destination. Detection to add: task-creation alerting + outbound-volume anomaly per
host, correlated across EDR/auth/netflow/DNS.

**Real-world lesson:** long dwell plus living-off-the-land defeats signatures; you
catch APTs by **behavioral correlation across sources** and by alerting on the quiet
steps (persistence, unusual egress), not just the loud ones.
