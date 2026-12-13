import itertools
import json
import os
import re
import urllib.error
import urllib.request
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


UPSTREAM = os.environ.get("UPSTREAM_URL", "")
ALLOWED_UPSTREAMS = {
    "http://dmz-api-practice:8000",
    "http://dmz-api-reference:8000",
}

EVENTS = itertools.count(1)
TRACE_PATTERN = re.compile(r"[A-Za-z0-9._-]{1,48}")


def emit_event(event_name, trace_id, status):
    event = {
        "event_id": f"gateway-{next(EVENTS):04d}",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "service": "dmz-gateway",
        "event": event_name,
        "trace_id": trace_id,
        "status": status,
        "label": "SYNTHETIC",
    }
    print(json.dumps(event, separators=(",", ":")), flush=True)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            emit_event("health_check", "health-check", 200)
            self.send_json(200, {"status": "ok", "zone": "dmz", "label": "SYNTHETIC"})
            return
        if self.path != "/record":
            self.send_json(404, {"error": "not_found", "label": "SYNTHETIC"})
            return

        trace_id = self.headers.get("X-Training-Trace", "trace-missing")
        if not TRACE_PATTERN.fullmatch(trace_id):
            trace_id = "trace-invalid"
        request = urllib.request.Request(
            f"{UPSTREAM}/record",
            headers={
                "X-Training-Identity": (
                    self.headers.get("X-Training-Identity", "")
                    if self.headers.get("X-Training-Identity", "")
                    in {"training-owner", "analyst"}
                    else ""
                ),
                "X-Training-Trace": trace_id,
            },
            method="GET",
        )
        try:
            with urllib.request.urlopen(request, timeout=2) as response:
                status = response.status
                body = response.read(2048)
        except urllib.error.HTTPError as error:
            status = error.code
            body = error.read(2048)
            error.close()
        except urllib.error.URLError:
            emit_event("upstream_unavailable", trace_id, 502)
            self.send_json(502, {"error": "upstream_unavailable", "label": "SYNTHETIC"})
            return

        emit_event("record_proxy", trace_id, status)
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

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
    if UPSTREAM not in ALLOWED_UPSTREAMS:
        raise ValueError("UPSTREAM_URL is not an approved in-lab service")
    ThreadingHTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
