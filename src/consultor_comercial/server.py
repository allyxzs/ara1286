"""Local HTTP server, 127.0.0.1 only, standard library only."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import analyze, demo_analysis
from .web import PAGE

PORT = 12860


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, content_type):
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _json(self, code, obj):
        self._send(code, json.dumps(obj), "application/json; charset=utf-8")

    def do_GET(self):
        if self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara1286", "porta": PORT})
        elif self.path == "/api/demo":
            self._json(200, demo_analysis())
        elif self.path in ("/", "/index.html"):
            self._send(200, PAGE, "text/html; charset=utf-8")
        else:
            self._json(404, {"ok": False, "error": "not found"})

    def do_POST(self):
        if self.path not in ("/api/diagnose", "/api/diagnosticar"):
            self._json(404, {"ok": False, "error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            if length > 1_000_000:
                raise ValueError("request body too large (max 1 MB)")
            data = json.loads(self.rfile.read(length) or b"{}")
            self._json(200, analyze(data))
        except Exception as e:  # validation / JSON errors -> 400
            self._json(400, {"ok": False, "error": str(e)})

    def log_message(self, *args):
        pass


def serve(port=PORT):
    print(f"ARA 1286 Commercial Project Consultant 1.0.0 at http://127.0.0.1:{port}/ (local only)")
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()
