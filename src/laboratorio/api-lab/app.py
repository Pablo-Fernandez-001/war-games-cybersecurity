import json
import os
import re
from http.server import BaseHTTPRequestHandler, HTTPServer


RECORDS = {
    "alice": {"owner": "alice", "note": "Registro sintético A"},
    "bob": {"owner": "bob", "note": "Registro sintético B"},
}
TOKENS = {"LAB-TOKEN-ALICE": "alice", "LAB-TOKEN-BOB": "bob"}


def make_handler(secure=False):
    class Handler(BaseHTTPRequestHandler):
        def respond(self, status, payload):
            body = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def emit_event(self, event, subject, record, status):
            print(
                json.dumps(
                    {
                        "event_id": f"API-{subject}-{record}-{status}",
                        "event": event,
                        "subject": subject,
                        "record": record,
                        "status": status,
                        "label": "SYNTHETIC",
                    }
                ),
                flush=True,
            )

        def do_GET(self):
            match = re.fullmatch(r"/api/records/(alice|bob)", self.path)
            if not match:
                self.respond(404, {"error": "not found"})
                return

            record_id = match.group(1)
            token = self.headers.get("Authorization", "")
            subject = TOKENS.get(token.removeprefix("Bearer "))
            if subject is None:
                self.emit_event("authentication_denied", "anonymous", record_id, 401)
                self.respond(401, {"error": "unauthorized"})
                return

            if secure and subject != record_id:
                self.emit_event("authorization_denied", subject, record_id, 403)
                self.respond(403, {"error": "forbidden"})
                return

            self.emit_event("record_read", subject, record_id, 200)
            self.respond(200, RECORDS[record_id])

        def log_message(self, _format, *_args):
            return

    return Handler


def make_server(host="127.0.0.1", port=0, secure=False):
    return HTTPServer((host, port), make_handler(secure))


if __name__ == "__main__":
    secure = os.environ.get("LAB_MODE") == "secure"
    make_server("0.0.0.0", 8000, secure).serve_forever()
