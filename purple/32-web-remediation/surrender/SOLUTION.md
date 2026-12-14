# Purple 32 — Solution (spoiler)

Only open this after attempting the lab. The `secure` branch in
`src/labs/vuln-web/app.py` is the reference implementation; the fixes below mirror it.

## Fixes

1. **SQL injection → parameterized query**
   ```python
   rows = db.execute(
       "SELECT name, kind FROM items WHERE name LIKE '%'||?||'%'", (q,)
   ).fetchall()
   ```
   The input can no longer alter the query structure, so `UNION SELECT ... FROM users`
   is treated as a literal search term.

2. **IDOR → object-level authorization**
   ```python
   if owner != SESSION_USER:
       return self._json(403, {"error": "forbidden: not your invoice"})
   ```

3. **Path traversal → normalize then allowlist**
   ```python
   if ".." in name or name.startswith("/"):
       return self._json(403, {"error": "forbidden path"})
   resolved = posixpath.normpath("public/" + name)
   if not resolved.startswith("public/"):
       return self._json(403, {"error": "forbidden path"})
   ```

4. **Reflected input → output encoding**
   ```python
   value = html.escape(name)
   ```
   plus `X-Content-Type-Options: nosniff` and a restrictive `Content-Security-Policy`.

## Validate

```powershell
python .\src\labs\vuln-web\verify_vuln.py --mode full   # reference: all patched -> PASS
```

No regression (all still `200` / correct):
`/api/invoice?id=1` (alice's own), `/search?q=Widget`, `/files?name=readme.txt`.

## Closure

| Finding | Root cause | Fix | Retest | Class-level prevention |
|---|---|---|---|---|
| SQLi | string-built query | parameterized query | UNION blocked | ORM/prepared statements everywhere |
| IDOR | no ownership check | authorize object by owner | cross-user 403 | central authz on every object fetch |
| Traversal | unchecked normpath | normalize + allowlist | escape blocked | canonicalize + allowlist roots |
| Reflected XSS | unescaped output | `html.escape` + CSP | tag escaped | context-aware output encoding by default |

**Lesson:** fix the *class* (parameterize, authorize, canonicalize, encode), not the
specific payload — blocklists are bypassed; correct constructions are not.
