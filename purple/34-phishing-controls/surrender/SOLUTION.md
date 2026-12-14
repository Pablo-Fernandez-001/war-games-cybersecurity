# Purple 34 — Solution (spoiler)

Only open this after attempting the lab.

## answers.json

```json
{ "controls": ["dmarc_spf_dkim", "link_rewriting_or_url_sandboxing",
               "attachment_sandboxing", "mfa_phishing_resistant",
               "user_reporting_button", "awareness_training"] }
```

```powershell
python .\src\labs\phishing\phishing.py --controls answers.json   # -> PASS
```

## Why layered

| Control | Stops |
|---|---|
| DMARC/SPF/DKIM (enforced) | sender spoofing of your own domain |
| Link rewriting / URL sandboxing | the credential-harvest link in e1 |
| Attachment sandboxing | the `.html` attachment in e2 |
| Phishing-resistant MFA | a stolen password from e1 being usable |
| Report-phishing button | fast human escalation + takedown |
| Awareness training + simulations | the human factor these all exploit |

## BEC gap (e2)

Lookalike/Reply-To controls help, but a determined BEC uses a *different* domain, not a
spoof of yours — so DMARC won't catch it. The control that closes it is **process**:
mandatory out-of-band verification (call a known number) for any wire transfer or
gift-card request, regardless of who it appears to be from.

**Metrics:** phishing-report rate up, simulation click rate down, time-to-takedown down.

**Lesson:** anti-phishing is layered technical + human + process controls; no single
box stops social engineering.
