# Purple 32 — Web remediation: patch every finding and prove no regression

**Difficulty D4 · Depth T3 · ~180 min**

Red 32 breached the target. Now you fix it — correctly. A patch that breaks normal
features is not a fix. You will patch each class and prove, with evidence, that every
exploit fails **and** every legitimate request still works, using the hardened
reference as your acceptance target.

> **Scope and safety.** Local synthetic target only (`:8086` practice, `:8087`
> reference). Read the root `DISCLAIMER.md`.

## 1. Start both targets

```powershell
.\src\scripts\start-lab.ps1 -Team purple -Number 32   # practice :8086 and reference :8087
```

The reference (`:8087`, `LAB_MODE=secure`) is already patched — it defines the target
behavior. Your job is to make the practice app match it.

## 2. Patch each class (edit `src/labs/vuln-web/app.py`)

Each fix is the professional, minimal one — not input blocklisting:

1. **SQL injection** → **parameterized query**. Replace the concatenated `LIKE` string
   with a bound parameter (`... LIKE '%'||?||'%'`, `(q,)`). Never build SQL from input.
2. **IDOR** → **object-level authorization**. Return `403` when the invoice owner is not
   the session user.
3. **Path traversal** → **normalize then allowlist**. After `normpath`, require the path
   stays under `public/`; reject `..` and absolute paths.
4. **Reflected input** → **output encoding**. `html.escape` the value before placing it
   in the response (and send `Content-Type-Options`/`CSP`).

(Study the `secure` branch in `app.py` for the reference implementation.)

## 3. Validate — exploits fail, features still work

```powershell
python .\src\labs\vuln-web\verify_vuln.py --mode full
```

**Acceptance:** `PASS` — practice shows all four `VULN` *before* your patch, and after
patching, the reference shows all four `patched`. Then confirm **no regression**:

- `/api/invoice?id=1` (alice's own) still returns `200`.
- `/search?q=Widget` still returns the legitimate item.
- `/files?name=readme.txt` still serves the public file.

## 4. Document the closure

Write the remediation report: per finding, the root cause, the exact fix, the retest
evidence (exploit now blocked), and the regression check (feature still works). State
residual risk and the secure-coding standard that prevents the whole class in future.

## Expert gauntlet (optional, D4/T3)

Add a regression test to `src/labs/vuln-web/tests/` for one finding (exploit blocked +
feature preserved), so the fix is protected against future changes — this is how real
teams keep a patched bug from silently returning.
## Checklist - what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Prerequisites met; scope and synthetic evidence recorded
- [ ] Objective completed (the steps above carried out end to end)
- [ ] Acceptance met: `PASS` — practice shows all four `VULN` *before* your patch, and after
- [ ] Result checked against `surrender/SOLUTION.md`
- [ ] Short write-up: what you did, the evidence, and the residual risk
