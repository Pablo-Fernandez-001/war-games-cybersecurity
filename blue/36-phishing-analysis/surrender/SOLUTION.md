# Blue 36 — Solution (spoiler)

Only open this after attempting the lab.

## Verdict

- **e1 — phishing.** `secure-micr0soft.example` (zero for "o") lookalike domain; "verify
  within 24 hours" urgency; asks for your password (credential request); link points to
  `micr0soft-login.example` (link mismatch).
- **e2 — phishing (BEC).** From `ceo@example.com` but **Reply-To** goes to a
  `gmail-example.example` address (mismatch); urgent wire + gift cards (financial
  pretext); unexpected `invoice_87213.html` attachment.
- **e3 — legitimate.** Internal calendar invite, no links, no asks, matching domain.

## answers.json

```json
{ "phishing": ["e1", "e2"],
  "indicators": ["e1:lookalike_domain", "e1:urgency", "e1:credential_request",
                 "e1:link_mismatch", "e2:reply_to_mismatch", "e2:urgency",
                 "e2:unexpected_attachment", "e2:financial_pretext"] }
```

```powershell
python .\src\labs\phishing\phishing.py --verdict answers.json   # -> PASS
```

**Lesson:** the strongest signals are structural (domain, Reply-To, link target), not
tone. And classifying the legitimate invite as phishing is a real cost — precision
matters as much as catching the lures. Controls that stop these are in Purple 34.
