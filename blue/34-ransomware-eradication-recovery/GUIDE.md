# Blue 34 — Ransomware-locked host: eradicate, decrypt, and recover

**Difficulty D4 · Depth T3 · ~210 min**

A workstation (`WS-RANSOM`) is locked by ransomware. You get the full infected
snapshot and must run the complete IR loop: **eradicate** the attacker's footholds,
**restore** host integrity, **re-enable** defenses, and **recover** the data by
decrypting the locked files — all without breaking anything legitimate.

> **Scope and safety.** The host is a synthetic data model; `ir.py` only mutates it in
> memory. No real malware, no real files. Read the root `DISCLAIMER.md`.

## 1. Triage the infected host

```powershell
.\src\scripts\start-lab.ps1 -Team blue -Number 34
python .\src\labs\compromised-host\ir.py ransomware --show > host.json
```

Enumerate: which **process** is malicious, what **persistence** re-launches it, the
**C2 connection**, the **tampered hosts entry**, the **disabled defense**, and the
**encrypted files**. Keep legitimate items (e.g. `explorer.exe`) off your kill list.

## 2. Recover the key (decryption)

The ransomware left key material behind. Look at the malicious process's
`commandline` — it carries `/id <seed>`. The file key is `sha256(seed)` truncated to
16 bytes; files are XOR-encrypted with it.

```powershell
python -c "import hashlib;print(hashlib.sha256(bytes.fromhex('<seed>')).digest()[:16].hex())"
```

## 3. Build the remediation plan

`plan.json`:

```json
{ "kill_pids": [ ], "remove_persistence": [ ], "block_connections": [ ],
  "restore_hosts": true, "enable_defenses": [ "realtime_protection" ],
  "decrypt_key": "<hex>" }
```

```powershell
python .\src\labs\compromised-host\ir.py ransomware --plan plan.json
```

**Acceptance:** `PASS` — **no missed IOCs**, **no collateral damage**, and **files
recovered (decrypted): yes**. If any legitimate process/persistence is on your list,
the grader fails you for breaking the system — eradication must be precise.

## Expert gauntlet (optional, D4/T3)

Write the full IR report: detection → containment → eradication → recovery →
lessons. State the one control whose absence (disabled real-time protection) let the
encryption run, and why **offline, immutable backups** make decryption optional rather
than your only hope.
## Checklist - what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Prerequisites met; scope and synthetic evidence recorded
- [ ] Objective completed (the steps above carried out end to end)
- [ ] Acceptance met: `PASS` — **no missed IOCs**, **no collateral damage**, and **files
- [ ] Result checked against `surrender/SOLUTION.md`
- [ ] Short write-up: what you did, the evidence, and the residual risk
