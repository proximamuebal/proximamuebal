"""Windows companion: run python crimson_eye.py from a checkout. No third-party packages."""
import ctypes, http.server, json, os, secrets, shutil, subprocess, sys, webbrowser
from ctypes import wintypes
from urllib.parse import urlparse, parse_qs
from pathlib import Path
if sys.platform != "win32":
    raise SystemExit("Windows only; open docs/eye/index.html for browser mode.")
try:
    ctypes.windll.user32.SetProcessDPIAware()
except Exception:
    pass
ROOT = Path(__file__).resolve().parent
HTML = (ROOT / "docs" / "eye" / "index.html").read_bytes()
ASSETS = {
    "/crimson-poses-clean.webp": ROOT / "docs" / "eye" / "crimson-poses-clean.webp",
    "/crimson-eye-60fps.webp": ROOT / "assets" / "crimson-eye-60fps.webp",
}
token = secrets.token_urlsafe(24)
class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *_): pass
    def do_GET(self):
        path = urlparse(self.path)
        if self.headers.get("Host") != f"127.0.0.1:{self.server.server_port}" or parse_qs(path.query).get("key") != [token]:
            self.send_error(403); return
        if path.path == "/":
            body = HTML; typ = "text/html; charset=utf-8"
        elif path.path in ASSETS:
            try:
                body = ASSETS[path.path].read_bytes()
            except OSError:
                self.send_error(404); return
            typ = "image/webp"
        elif path.path == "/cursor":
            point = wintypes.POINT()
            if not ctypes.windll.user32.GetCursorPos(ctypes.byref(point)):
                self.send_error(503); return
            body = json.dumps({"x":point.x,"y":point.y}).encode(); typ = "application/json"
        else:
            self.send_error(404); return
        self.send_response(200)
        self.send_header("Content-Type",typ)
        self.send_header("Cache-Control","no-store")
        self.send_header("Referrer-Policy","no-referrer")
        self.end_headers()
        self.wfile.write(body)
with http.server.ThreadingHTTPServer(("127.0.0.1",0), Handler) as server:
    url = f"http://127.0.0.1:{server.server_port}/?key={token}&compact=1"
    edge = shutil.which("msedge") or os.path.join(os.environ.get("ProgramFiles(x86)","C:/Program Files (x86)"),"Microsoft","Edge","Application","msedge.exe")
    if os.path.isfile(edge): subprocess.Popen([edge, "--app="+url, "--window-size=560,490"])
    else: webbrowser.open(url)
    print("THE WITNESS — desktop gaze. Ctrl+C to stop.")
    try: server.serve_forever()
    except KeyboardInterrupt: pass
