#!/usr/bin/env python3
"""Semester V PYQ tracker.

    python3 app.py                 # http://127.0.0.1:8040
    python3 app.py --port 9000
    python3 app.py --lan           # let your phone and other devices on the Wi-Fi open it
                                   # (same as --host 0.0.0.0; prints the address to use)

Pages:   /  (overview)   /aads   /se   /ml   /dp
API:     GET  /api/subjects             one line per subject
         GET  /api/subjects/<subject>   every question, merged repeats, papers
         GET  /api/progress             what you have ticked and flagged
         POST /api/progress             {"questions": {key: {"done": bool, "flag": bool}},
                                         "exams": {subject: "YYYY-MM-DD" | null}}
Files:   /files/sem 5/<folder>/PYQs/...
                                        the question-paper PDFs and figure crops

Progress is saved to progress.json next to this file, so it can be committed
with the rest of the notes. No packages needed beyond Python 3.
"""
import argparse
import datetime
import gzip
import ipaddress
import json
import mimetypes
import os
import re
import socket
import tempfile
import threading
import urllib.parse
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pyqdata

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent  # the college repo: "sem 5/..."
STATIC = HERE / "static"
PROGRESS = HERE / "progress.json"

DATA = pyqdata.build_all()
DATA_JSON = {slug: json.dumps(p, ensure_ascii=False).encode() for slug, p in DATA.items()}
KEYS = {a["key"] for p in DATA.values() for it in p["items"] for a in it["asks"]}
PAGES = {"/": None, **{f"/{slug}": slug for slug in DATA}}
# question papers and their figure crops, nothing else: the subjects' PYQ folders
FILE_RE = re.compile(r"^sem 5/(?:AADS|software|ML|DSE)/PYQs/"
                     r"(?:[\w.-]+\.pdf|images/[\w.-]+/[\w.-]+\.(?:jpg|jpeg|png))$")
STATIC_RE = re.compile(r"^[\w.-]+\.(?:js|css|svg)$")
GZIP_TYPES = ("text/", "application/json", "application/javascript", "image/svg+xml")
LOCK = threading.Lock()


def now_iso():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def load_progress():
    try:
        p = json.loads(PROGRESS.read_text(encoding="utf-8"))
    except FileNotFoundError:
        p = {}
    except (OSError, ValueError) as e:
        raise SystemExit(f"progress.json could not be read ({e}); fix or move it, then start again.")
    p.setdefault("version", 1)
    p.setdefault("exams", {})
    p.setdefault("questions", {})
    return p


def save_progress(p):
    p["updated"] = now_iso()
    fd, tmp = tempfile.mkstemp(dir=HERE, prefix=".progress-", suffix=".json")
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        json.dump(p, fh, ensure_ascii=False, indent=1, sort_keys=True)
        fh.write("\n")
    os.chmod(tmp, 0o644)
    os.replace(tmp, PROGRESS)


PROG = load_progress()


