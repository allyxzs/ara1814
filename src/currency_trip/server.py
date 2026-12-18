"""Local-only HTTP server (127.0.0.1:18140), standard library only."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import convert, demo_result
from .web import PAGINA

PORT = 18140

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _send(self, code, ctype, body):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/":
            self._send(200, "text/html; charset=utf-8", PAGINA)
        elif self.path == "/api/health":
            self._send(200, "application/json", json.dumps({"ok": True, "agente": "ara1814", "porta": PORT}))
        elif self.path == "/api/demo":
            self._send(200, "application/json", json.dumps(demo_result()))
        else:
            self._send(404, "application/json", json.dumps({"error": "not found"}))

    def do_POST(self):
        if self.path != "/api/convert":
            self._send(404, "application/json", json.dumps({"error": "not found"}))
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length) or b"{}")
            self._send(200, "application/json", json.dumps(convert(data)))
        except Exception as exc:
            self._send(400, "application/json", json.dumps({"error": str(exc)}))

def serve(port=PORT):
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
