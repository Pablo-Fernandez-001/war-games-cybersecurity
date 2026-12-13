import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer


def make_handler(secure=False):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path == "/":
                body = (
                    b"<!doctype html><html lang=\"es\"><head><meta charset=\"utf-8\">"
                    b"<title>Objetivo de entrenamiento</title></head>"
                    b"<body><main><h1>Objetivo de entrenamiento</h1>"
                    b"<p>Datos sint\xc3\xa9ticos solamente.</p></main></body></html>"
                )
                content_type = "text/html; charset=utf-8"
                status = 200
            elif self.path == "/public-config" and not secure:
                body = json.dumps(
                    {
                        "environment": "training",
                        "debug": True,
                        "example_value": "DEMO-NOT-A-SECRET",
                    }
                ).encode("utf-8")
                content_type = "application/json"
                status = 200
            elif self.path == "/health":
                body = b"ok\n"
                content_type = "text/plain; charset=utf-8"
                status = 200
            else:
                body = b"not found\n"
                content_type = "text/plain; charset=utf-8"
                status = 404

            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            if secure:
                self.send_header(
                    "Content-Security-Policy",
                    "default-src 'none'; frame-ancestors 'none'; base-uri 'none'",
                )
                self.send_header("X-Content-Type-Options", "nosniff")
                self.send_header("X-Frame-Options", "DENY")
                self.send_header("Referrer-Policy", "strict-origin-when-cross-origin")
                self.send_header("Cross-Origin-Resource-Policy", "same-origin")
                self.send_header("Permissions-Policy", "camera=(), geolocation=(), microphone=()")
            self.end_headers()
            self.wfile.write(body)
            print(
                json.dumps(
                    {
                        "event": "http_request",
                        "method": "GET",
                        "path": self.path,
                        "status": status,
                        "source": "local-training-client",
                    }
                ),
                flush=True,
            )

        def log_message(self, _format, *_args):
            return

    return Handler


def make_server(host="0.0.0.0", port=8000, secure=False):
    return HTTPServer((host, port), make_handler(secure))


if __name__ == "__main__":
    make_server(secure=os.environ.get("LAB_MODE") == "secure").serve_forever()
