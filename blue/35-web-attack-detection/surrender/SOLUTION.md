# Blue 35 — Solution (spoiler)

Only open this after attempting the lab.

## rules.json

```json
{ "patterns": ["union select", "' or '", "../", "<script"] }
```

```powershell
python .\src\labs\web-detect\web_log.py --rules rules.json
# attacks caught: 5/5 (recall 1.00) ; false positives: 0 (precision 1.00) ; PASS
```

## Why each is specific, not broad

| Attack | Specific pattern | Broad pattern that FPs |
|---|---|---|
| SQLi (UNION) | `union select` | `union` → flags "union+station" |
| SQLi (boolean) | `' or '` | — |
| Path traversal | `../` | (dots alone) → flags "release-2.0.notes" |
| Reflected XSS | `<script` | `script` → flags "script.js" |

The grader URL-decodes first, so `%2e%2e/` → `../` and `%3cscript%3e` → `<script>`; one
decoded pattern covers both the literal and encoded attack lines.

**Evasion note:** a naive substring rule is beaten by double-encoding (`%252e`), mixed
case, or inline SQL comments (`UNI/**/ON SELECT`). Production detection normalizes
(decode, lowercase, strip comments) before matching, and pairs signatures with anomaly
detection. **Lesson:** detection is precision engineering — catch the attack class
without burying the SOC in false positives.
