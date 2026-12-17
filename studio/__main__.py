"""Local CLI and browser editor. No hosted account or package installation."""
import argparse
import base64
from contextlib import ExitStack
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
import signal
import subprocess
import sys
import tempfile
import threading
import webbrowser

from .engine import Engine, ACTIONS, stop_writers
from .patterns import Library, PatternModel

ROOT = Path(__file__).resolve().parent


def read_file(name):
    if not name:
        return ""
    with open(name, "rb") as file:
        raw = file.read(256001)
    if len(raw) > 256000:
        raise ValueError("File larger than 256000 bytes.")
    return raw.decode()


def failure(exc):
    if isinstance(exc, (UnicodeError, json.JSONDecodeError, RecursionError)):
        return {"status": "HOLD", "reason": "Unreadable or excessively nested input."}
    if isinstance(exc, OSError):
        return {"status": "HOLD", "reason": "Unable to read a requested file or open the local server."}
    return {"status": "HOLD", "reason": str(exc)}


def server(engine, port=0):
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    scripts = re.findall(r"<script>(.*?)</script>", html, re.S)
    hashes = " ".join("'sha256-" + base64.b64encode(hashlib.sha256(s.encode()).digest()).decode() + "'"
                      for s in scripts)
    policy = ("default-src 'none'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'; "
              "connect-src 'self'; style-src 'unsafe-inline'; script-src " + hashes)

    busy = threading.Lock()

    class Handler(BaseHTTPRequestHandler):
        def setup(self):
            super().setup()
            self.connection.settimeout(10)

        def log_message(self, *args):
            # Keep manuscripts, URLs and filenames out of console history.
            pass

        def send(self, code, value):
            page = isinstance(value, str)
            body = (value if page else json.dumps(value)).encode()
            self.send_response(code)
            self.send_header("Content-Type", ("text/html" if page else "application/json") + "; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Content-Security-Policy", policy)
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def allowed(self):
            return self.headers.get("Host") == self.server.address

        def do_GET(self):
            if self.path == "/favicon.ico" and self.allowed():
                self.send(204, "")
            elif self.path == "/" and self.allowed():
                self.send(200, html)
            else:
                self.send(404, {"status": "HOLD", "reason": "Unknown page."})

        def do_POST(self):
            if (self.path != "/api/run" or not self.allowed() or
                    self.headers.get("Origin") != "http://" + self.server.address or
                    self.headers.get("X-WI-Studio") != "1" or
                    self.headers.get_content_type() != "application/json"):
                self.send(403, {"status": "HOLD", "reason": "Use this Studio tab."})
                return
            try:
                size = int(self.headers.get("Content-Length", "0"))
                if not 0 < size <= 1000000:
                    raise ValueError("Request must be between 1 byte and 1 MB.")
                body = json.loads(self.rfile.read(size).decode())
                if not busy.acquire(blocking=False):
                    self.send(409, {"status": "HOLD", "reason": "Another local job is running. Wait for it to finish."})
                    return
                try:
                    result = engine.run(body)
                finally:
                    busy.release()
            except (ValueError, OSError, RecursionError) as exc:
                self.send(422, failure(exc))
                return
            self.send(200, result)

    instance = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    instance.address = "127.0.0.1:%d" % instance.server_port
    return instance


def main():
    parser = argparse.ArgumentParser(prog="python3 -m studio", description=__doc__)
    parser.add_argument("action", choices=("serve",) + ACTIONS, nargs="?", default="serve")
    parser.add_argument("file", nargs="?")
    parser.add_argument("--port", type=int, default=0)
    parser.add_argument("--open", action="store_true")
    parser.add_argument("--level", default="standard")
    parser.add_argument("--register", default="neutral")
    parser.add_argument("--words")
    parser.add_argument("--lock", action="append", default=[])
    parser.add_argument("--sample")
    parser.add_argument("--compare")
    parser.add_argument("--consent", action="store_true")
    parser.add_argument("--human", help="Directory of authorized writer examples")
    parser.add_argument("--machine", help="Directory of generated examples")
    parser.add_argument("--library", help="Local .txt and .md collection")
    model = parser.add_mutually_exclusive_group()
    model.add_argument("--writer", help="Path to a trusted local stdin/stdout writer")
    model.add_argument("--apple", action="store_true", help="Compile the optional on-device Swift adapter")
    args = parser.parse_args()
    # Closing the terminal or stopping the process cleans up like Ctrl+C.
    for name in ("SIGTERM", "SIGHUP"):
        if hasattr(signal, name):
            signal.signal(getattr(signal, name), signal.default_int_handler)
    try:
        with ExitStack() as stack:
            if bool(args.human) != bool(args.machine):
                raise ValueError("Supply both --human and --machine.")
            if not 0 <= args.port <= 65535:
                raise ValueError("Port must be 0 to 65535.")
            writer = str(Path(args.writer).resolve(strict=True)) if args.writer else None
            if args.apple:
                temp = stack.enter_context(tempfile.TemporaryDirectory())
                writer = str(Path(temp) / "writer")
                try:
                    subprocess.run(["swiftc", "-parse-as-library", str(ROOT / "apple.swift"), "-o", writer],
                                   timeout=90, capture_output=True, check=True)
                except (OSError, subprocess.SubprocessError) as exc:
                    raise ValueError("Apple support needs Swift and the FoundationModels framework.") from exc
            engine = Engine(writer, PatternModel(args.human, args.machine) if args.human else None,
                            Library(args.library) if args.library else None)
            if args.action == "serve":
                if args.file:
                    parser.error("Choose a command before a file.")
                httpd = stack.enter_context(server(engine, args.port))
                url = "http://" + httpd.address + "/"
                print("Writing Intelligence Studio 11.0.0", url, "• Ctrl+C to stop", flush=True)
                if args.open:
                    webbrowser.open(url)
                httpd.serve_forever()
            elif args.file:
                result = engine.run(dict(action=args.action, text=read_file(args.file),
                                         level=args.level, register=args.register, words=args.words or "",
                                         locks=args.lock, consent=args.consent,
                                         sample=read_file(args.sample), compare=read_file(args.compare)))
                print(json.dumps(result, indent=2))
            else:
                parser.error("Provide a file to review.")
    except (ValueError, OSError, RecursionError) as exc:
        print(json.dumps(failure(exc)), file=sys.stderr)
        return 3
    except KeyboardInterrupt:
        return 0
    finally:
        stop_writers()
    return 0


if __name__ == "__main__":
    sys.exit(main())
