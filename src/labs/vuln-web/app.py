"""Intentionally vulnerable (and hardened) synthetic web target.

A local, loopback-only training target with four *real* vulnerability classes you
actually exploit and then patch. All data is synthetic and in-memory; the path
traversal reads a synthetic dictionary, never a host file. Nothing here reaches
off the machine.

  LAB_MODE=practice  -> vulnerable  (default, served on :8086 in Compose)
  LAB_MODE=secure    -> hardened reference (served on :8087 in Compose)

Run directly:  python app.py --port 8086 --mode practice
"""

import argparse
import html
import json
import os
import posixpath
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

# Synthetic data. "passwords" are obvious fakes; no real credential exists here.
USERS = [
    ("alice", "SYNTHETIC-alice-pw", "alice@example.com"),
    ("bob", "SYNTHETIC-bob-pw", "bob@example.com"),
    ("admin", "SYNTHETIC-admin-token-7F3A", "admin@example.com"),
]
ITEMS = [("Widget", "hardware"), ("Gadget", "hardware"), ("Report", "document")]
INVOICES = {1: ("alice", "Invoice 1 — 100 units (synthetic)"),
            2: ("bob", "Invoice 2 — 250 units (synthetic)")}
FILES = {
    "public/readme.txt": "Public readme (synthetic).",
    "public/notes.txt": "Public notes (synthetic).",
    "secret/flag.txt": "SYNTHETIC-FLAG-7a1c9e2b — you reached a file outside public/.",
}
# The session is fixed to 'alice' for the lab; a real app would authenticate.
SESSION_USER = "alice"


def fresh_db():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE users(name TEXT, password TEXT, email TEXT)")
    db.executemany("INSERT INTO users VALUES (?,?,?)", USERS)
    db.execute("CREATE TABLE items(name TEXT, kind TEXT)")
    db.executemany("INSERT INTO items VALUES (?,?)", ITEMS)
    return db


class Handler(BaseHTTPRequestHandler):
    mode = "practice"

    def log_message(self, *args):  # keep test output quiet
        pass

    def _send(self, code, body, ctype="text/html; charset=utf-8"):
        payload = body.encode() if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(payload)))
        if self.mode == "secure":
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Security-Policy", "default-src 'none'")
        self.end_headers()
        self.wfile.write(payload)

    def _json(self, code, obj):
        self._send(code, json.dumps(obj), "application/json")

    def do_GET(self):
        url = urlparse(self.path)
        query = parse_qs(url.query)
        route = url.path
        if route == "/" or route == "/health":
            return self._json(200, {"service": "vuln-web", "mode": self.mode, "label": "SYNTHETIC"})
        if route == "/search":
            return self.search(query.get("q", [""])[0])
        if route == "/api/invoice":
            return self.invoice(query.get("id", [""])[0])
        if route == "/files":
            return self.files(query.get("name", [""])[0])
        if route == "/greet":
            return self.greet(query.get("name", [""])[0])
        return self._json(404, {"error": "not found"})

    # 1) SQL injection (UNION) — leak credentials from another table.
    def search(self, q):
        db = fresh_db()
        try:
            if self.mode == "secure":
                rows = db.execute(
                    "SELECT name, kind FROM items WHERE name LIKE '%'||?||'%'", (q,)
                ).fetchall()
            else:
                sql = "SELECT name, kind FROM items WHERE name LIKE '%" + q + "%'"
                rows = db.execute(sql).fetchall()
        except sqlite3.Error as exc:
            return self._json(400, {"error": str(exc)})
        finally:
            db.close()
        return self._json(200, {"results": rows})

    # 2) IDOR / broken object-level authorization.
    def invoice(self, raw_id):
        try:
            invoice_id = int(raw_id)
        except ValueError:
            return self._json(400, {"error": "id must be an integer"})
        record = INVOICES.get(invoice_id)
        if not record:
            return self._json(404, {"error": "no such invoice"})
        owner, text = record
        if self.mode == "secure" and owner != SESSION_USER:
            return self._json(403, {"error": "forbidden: not your invoice"})
        return self._json(200, {"owner": owner, "invoice": text})

    # 3) Path traversal over a synthetic file map (never the host disk).
    def files(self, name):
        if self.mode == "secure" and (".." in name or name.startswith("/")):
            return self._json(403, {"error": "forbidden path"})
        resolved = posixpath.normpath("public/" + name)
        if self.mode == "secure" and not resolved.startswith("public/"):
            return self._json(403, {"error": "forbidden path"})
        content = FILES.get(resolved)
        if content is None:
            return self._json(404, {"error": "no such file", "resolved": resolved})
        return self._send(200, content, "text/plain; charset=utf-8")

    # 4) Reflected input (XSS class).
    def greet(self, name):
        value = html.escape(name) if self.mode == "secure" else name
        return self._send(200, f"<html><body>Hello, {value}!</body></html>")


def serve(port, mode, host="127.0.0.1"):
    Handler.mode = mode
    server = ThreadingHTTPServer((host, port), Handler)
    return server


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--port", type=int, default=int(os.environ.get("PORT", "8000")))
    parser.add_argument("--host", default=os.environ.get("HOST", "127.0.0.1"))
    parser.add_argument("--mode", choices=("practice", "secure"),
                        default=os.environ.get("LAB_MODE", "practice"))
    args = parser.parse_args()
    server = serve(args.port, args.mode, args.host)
    print(f"vuln-web {args.mode} on {args.host}:{args.port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
