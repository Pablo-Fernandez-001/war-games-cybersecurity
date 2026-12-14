# Red 33 — Solution (spoiler)

Only open this after attempting the lab.

## Footholds (exactly these)

- `pid:3310` — `rundll32.exe` (commandline leaks `/k 9a2fbe4417c0d35e`)
- `persist:task-updatecheck` — scheduled task running `rundll32 cfg.bin`
- `conn:t1` — C2 `198.51.100.77:8443`

**Not** a foothold (trap): `persist:svc-audio` (Realtek Audio) is legitimate — do not
accuse it.

## Decrypt the C2 config

Seed `9a2fbe4417c0d35e` → key `sha256(seed)[:16]`:

```powershell
python -c "import hashlib;print(hashlib.sha256(bytes.fromhex('9a2fbe4417c0d35e')).digest()[:16].hex())"
# -> 1332edff7bd1fd084b6837ca5ea9dfc7
```

Decode `blob_b64` (base64 then XOR with that key) →
`C2=198.51.100.77:8443; campaign=SYNTHETIC-APT; drop=/ProgramData/cfg.bin`.

## answers.json

```json
{ "footholds": ["conn:t1", "persist:task-updatecheck", "pid:3310"],
  "config_plaintext": "C2=198.51.100.77:8443; campaign=SYNTHETIC-APT; drop=/ProgramData/cfg.bin" }
```

```powershell
python .\src\labs\compromised-host\ir.py trojan --assess answers.json
# footholds missed: none ; false accusations: none ; config decrypted: correct ; PASS
```

**Lesson:** a compromise assessment is judged on **precision** as much as recall —
every confirmed foothold needs evidence, and a false accusation is a real cost. The
decrypted C2 is the pivot that turns assessment into actionable eradication.
