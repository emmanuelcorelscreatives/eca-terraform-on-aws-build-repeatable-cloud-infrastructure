#!/usr/bin/python3
"""Small sandbox health service; no credentials, storage, or dependencies."""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

VERSION = "1.1.0"


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        healthy = self.path == "/health"
        body = json.dumps(
            {"status": "ok", "version": VERSION, "environment": os.environ.get("LAB_ENVIRONMENT", "local")}
            if healthy else {"status": "not found"}
        ).encode("utf-8")
        self.send_response(200 if healthy else 404)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def serve():
    with HTTPServer(("0.0.0.0", 3000), HealthHandler) as server:
        server.serve_forever()


if __name__ == "__main__":
    serve()
