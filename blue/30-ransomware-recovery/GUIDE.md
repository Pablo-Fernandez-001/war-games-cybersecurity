# Blue 30 — Ransomware incident: detect, scope, and recover

**Difficulty D4 · Depth T3 · ~180 min**

A synthetic ransomware campaign has run in an isolated range. No real malware ran
and no real file was touched — the simulator only prints telemetry and a set of
synthetic "encrypted" files. Your job is the full Blue cycle: **detect, scope,
contain, and recover**, with evidence for every claim.

> **Scope and safety.** Everything is synthetic and in-memory. The container runs
> networkless, non-root, read-only. Do not point any technique at a real host.
> Defender may flag ransomware-themed *text*; do not add exclusions or disable
> protection — review and dismiss per `src/SAFETY.md`.

## 1. Detonate and capture

```powershell
# Watch it unfold in the isolated container:
.\src\scripts\start-lab.ps1 -Team blue -Number 30

# Capture the telemetry + encrypted manifest for analysis:
python .\src\labs\malware-range\simulator.py --scenario ransomware > incident.json
```

## 2. Reconstruct the kill chain

From `incident.json` telemetry, answer with evidence (event timestamps):

- **Patient zero** — which host shows the initial execution chain? Follow the
  `process`/`parent` fields to the first host that spawns a scripting host.
- **Encryption start** — the timestamp of the first `virtual_file_impact` burst.
- **Affected hosts** — every host with impact or an inbound attack `virtual_contact`.
- **One decoy and one pitfall** — identify the benign event that looks suspicious
  but is not, and the event whose `timestamp` is earlier than its position in the
  stream (out-of-order telemetry). Do not let either skew your timeline.

## 3. Recover the files (the hard part)

The attacker's payload process left **key material in its command line**. Find it,
derive the key the way the malware did, and restore the synthetic files:

- The key is `sha256(seed)` truncated to 16 bytes; the files are XOR'd with it.
- Decrypt the `encrypted_manifest` entries and confirm the plaintext is readable.

## 4. Verify

Write `answers.json`:

```json
{ "patient_zero": "...", "encryption_start": "...",
  "affected_hosts": ["...","..."], "containment": "..." }
```

`containment` is the single host whose early isolation would have stopped the
reach toward the recovery zone. Then:

```powershell
python .\src\labs\malware-range\verify.py ransomware --answers answers.json --key <your-key-hex>
```

**Acceptance:** the verifier prints `PASS` — every answer correct *and* your key
restores all four synthetic files.

## Expert gauntlet (optional, D4/T3)

Write a one-page incident report: timeline, scope, the containment decision and
why it protects `BACKUP-01`, a detection rule that would have fired at step 2,
and the residual-risk statement. Hand the detection to Purple 30 for validation.
## Checklist - what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Prerequisites met; scope and synthetic evidence recorded
- [ ] Objective completed (the steps above carried out end to end)
- [ ] Acceptance met: the verifier prints `PASS` — every answer correct *and* your key
- [ ] Result checked against `surrender/SOLUTION.md`
- [ ] Short write-up: what you did, the evidence, and the residual risk
