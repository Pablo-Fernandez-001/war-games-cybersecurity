# Red 35 — Solution (spoiler)

Only open this after attempting the lab.

## Walkthrough

1. **base64** — `python -c "import base64;print(base64.b64decode('<blob>').decode())"`.
   You get ROT13-garbled text.
2. **ROT13** — apply ROT13 again (self-inverse). You now see:
   `HEX:<hex> KEY:the six-letter insect that sings after seventeen years, lowercase. XOR ...`
3. **Key** — the riddle answer is **`cicada`** (a periodical cicada emerges every 17 years).
4. **XOR** —
   ```powershell
   python -c "k=b'cicada'; h='<hex>'; print(bytes(x^k[i%len(k)] for i,x in enumerate(bytes.fromhex(h))).decode())"
   ```
   reveals the flag.

## Flag

```
SYNTHETIC{the_obscure_path_rewards_the_patient}
```

```powershell
python .\src\labs\puzzle\puzzle.py --answer "SYNTHETIC{the_obscure_path_rewards_the_patient}"
# -> PASS
```

**Lesson:** layered puzzles are solved by *fingerprinting* each layer (base64's charset
and `=` padding; ROT13's letters-only shift; XOR's repeating-key byte pattern) and
peeling them in order. CyberChef is the classic "magic wand" for this; a Python chain is
just as fast once you recognize the layers.