def merge_progress(body):
    """Apply one batch of changes from the page; return the saved state."""
    if not isinstance(body, dict):
        raise ValueError("expected a JSON object")
    qs = body.get("questions", {})
    exams = body.get("exams", {})
    if not isinstance(qs, dict) or not isinstance(exams, dict):
        raise ValueError("questions and exams must be objects")
    stamp = now_iso()
    with LOCK:
        for key, change in qs.items():
            if key not in KEYS or not isinstance(change, dict):
                continue
            cur = dict(PROG["questions"].get(key, {}))
            for field in ("done", "flag"):
                if field in change:
                    cur[field] = bool(change[field])
            if change.get("done") is True and not PROG["questions"].get(key, {}).get("done"):
                cur["at"] = stamp
            if cur.get("done") or cur.get("flag"):
                cur.setdefault("at", stamp)
                PROG["questions"][key] = cur
            else:
                PROG["questions"].pop(key, None)
        for slug, day in exams.items():
            if slug not in DATA:
                continue
            if day is None or day == "":
                PROG["exams"].pop(slug, None)
            elif isinstance(day, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", day):
                PROG["exams"][slug] = day
        save_progress(PROG)
        return json.loads(json.dumps(PROG))


def page_html(slug):
    """index.html with every subject's data and the saved progress inlined, so
    the page draws on first paint without waiting for API calls."""
    html = (STATIC / "index.html").read_text(encoding="utf-8")
    with LOCK:
        prog = json.dumps(PROG, ensure_ascii=False)
    boot = '{"route":%s,"subjects":{%s},"progress":%s}' % (
        json.dumps(slug or "overview"),
        ",".join(f'"{s}":{b.decode()}' for s, b in DATA_JSON.items()),
        prog,
    )
    boot = boot.replace("<", "\\u003c")
    return html.replace("<!--BOOT-->", f'<script id="boot" type="application/json">{boot}</script>').encode()


class Handler(BaseHTTPRequestHandler):
    server_version = "PYQTracker/1"

    def log_request(self, code="-", size="-"):  # quieter console: only failed requests
        try:
            if int(code) < 400:
                return
        except (TypeError, ValueError):
            pass
        super().log_request(code, size)

    def send(self, status, body=b"", ctype="text/plain; charset=utf-8", cache="no-cache"):
        # pages carry every question (~430 KB); gzip makes that ~75 KB for a phone
        text = ctype.startswith(GZIP_TYPES)
        packed = text and len(body) > 1400 and "gzip" in self.headers.get("Accept-Encoding", "")
        if packed:
            body = gzip.compress(body, 6)
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        if packed:
            self.send_header("Content-Encoding", "gzip")
        if text:
            self.send_header("Vary", "Accept-Encoding")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", cache)
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def send_json(self, obj, status=HTTPStatus.OK):
        body = obj if isinstance(obj, bytes) else json.dumps(obj, ensure_ascii=False).encode()
        self.send(status, body, "application/json; charset=utf-8", cache="no-store")

    def not_found(self):
        self.send(HTTPStatus.NOT_FOUND, b"Not found. Try / or /aads, /se, /ml, /dp.\n")

    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        path = urllib.parse.urlsplit(self.path).path
        if len(path) > 1:
            path = path.rstrip("/")
        if path in PAGES:
            return self.send(HTTPStatus.OK, page_html(PAGES[path]), "text/html; charset=utf-8")
        if path == "/api/subjects":
            return self.send_json([
                {"slug": s, "code": p["code"], "title": p["title"], "papers": len(p["papers"]),
                 "parts": p["parts"], "questions": len(p["items"]), "url": f"/api/subjects/{s}"}
                for s, p in DATA.items()
            ])
        if path.startswith("/api/subjects/"):
            slug = path.rsplit("/", 1)[-1]
            return self.send_json(DATA_JSON[slug]) if slug in DATA_JSON else self.not_found()
        if path == "/api/progress":
            with LOCK:  # copy under the lock, send outside it: a slow phone mustn't block saves
                body = json.dumps(PROG, ensure_ascii=False).encode()
            return self.send_json(body)
        if path.startswith("/static/"):
            name = path[len("/static/"):]
            f = STATIC / name
            if STATIC_RE.match(name) and f.is_file():
                ctype = mimetypes.guess_type(name)[0] or "application/octet-stream"
                if ctype.startswith("text/") or ctype.endswith("javascript"):
                    ctype += "; charset=utf-8"
                return self.send(HTTPStatus.OK, f.read_bytes(), ctype)
            return self.not_found()
        if path.startswith("/files/"):
            rel = urllib.parse.unquote(path[len("/files/"):])
            f = (REPO / rel).resolve()
            if FILE_RE.match(rel) and f.is_relative_to(REPO) and f.is_file():
                ctype = mimetypes.guess_type(f.name)[0] or "application/octet-stream"
                return self.send(HTTPStatus.OK, f.read_bytes(), ctype, cache="max-age=3600")
            return self.not_found()
        if path == "/favicon.ico":
            return self.send(HTTPStatus.NO_CONTENT)
        return self.not_found()

    def do_POST(self):
        path = urllib.parse.urlsplit(self.path).path.rstrip("/")
        if path != "/api/progress":
            return self.not_found()
        try:
            n = int(self.headers.get("Content-Length") or 0)
            if n <= 0 or n > 2_000_000:
                raise ValueError("empty or oversized request")
            saved = merge_progress(json.loads(self.rfile.read(n)))
        except ValueError as e:
            return self.send_json({"ok": False, "error": str(e)}, HTTPStatus.BAD_REQUEST)
        except OSError as e:
            return self.send_json({"ok": False, "error": f"could not write progress.json: {e}"},
                                  HTTPStatus.INTERNAL_SERVER_ERROR)
        return self.send_json({"ok": True, "progress": saved})


TAILNET = ipaddress.ip_network("100.64.0.0/10")


def reachable_addresses():
    """This laptop's address on the Wi-Fi/LAN and on Tailscale (if it is up).
    Connecting a UDP socket only picks a route; no packet is sent."""
    found = []
    for probe in ("192.0.2.1", "100.100.100.100"):  # a documentation address; Tailscale's DNS
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
                s.connect((probe, 9))
                ip = s.getsockname()[0]
        except OSError:
            continue
        if ip not in found and not ip.startswith("127."):
            found.append(ip)
    return found


def main():
    ap = argparse.ArgumentParser(description="Semester V PYQ progress tracker")
    ap.add_argument("--host", default="127.0.0.1", help="use 0.0.0.0 to allow other devices (default: this laptop only)")
    ap.add_argument("--lan", action="store_true", help="same as --host 0.0.0.0: devices on your Wi-Fi can open it")
    ap.add_argument("--port", type=int, default=8040)
    args = ap.parse_args()
    host = "0.0.0.0" if args.lan else args.host
    srv = ThreadingHTTPServer((host, args.port), Handler)
    everywhere = host in ("0.0.0.0", "")
    shown = "127.0.0.1" if everywhere else host
    total = sum(len(p["items"]) for p in DATA.values())
    print(f"PYQ tracker: {total} questions across {len(DATA)} subjects")
    print(f"  open http://{shown}:{args.port}/  (pages: /aads /se /ml /dp)")
    if everywhere:
        for ip in reachable_addresses():
            via = "Tailscale" if ipaddress.ip_address(ip) in TAILNET else "same Wi-Fi"
            print(f"  {via + ':':11} http://{ip}:{args.port}/")
    print(f"  progress file: {PROGRESS}")
    print("  Ctrl+C to stop")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")
    finally:
        srv.server_close()


if __name__ == "__main__":
    main()
