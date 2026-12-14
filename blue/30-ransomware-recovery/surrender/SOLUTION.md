# Blue 30 — Solution (spoiler)

Only open this after attempting the lab.

## Kill chain

- **Patient zero: `WS-01`.** Chain `winword.exe` → `wscript.exe` (09:00:05, "patient zero") → `svohost.exe` (09:00:30).
- **Encryption start: `2026-11-04T09:02:10Z`** — first `virtual_file_impact` on `FILE-01` (`files=4`).
- **Affected hosts: `WS-01`, `FILE-01`.** `BACKUP-01` only received an *attempted* contact (09:03:30); `WS-02` is not affected.
- **Decoy:** `WS-02` `benign_logon` at 09:00:11 — unrelated, benign.
- **Pitfall:** `net view /all` at `09:00:12Z` is `late_telemetry` — its timestamp predates its arrival order; sort by timestamp, not stream order.

## Recovery

The payload event leaks the seed: `commandline": "svohost.exe /enc /id 3f91a2c7d05e4b16"`.

```powershell
python -c "import hashlib;print(hashlib.sha256(bytes.fromhex('3f91a2c7d05e4b16')).digest()[:16].hex())"
# -> b52d336c12e449731b52a22fdd051d1e
```

## answers.json

```json
{ "patient_zero": "WS-01",
  "encryption_start": "2026-11-04T09:02:10Z",
  "affected_hosts": ["WS-01", "FILE-01"],
  "containment": "WS-01" }
```

```powershell
python .\src\labs\malware-range\verify.py ransomware --answers answers.json --key b52d336c12e449731b52a22fdd051d1e
# -> PASS
```

`containment = WS-01`: isolating patient zero before 09:01:40 prevents the lateral
move to `FILE-01` and the later reach toward `BACKUP-01`.

**Real-world lesson:** key material in process arguments or memory is why live
response and memory capture matter; and why *immutable, offline* backups are the
control that makes "pay or lose data" a false dilemma.
