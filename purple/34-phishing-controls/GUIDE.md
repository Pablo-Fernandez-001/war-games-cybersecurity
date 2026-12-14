# Purple 34 — Phishing controls: design the program that stops the lures

**Difficulty D3 · Depth T2 · ~90 min · offline (no container)**

Blue 36 found the indicators; now design the **control program** that would have stopped
those emails or blunted their impact. A good anti-phishing posture is layered — no single
control catches everything.

> **Scope and safety.** Analysis/design only. Offline. Read the root `DISCLAIMER.md`.

## 1. Map indicator → control

For each indicator class from Blue 36, name the control that addresses it:

| Indicator | Control |
|---|---|
| Lookalike / spoofed sender | email authentication (DMARC enforce + SPF + DKIM) |
| Malicious link | link rewriting / URL sandboxing (detonate on click) |
| Malicious attachment (`.html`) | attachment sandboxing / detonation |
| Credential request | phishing-resistant MFA (so a stolen password is not enough) |
| User needs a safe action | one-click report-phishing button |
| Human factor | recurring awareness training with simulations |

## 2. Submit the control set

`answers.json` must cover all required control ids:

```json
{ "controls": ["dmarc_spf_dkim", "link_rewriting_or_url_sandboxing",
               "attachment_sandboxing", "mfa_phishing_resistant",
               "user_reporting_button", "awareness_training"] }
```

```powershell
python .\src\labs\phishing\phishing.py --controls answers.json
```

**Acceptance:** `PASS` — no required control missing.

## Expert gauntlet (optional, D4/T3)

For the BEC email (e2), explain why technical controls alone are insufficient and what
**process** control (out-of-band verification for any wire/gift-card request) closes the
gap. Define a metric that proves the program works over time (report rate, click rate on
simulations, time-to-takedown).
## Checklist - what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Prerequisites met; scope and synthetic evidence recorded
- [ ] Objective completed (the steps above carried out end to end)
- [ ] Acceptance met: `PASS` — no required control missing.
- [ ] Result checked against `surrender/SOLUTION.md`
- [ ] Short write-up: what you did, the evidence, and the residual risk
