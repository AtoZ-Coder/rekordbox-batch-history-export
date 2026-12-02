"""Tiny local web server: http://127.0.0.1:<port> — only reachable from this computer."""

from __future__ import annotations

import json
import threading
import traceback
import webbrowser
from dataclasses import asdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from . import export
from .sources import History, Source, find_sources, load_histories

STATIC = Path(__file__).parent / "static"
_cache: dict[str, tuple[float, list[History]]] = {}
_lock = threading.Lock()


def _histories(src: Source) -> list[History]:
    mtime = max(
        (Path(str(src.path) + s).stat().st_mtime for s in ("", "-wal") if Path(str(src.path) + s).exists()),
        default=0,
    )
    with _lock:
        hit = _cache.get(src.id)
        if hit and hit[0] == mtime:
            return hit[1]
        hs = load_histories(src)
        _cache[src.id] = (mtime, hs)
        return hs


def _select(source_id: str) -> list[Source]:
    sources = find_sources()
    picked = [s for s in sources if source_id in ("all", s.id)]
    if not picked:
        raise LookupError("That library isn't connected any more. Plug it back in and press Rescan.")
    return picked


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):  # keep the terminal quiet
        pass

    def _send(self, code: int, body: bytes, ctype: str, extra: dict | None = None):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def _json(self, obj, code: int = 200):
        self._send(code, json.dumps(obj).encode(), "application/json")

    def _route(self, method: str):
        url = urlparse(self.path)
        q = {k: v[0] for k, v in parse_qs(url.query).items()}
        try:
            if method == "GET" and url.path in ("/", "/index.html"):
                return self._send(200, (STATIC / "index.html").read_bytes(), "text/html; charset=utf-8")

            if method == "GET" and url.path == "/api/sources":
                srcs = find_sources()
                return self._json([{"id": s.id, "label": s.label, "kind": s.kind, "path": str(s.path)} for s in srcs])

            if method == "GET" and url.path == "/api/histories":
                src = _select(q.get("source", ""))[0]
                return self._json({"label": src.label, "histories": [asdict(h) for h in _histories(src)]})

            if method == "POST" and url.path == "/api/export":
                folders = []
                for src in _select(q.get("source", "all")):
                    out = export.DEFAULT_OUT / export._safe(src.label)
                    export.export_txt(_histories(src), out)
                    folders.append(str(out))
                return self._json({"folders": folders})

            if method == "GET" and (STATIC / url.path.lstrip("/")).is_file() and "/" not in url.path.lstrip("/"):
                f = STATIC / url.path.lstrip("/")
                ctype = {".js": "text/javascript", ".html": "text/html"}.get(f.suffix, "application/octet-stream")
                return self._send(200, f.read_bytes(), ctype + "; charset=utf-8")

            return self._json({"error": "not found"}, 404)
        except LookupError as e:
            return self._json({"error": str(e)}, 404)
        except Exception as e:  # show the problem in the page instead of a blank screen
            traceback.print_exc()
            return self._json({"error": f"{type(e).__name__}: {e}"}, 500)

    def do_GET(self):
        self._route("GET")

    def do_POST(self):
        self._route("POST")


def serve(port: int = 8765, open_browser: bool = True) -> None:
    for p in range(port, port + 20):
        try:
            httpd = ThreadingHTTPServer(("127.0.0.1", p), Handler)
            break
        except OSError:
            continue
    else:
        raise SystemExit(f"No free port between {port} and {port + 19}")
    url = f"http://127.0.0.1:{httpd.server_port}"
    print(f"Rekordbox Stats running at {url}  (Ctrl+C to stop)")
    if open_browser:
        threading.Timer(0.5, webbrowser.open, args=(url,)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
