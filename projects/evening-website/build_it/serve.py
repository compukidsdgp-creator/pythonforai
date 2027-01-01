"""Shows your website the way GitHub will show it.
    python serve.py          only on this computer
    python serve.py phone    also for the phone in your home Wi-Fi. Stop it with Ctrl + C.
Windows opens radio.jpg when the file is called Radio.JPG. GitHub does not, and this program does not."""
import html
import os
import socket
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

SITE, PORT = Path(__file__).resolve().parent / "my_site", 8000


def look(site, address):
    """Gives back (the file, a hint). The file is None if GitHub would not find it."""
    here, parts = Path(site), [p for p in unquote(urlsplit(address).path).split("/") if p]
    if urlsplit(address).path.endswith("/"):
        parts.append("index.html")
    for part in parts:
        names = os.listdir(here) if here.is_dir() else []
        if part.startswith("."):
            return None, ""
        if part not in names:
            close = next((n for n in names if n.lower() == part.lower()), "")
            return None, f"The file is called {close}" if close else ""
        here = here / part
    return (here, "") if here.is_file() else (None, "")


class Server(ThreadingHTTPServer):
    allow_reuse_address = os.name != "nt"                      # on Windows a second serve.py would start without a word


class Like_GitHub(SimpleHTTPRequestHandler):
    def do_GET(self):
        file, hint = look(SITE, self.path)
        name = unquote(urlsplit(self.path).path).lstrip("/") or "index.html"
        if file:
            kind, data, code = self.guess_type(str(file)), file.read_bytes(), 200
            print(f"  ok       {name}")
        else:
            kind, code = "text/html; charset=utf-8", 404
            data = f"<title>404</title><h1>404</h1><p>There is no {html.escape(name)} here.</p>".encode()
            if name != "favicon.ico":
                print(f"  MISSING  {name}" + (f"     {hint}" if hint else ""))
        self.send_response(code)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *a):
        pass


def address():
    """The address of this computer in the home Wi-Fi. Nothing is sent."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        try:
            s.connect(("192.0.2.1", 9))
            return s.getsockname()[0]
        except OSError:
            return ""


if __name__ == "__main__":
    phone = sys.argv[1:] == ["phone"]
    try:
        server = Server(("" if phone else "127.0.0.1", PORT), Like_GitHub)
    except OSError:
        sys.exit("  STOP: serve.py is already running in another terminal. Close it there with Ctrl + C.")
    print(f"\n  This computer:  http://localhost:{PORT}")
    if phone:
        print(f"  Your phone:     http://{address() or 'no-wifi-found'}:{PORT}    (the same Wi-Fi, only at home)")
        print("  Windows asks?   Allow it, for private networks")
    print("  Stop:           Ctrl + C\n", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("  Stopped.")
