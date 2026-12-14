# Blue 35 — Detect the web attacks in the access log

**Difficulty D3 · Depth T2 · ~90 min · offline (no container)**

This closes the triangle: Red 32 **attacked** the web app, Purple 32 **patched** it —
now you **detect** the attacks in the logs. You write SIEM-style detection rules that
catch every attack and raise **zero** false positives on benign look-alikes.

> **Scope and safety.** A synthetic, labeled access log. Offline — no container. Read
> the root `DISCLAIMER.md`.

## 1. Read the log

```powershell
python .\src\labs\web-detect\web_log.py --show
```

Spot the attacks (SQLi, path traversal, reflected XSS) and the **traps**: a search for
`union+station`, a request for `script.js`, and a filename with dots. A lazy rule flags
those too — and a SOC drowning in false positives misses the real thing.

## 2. Write and tune your rules

The grader **URL-decodes** each request first (as a real SIEM normalizes), then checks
your substring patterns. Write `rules.json`:

```json
{ "patterns": ["union select", "' or '", "../", "<script"] }
```

```powershell
python .\src\labs\web-detect\web_log.py --rules rules.json
```

**Acceptance:** `PASS` — recall `1.00` (every attack caught) and precision `1.00` (no
benign line flagged). If `union station` or `script.js` show up as false positives,
make the pattern specific (`union select`, `<script`), not broad (`union`, `script`).

## Expert gauntlet (optional, D4/T3)

Explain why normalization matters: give one encoding (double URL-encoding, mixed case,
inline comments like `UNI/**/ON`) that would evade a naive substring rule, and the
preprocessing a production detection needs to stay robust. Map each rule to the Red 32
finding it detects.
## Checklist - what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Prerequisites met; scope and synthetic evidence recorded
- [ ] Objective completed (the steps above carried out end to end)
- [ ] Acceptance met: `PASS` — recall `1.00` (every attack caught) and precision `1.00` (no
- [ ] Result checked against `surrender/SOLUTION.md`
- [ ] Short write-up: what you did, the evidence, and the residual risk
