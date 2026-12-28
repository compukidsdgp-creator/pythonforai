"""Takes the real pictures of the Kharcha app for its video (phone-size Chrome, Indian time)."""
import functools
import http.server
import io
import threading
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT, APP = HERE / "assets/phone_app", HERE.parent / "projects/kharcha-phone-app"


def serve(folder, port):
    s = http.server.ThreadingHTTPServer(("127.0.0.1", port), functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(folder)))
    threading.Thread(target=s.serve_forever, daemon=True).start()


with sync_playwright() as p:
    serve(APP / "first-version", 8131); serve(APP / "app", 8132)
    b = p.chromium.launch(); c = b.new_context(**p.devices["Pixel 7"], timezone_id="Asia/Kolkata", locale="en-IN")
    talk = []

    def snap(g, name): g.wait_for_timeout(450); Image.open(io.BytesIO(g.screenshot())).convert("RGB").resize((720, 1467)).save(OUT / f"{name}.jpg", quality=88)

    for port, k in ((8131, "v1"), (8132, "v2")):
        g = c.new_page(); g.on("dialog", lambda d: (talk.append(d.message), d.accept())); g.goto(f"http://127.0.0.1:{port}/"); snap(g, f"{k}_empty")
        for i, (a, cat) in enumerate((("120", "Food"), ("45.50", "Travel"), ("899", "Bills"))):
            g.fill("#amount", a); (i == 0) and snap(g, f"{k}_typed"); g.tap(f"[data-cat={cat}]"); snap(g, f"{k}_{i + 1}")
        g.fill("#amount", "-50"); g.tap("[data-cat=Other]"); snap(g, f"{k}_minus"); print(k, g.locator("#list li").count(), g.inner_text("#month")); g.wait_for_timeout(900); c.set_offline(True)
        try: g.reload(timeout=6000); print(k, "offline: opens", g.inner_text("#month"))
        except Exception as e: print(k, "offline:", str(e).split("\n")[0])
        c.set_offline(False)
    print(talk)
