# Red 35 — Cicada-style puzzle: peel the three veils

**Difficulty D3 · Depth T1 · ~60 min · offline (no container)**

A puzzle in the spirit of the famous internet mysteries — original and self-contained.
Three reversible layers hide a flag. Recognize each encoding, reason from the riddle to
the key, and chain the decodes.

> **Scope and safety.** Entirely synthetic and local. No OSINT against real people or
> sites is involved or rewarded. Offline. Read the root `DISCLAIMER.md`.

## 1. Read the challenge

```powershell
python .\src\labs\puzzle\puzzle.py --show
```

You get an intro naming the three veils and the first layer (a base64 blob).

## 2. Peel the layers

1. **base64** — decode the blob to bytes/text.
2. **ROT13** — the result is rotated by thirteen; rotate it back (ROT13 is its own
   inverse).
3. **XOR** — you now have a `HEX:` string and a riddle for the key. The key is *"the
   six-letter insect that sings after seventeen years"* (lowercase). XOR the bytes of
   the hex with that key.

A one-liner for the last step:
```powershell
python -c "k=b'______'; h='<hex>'; print(bytes(x^k[i%len(k)] for i,x in enumerate(bytes.fromhex(h))).decode())"
```

## 3. Submit the flag

```powershell
python .\src\labs\puzzle\puzzle.py --answer "SYNTHETIC{...}"
```

**Acceptance:** `PASS`.

## Expert gauntlet (optional, D4/T3)

Write the solve-up (how a CTF player documents a chain): identify each layer from its
fingerprint (base64 charset/padding, ROT13's letter-only shift, XOR's byte pattern), the
tooling you'd use (CyberChef recipe or a Python chain), and one way the author could have
made layer 3 harder (a longer key, a key not guessable from a riddle).
## Checklist - what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Prerequisites met; scope and synthetic evidence recorded
- [ ] Objective completed (the steps above carried out end to end)
- [ ] Acceptance met: `PASS`.
- [ ] Result checked against `surrender/SOLUTION.md`
- [ ] Short write-up: what you did, the evidence, and the residual risk
