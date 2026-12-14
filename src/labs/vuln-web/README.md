# vuln-web — intentionally vulnerable (and hardened) web target

A local, loopback-only web app with four **real** vulnerability classes you exploit
by hand and then patch. It is the offensive/remediation core of the range (OSCP/OSWE
style), used by `red/32` (exploit) and `purple/32` (patch + validate).

| Class | Vulnerable endpoint | Fix in `secure` mode |
|---|---|---|
| SQL injection (UNION) | `/search?q=` (string-built query) | parameterized query |
| IDOR / broken object authz | `/api/invoice?id=` | ownership check → 403 |
| Path traversal | `/files?name=` (synthetic file map) | normalize + allowlist |
| Reflected input (XSS) | `/greet?name=` | `html.escape` + CSP |

**Safety.** Data is synthetic and in-memory (SQLite `:memory:`). The path-traversal
"filesystem" is a Python dict — it never reads a host file. Services bind to
`127.0.0.1` only. There is no payload, shell, or off-host capability here.

```powershell
# Launch the target(s):
.\src\scripts\start-lab.ps1 -Team red -Number 32        # practice on :8086
.\src\scripts\start-lab.ps1 -Team purple -Number 32     # practice :8086 + reference :8087

# Or run locally without Docker:
python src\labs\vuln-web\app.py --port 8086 --mode practice
python src\labs\vuln-web\app.py --port 8087 --mode secure

# Confirm the exploits (fixed loopback ports, no host/port args):
python src\labs\vuln-web\verify_vuln.py --mode practice   # all four VULN
python src\labs\vuln-web\verify_vuln.py --mode full       # + reference all patched
```

Self-check: `python -m unittest discover -s src\labs\vuln-web\tests`.
