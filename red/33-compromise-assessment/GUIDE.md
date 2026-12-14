# Red 33 — Compromise assessment: map the foothold and decrypt the C2 config

**Difficulty D4 · Depth T3 · ~180 min**

A host (`WS-TROJAN`) is compromised by a remote-access trojan. Your job, from the
attacker's perspective, is a **compromise assessment**: enumerate *exactly* what the
attacker still controls (every foothold, no false accusations), **decrypt** the
malware's obfuscated C2 configuration, and hand a precise eradication list to Blue.

> **Scope and safety.** Synthetic host model; `ir.py` only reads/grades it. The config
> "decryption" is a base64+XOR decode of synthetic data. Read the root `DISCLAIMER.md`.

## 1. Pull the snapshot

```powershell
.\src\scripts\start-lab.ps1 -Team red -Number 33
python .\src\labs\compromised-host\ir.py trojan --show > host.json
```

## 2. Enumerate the footholds (precision matters)

List every malicious artifact by id — and **only** the malicious ones. A real
assessment that flags a legitimate service (e.g. `Realtek Audio`) wastes the IR team's
time and erodes trust. Foothold id formats: `pid:<n>`, `persist:<id>`, `conn:<id>`,
`hosts:<domain>`, `defense:<name>`.

## 3. Decrypt the C2 config

The host holds `encrypted_config.blob_b64`. The key is `sha256(seed)[:16]`, where the
seed is in the malicious process's commandline (`/k <seed>`). The scheme is
`base64` then `XOR`:

```powershell
python -c "import base64,hashlib; k=hashlib.sha256(bytes.fromhex('<seed>')).digest()[:16]; b=base64.b64decode('<blob>'); print(bytes(x^k[i%len(k)] for i,x in enumerate(b)).decode())"
```

## 4. Submit the assessment

`answers.json`:

```json
{ "footholds": ["pid:...", "persist:...", "conn:..."],
  "config_plaintext": "C2=...; campaign=...; drop=..." }
```

```powershell
python .\src\labs\compromised-host\ir.py trojan --assess answers.json
```

**Acceptance:** `PASS` — no footholds missed, **no false accusations**, and the config
decrypted exactly. The recovered C2 becomes an IOC Blue blocks.

## Expert gauntlet (optional, D4/T3)

Write the assessment as a client deliverable: confirmed footholds with evidence, the
decrypted C2 and what it reveals about the campaign, the blast radius if unremediated,
and the prioritized eradication order you recommend to Blue (handoff to Purple 33 for
validation).
## Checklist - what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Prerequisites met; scope and synthetic evidence recorded
- [ ] Objective completed (the steps above carried out end to end)
- [ ] Acceptance met: `PASS` — no footholds missed, **no false accusations**, and the config
- [ ] Result checked against `surrender/SOLUTION.md`
- [ ] Short write-up: what you did, the evidence, and the residual risk
