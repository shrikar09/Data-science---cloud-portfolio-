"""Minimal HTTP service with separate liveness and readiness probes."""

import json
import signal
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/live":
            status, body = 200, {"alive": True}
        elif self.path == "/ready":
            ready = self.server.ready
            status, body = (200 if ready else 503), {"ready": ready}
        else:
            status, body = 404, {"error": "not found"}
        payload = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


def serve():
    with ThreadingHTTPServer(("0.0.0.0", 8080), Handler) as server:
        server.ready = True

        def stop(_signal, _frame):
            server.ready = False

        signal.signal(signal.SIGTERM, stop)
        signal.signal(signal.SIGINT, stop)
        server.timeout = 0.25
        while server.ready:
            server.handle_request()


if __name__ == "__main__":
    serve()
