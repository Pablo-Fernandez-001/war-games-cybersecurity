# Blue 34 — Solution (spoiler)

Only open this after attempting the lab.

## Infected inventory

- Malicious **process**: `pid 4821` `svohost.exe` (commandline leaks `/id 3f91a2c7d05e4b16`).
- **Persistence**: `run-updatesync` (registry Run → svohost.exe).
- **C2 connection**: `c1` → `203.0.113.200:443`.
- **Tampered hosts**: `backup.example → 203.0.113.200`.
- **Disabled defense**: `realtime_protection`.
- **Encrypted files**: `Q4-figures.xlsx`, `contract.docx`, `clients.csv`.
- Legitimate (do NOT touch): `pid 512 explorer.exe`.

## Key recovery

```powershell
python -c "import hashlib;print(hashlib.sha256(bytes.fromhex('3f91a2c7d05e4b16')).digest()[:16].hex())"
# -> b52d336c12e449731b52a22fdd051d1e
```

## plan.json

```json
{ "kill_pids": [4821],
  "remove_persistence": ["run-updatesync"],
  "block_connections": ["c1"],
  "restore_hosts": true,
  "enable_defenses": ["realtime_protection"],
  "decrypt_key": "b52d336c12e449731b52a22fdd051d1e" }
```

```powershell
python .\src\labs\compromised-host\ir.py ransomware --plan plan.json
# missed IOCs: none ; collateral damage: none ; files recovered (decrypted): yes ; PASS
```

**Lesson:** eradication must be complete *and* precise — kill `explorer.exe` and you've
DoS'd the user. Recovery via key works here, but the real control is **offline,
immutable backups**: with them, decryption is a convenience, not your only lifeline.
