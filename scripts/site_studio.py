#!/usr/bin/env python3
"""
site_studio.py — Zero-dependency Starlake Site Studio Web UI & Live Preview Server.
Default binding: http://127.0.0.1:8788
Copyright (c) 2026 Starlake (mrxmrx-gsheu3) — MIT License.
"""

from __future__ import annotations

import argparse
import json
import mimetypes
import sys
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import site_builder as sb  # noqa: E402

STUDIO_HTML = ROOT / "ui" / "studio.html"
PAUSED_HTML = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>Site Paused — Starlake</title>
<style>body{background:#09090b;color:#f4f4f5;font-family:system-ui,sans-serif;display:grid;place-items:center;min-height:100vh;text-align:center}
.box{padding:36px;border:1px solid #252738;border-radius:16px;background:#12131a;max-width:420px}
p{color:#a1a1aa;margin-top:8px}</style></head>
<body><div class="box"><h2>Site Currently Paused</h2><p>Start this site again from Starlake Site Studio.</p><p style="margin-top:16px;font-size:0.8rem">© 2026 Starlake</p></div></body></html>"""


class Handler(BaseHTTPRequestHandler):
    def _send_json(self, obj: object, code: int = 200) -> None:
        data = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _read_body(self) -> dict:
        n = int(self.headers.get("Content-Length", "0") or 0)
        return json.loads(self.rfile.read(n).decode("utf-8", errors="replace")) if n else {}

    def do_GET(self) -> None:
        path = urllib.parse.urlparse(self.path).path

        if path in ("/", "/studio", "/index.html"):
            data = STUDIO_HTML.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return

        if path == "/api/sites":
            self._send_json({"sites": sb.list_sites()})
            return

        if path.startswith("/api/sites/") and "/file/" in path:
            parts = path.split("/")
            name, fname = parts[3], parts[5]
            try:
                self._send_json({"filename": fname, "content": sb.read_site_file(name, fname)})
            except Exception as e:
                self._send_json({"error": str(e)}, 400)
            return

        if path.startswith("/api/dns"):
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            dom = q.get("domain", [""])[0]
            self._send_json(sb.dns_guide(dom))
            return

        if path.startswith("/preview/"):
            parts = path.split("/", 3)
            if len(parts) < 3 or not parts[2]:
                self._send_json({"error": "Site missing"}, 404)
                return
            name = parts[2]
            rel = parts[3] if len(parts) > 3 and parts[3] else "index.html"
            try:
                meta = sb.get_site(name)
            except Exception:
                self._send_json({"error": "Site not found"}, 404)
                return
            if meta.get("status") != "live":
                raw = PAUSED_HTML.encode("utf-8")
                self.send_response(503)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(raw)))
                self.end_headers()
                self.wfile.write(raw)
                return
            pub = (sb.site_dir(name) / "public").resolve()
            target = (pub / rel).resolve()
            if not str(target).startswith(str(pub)) or not target.is_file():
                self._send_json({"error": "File not found"}, 404)
                return
            mime, _ = mimetypes.guess_type(str(target))
            raw = target.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", mime or "application/octet-stream")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
            return

        self._send_json({"error": "Not found"}, 404)

    def do_POST(self) -> None:
        path = urllib.parse.urlparse(self.path).path
        try:
            body = self._read_body()
            if path == "/api/sites/create":
                meta = sb.create_site(
                    name=body.get("name", "").strip(),
                    title=body.get("title", "").strip(),
                    tagline=body.get("tagline", "Built with Starlake site-builder-ai.").strip(),
                    template=body.get("template", "landing"),
                    domain=body.get("domain", "").strip(),
                    owner=body.get("owner", "Starlake").strip() or "Starlake",
                )
                self._send_json(meta, 201)
                return
            if path.startswith("/api/sites/") and path.endswith("/status"):
                name = path.split("/")[3]
                self._send_json(sb.set_status(name, body.get("status", "live")))
                return
            if path.startswith("/api/sites/") and path.endswith("/file"):
                name = path.split("/")[3]
                self._send_json(sb.write_site_file(name, body.get("filename", "index.html"), body.get("content", "")))
                return
            if path.startswith("/api/sites/") and path.endswith("/domain"):
                name = path.split("/")[3]
                meta = sb.update_domain(name, body.get("domain", ""))
                self._send_json({"site": meta, "dns": sb.dns_guide(meta["domain"])})
                return
            if path.startswith("/api/sites/") and path.endswith("/delete"):
                name = path.split("/")[3]
                sb.delete_site(name)
                self._send_json({"deleted": name})
                return
            self._send_json({"error": "Not found"}, 404)
        except Exception as e:
            self._send_json({"error": str(e)}, 400)

    def log_message(self, format: str, *args) -> None:
        return


def main() -> int:
    parser = argparse.ArgumentParser(description="Start Starlake Site Studio UI")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8788)
    args = parser.parse_args()

    if not sb.list_sites():
        sb.create_site("starlake-home", title="Starlake", tagline="Build, edit, preview & deploy stunning websites with © 2026 Starlake.", template="landing")

    srv = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"Starlake Site Studio running at: http://{args.host}:{args.port}")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping Starlake Studio.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
