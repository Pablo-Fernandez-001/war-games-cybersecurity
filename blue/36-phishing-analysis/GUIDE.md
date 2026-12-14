# Blue 36 — Phishing triage: spot the lures and the one legitimate email

**Difficulty D3 · Depth T2 · ~75 min · offline (no container)**

Three emails land in the queue: two are phishing, one is legitimate. Classify them and
extract **exactly** the social-engineering indicators — flagging the legitimate meeting
invite as phishing is its own failure (alert fatigue, lost trust).

> **Scope and safety.** Synthetic emails for analysis only. Nothing sends mail or
> harvests anything. Offline. Read the root `DISCLAIMER.md`.

## 1. Read the emails

```powershell
python .\src\labs\phishing\phishing.py --show
```

For each, check: **From** display name vs the real domain (look-alikes like a zero for
an "o"), **Reply-To** mismatch, **urgency/pressure**, **credential requests**,
**financial pretext** (BEC — gift cards, urgent wires), and **unexpected attachments**
(especially `.html`).

## 2. Submit your verdict

Indicator ids use `email:indicator` (e.g. `e1:lookalike_domain`, `e2:reply_to_mismatch`,
`e2:financial_pretext`, `e2:unexpected_attachment`, `e1:urgency`, `e1:credential_request`,
`e1:link_mismatch`). `answers.json`:

```json
{ "phishing": ["e1", "e2"],
  "indicators": ["e1:lookalike_domain", "e1:urgency", "e1:credential_request",
                 "e1:link_mismatch", "e2:reply_to_mismatch", "e2:urgency",
                 "e2:unexpected_attachment", "e2:financial_pretext"] }
```

```powershell
python .\src\labs\phishing\phishing.py --verdict answers.json
```

**Acceptance:** `PASS` — correct phishing set, no missed indicators, none over-claimed.

## Expert gauntlet (optional, D4/T3)

Write the triage note you would send the user and the SOC: why each email is or is not
phishing, the single most convincing indicator in each, and what to do next (report,
don't click, don't reply). Hand the control requirements to Purple 34.
## Checklist - what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Prerequisites met; scope and synthetic evidence recorded
- [ ] Objective completed (the steps above carried out end to end)
- [ ] Acceptance met: `PASS` — correct phishing set, no missed indicators, none over-claimed.
- [ ] Result checked against `surrender/SOLUTION.md`
- [ ] Short write-up: what you did, the evidence, and the residual risk
