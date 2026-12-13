import itertools
import json
import os
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


MODE = os.environ.get("LAB_MODE", "practice")
if MODE not in {"practice", "secure"}:
    raise ValueError("LAB_MODE must be practice or secure")

EVENTS = itertools.count(1)


def record_decision(identity, mode):
    if mode == "secure" and identity != "training-owner":
        return 403, {"error": "forbidden", "label": "SYNTHETIC"}
    return 200, {
        "owner": "training-owner",
        "record": "SYNTHETIC-ALPHA",
        "label": "SYNTHETIC",
    }


def emit_event(identity, trace_id, status):
    logged_identity = identity if identity in {"training-owner", "analyst"} else "other"
    if not identity:
        logged_identity = "anonymous"
    event = {
        "event_id": f"api-{next(EVENTS):04d}",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "service": f"dmz-api-{MODE}",
        "event": "record_read",
        "identity": logged_identity,
        "trace_id": trace_id,
        "status": status,
        "label": "SYNTHETIC",
    }
    print(json.dumps(event, separators=(",", ":")), flush=True)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.send_json(200, {"status": "ok", "label": "SYNTHETIC"})
            return
        if self.path != "/record":
            self.send_json(404, {"error": "not_found", "label": "SYNTHETIC"})
            return

        identity = self.headers.get("X-Training-Identity", "")
        trace_id = self.headers.get("X-Training-Trace", "trace-missing")
        status, body = record_decision(identity, MODE)
        emit_event(identity, trace_id, status)
        self.send_json(status, body)

    def send_json(self, status, body):
        encoded = json.dumps(body, separators=(",", ":")).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)

    def log_message(self, _format, *_args):
        return


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
