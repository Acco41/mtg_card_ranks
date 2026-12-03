"""Serves index.html and saves everything to data.json next to this file.

Run: python server.py   then open http://localhost:8017
"""
import http.server
import json
import os
import shutil
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data.json"
PORT = 8017
lock = threading.Lock()


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def send_json(self, body):
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path != "/data":
            return super().do_GET()
        with lock:
            self.send_json(DATA.read_bytes() if DATA.exists() else b"null")

    def do_POST(self):
        if self.path != "/data":
            return self.send_error(404)
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        try:
            if not isinstance(json.loads(body), dict):
                raise ValueError
        except ValueError:
            return self.send_error(400, "Expected a JSON object")
        with lock:
            # Keep the previous version as data.json.bak, then swap the new file in atomically.
            if DATA.exists():
                shutil.copyfile(DATA, DATA.with_suffix(".json.bak"))
            tmp = DATA.with_suffix(".tmp")
            tmp.write_bytes(body)
            os.replace(tmp, DATA)
        self.send_response(204)
        self.end_headers()

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    # ponytail: localhost only. Use "0.0.0.0" to let a friend on your network connect (last save wins).
    server = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Set Review Desk on http://localhost:{PORT}  (saving to {DATA})")
    server.serve_forever()
