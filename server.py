"""Minimal JSON API for the fresher job feed.

    python3 server.py            # http://localhost:8000
    curl 'http://localhost:8000/jobs?city=Pune&q=analyst'

No third-party dependencies: the standard library is enough, so the same file
runs anywhere Python 3 does (VPS, Render, Railway, a container).
"""
import json
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from jobfeed.feed import load, search

ROOT = Path(__file__).resolve().parent
JOBS_PATH = ROOT / "data" / "jobs.json"


class Handler(BaseHTTPRequestHandler):
    server_version = "jobfeed/1.0"

    def _send(self, code, body, ctype="application/json"):
        payload = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", f"{ctype}; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def do_GET(self):
        url = urlparse(self.path)
        query = parse_qs(url.query)

        if url.path == "/jobs":
            city = (query.get("city") or [None])[0]
            role = (query.get("q") or [None])[0]
            fresher = (query.get("fresher_only") or ["true"])[0].lower() not in ("0", "false", "no")
            try:
                jobs = search(load(str(JOBS_PATH)), city=city, role_contains=role, fresher_only=fresher)
            except FileNotFoundError:
                return self._send(500, json.dumps({"error": "data/jobs.json is missing"}))
            return self._send(200, json.dumps({"count": len(jobs), "jobs": jobs}, ensure_ascii=False))

        if url.path in ("/", "/index.html"):
            return self._send(200, (ROOT / "index.html").read_text(encoding="utf-8"), "text/html")

        if url.path == "/data/jobs.json":
            return self._send(200, JOBS_PATH.read_text(encoding="utf-8"))

        return self._send(404, json.dumps({"error": "not found"}))

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args))


if __name__ == "__main__":
    port = 8000
    print(f"job feed API on http://localhost:{port}/jobs?city=Pune&q=analyst")
    ThreadingHTTPServer(("", port), Handler).serve_forever()
