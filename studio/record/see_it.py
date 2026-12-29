"""Records the real programs of four older videos for the short part 'See it working'. Runs on GitHub (record.yml).
The two camera programs get a sample photo instead of a camera, and a small test server on this computer stands in for Telegram. The video says both."""
import http.server
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

import cv2
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
PRO, OUT, TMP = ROOT / "projects", ROOT / "studio/screens/see_it", Path("/tmp/see_it")
shutil.rmtree(TMP, ignore_errors=True)
shutil.rmtree(OUT, ignore_errors=True)
OUT.mkdir(parents=True)
LOG, GOT = {"when": time.strftime("%Y-%m-%d"), "shots": []}, []


class Telegram(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        body = self.rfile.read(int(self.headers["content-length"]))
        text = re.search(rb'name="caption"\r\n\r\n(.*?)\r\n--', body, re.S)
        import urllib.parse
        GOT.append(text[1].decode() if text else urllib.parse.parse_qs(body.decode("utf-8", "replace")).get("text", [""])[0])
        self.send_response(200), self.end_headers(), self.wfile.write(b'{"ok":true}')

    def log_message(self, *a):
        pass


threading.Thread(target=http.server.HTTPServer(("127.0.0.1", 8099), Telegram).serve_forever, daemon=True).start()
for name in ("phone-distraction", "person-alert", "rain-alert", "night-shift"):
    shutil.copytree(PRO / name, TMP / name)
    for f in (TMP / name).glob("*.py"):
        f.write_text(f.read_text(encoding="utf-8").replace("https://api.telegram.org", "http://127.0.0.1:8099"), encoding="utf-8")
    (TMP / name / ".streamlit").mkdir(exist_ok=True)
    (TMP / name / ".streamlit/secrets.toml").write_text('BOT_TOKEN = "test"\nCHAT_ID = "1"\n')

# which phone photo does the real detector understand?
r = subprocess.run([sys.executable, "-c", "import cv2,sys;from detector import look;print([look(cv2.imread(f))[1] for f in sys.argv[1:]])", *(str(ROOT / "studio/assets/see_it" / f) for f in ("phone.jpg", "phone_b.jpg"))], cwd=TMP / "phone-distraction", capture_output=True, text=True)
print(r.stdout, r.stderr[-500:])
LOG["phone_seen"] = r.stdout.strip().split("\n")[-1]

# the sample photos become short films, 25 pictures a second
photos = json.loads((ROOT / "studio/assets/see_it/photos.json").read_text(encoding="utf-8"))
if LOG["phone_seen"].startswith("[False, True"):
    photos["phone"]["file"] = photos["phone"]["other"]
for k, p in photos.items():
    im = cv2.imread(str(ROOT / "studio/assets/see_it" / p["file"]))
    im = cv2.resize(im, (1280, round(im.shape[0] * 1280 / im.shape[1]) // 2 * 2))
    w = cv2.VideoWriter(str(TMP / f"{k}.mp4"), cv2.VideoWriter_fourcc(*"mp4v"), 25, (im.shape[1], im.shape[0]))
    for _ in range(3000):
        w.write(im)
    w.release()
f = TMP / "phone-distraction/app.py"
s = f.read_text(encoding="utf-8")
assert "cv2.VideoCapture(0)" in s
f.write_text(s.replace("cv2.VideoCapture(0)", f"cv2.VideoCapture({str(TMP / 'phone.mp4')!r})"), encoding="utf-8")


def shot(page, name):
    page.screenshot(path=str(OUT / f"{name}.jpg"), type="jpeg", quality=84)
    LOG["shots"].append(name)
    print("shot", name, flush=True)


def start(folder, port):
    p = subprocess.Popen(["streamlit", "run", "app.py", "--server.port", str(port), "--server.headless", "true", "--browser.gatherUsageStats", "false", "--client.toolbarMode", "minimal"], cwd=TMP / folder)
    time.sleep(8)
    return p


def go(page, port):
    page.goto(f"http://localhost:{port}", timeout=60000)
    page.wait_for_selector("h1", timeout=180000)
    page.wait_for_timeout(6000)


run = lambda folder, *a, **e: subprocess.run([sys.executable, *a], cwd=TMP / folder, capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PYTHONIOENCODING": "utf-8", **e}).stdout.strip().split("\n")

with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page(viewport={"width": 1280, "height": 900}, device_scale_factor=2)
    # ---- rain: real forecast of today. The first city with rain on the way
    import importlib.util
    spec = importlib.util.spec_from_file_location("weather", PRO / "rain-alert/weather.py")
    W = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(W)
    for city in ("Kolkata", "Chennai", "Kochi", "Port Blair", "Colombo", "Singapore", "Kuala Lumpur", "Jakarta", "Manila", "Bogor", "Medan", "Manaus"):
        c = W.find_city(city)
        d = W.get_forecast(c["latitude"], c["longitude"])
        if W.rain_windows(d, W.local_now(d)):
            break
    LOG["city"] = city
    q = start("rain-alert", 8511)
    go(page, 8511)
    shot(page, "rain_a")
    page.get_by_label("City").fill(city)
    shot(page, "rain_b")
    page.get_by_label("City").press("Enter")
    page.wait_for_timeout(7000)
    shot(page, "rain_c")
    LOG["rain_run"] = run("rain-alert", "check.py", CITY=city, BOT_TOKEN="test", CHAT_ID="1")
    LOG["rain_got"] = GOT[:]
    GOT.clear()
    q.terminate()
    # ---- the two camera programs
    if "person" in photos:
        q = start("person-alert", 8512)
        go(page, 8512)
        page.get_by_label("Camera URL (IP Webcam app)").fill(str(TMP / "person.mp4"))
        page.get_by_label("Camera URL (IP Webcam app)").press("Enter")
        page.wait_for_timeout(3000)
        page.evaluate("document.querySelector('input[type=text]').style.color='transparent'")       # a file name, not a camera address
        shot(page, "person_a")
        page.get_by_text("Start watching").click()
        page.wait_for_timeout(15000)
        page.evaluate("document.querySelector('input[type=text]').style.color='transparent'")
        shot(page, "person_b")
        page.get_by_text("Start watching").evaluate("e=>e.scrollIntoView({block:'start'})")
        page.wait_for_timeout(800)
        shot(page, "person_c")
        page.get_by_text("alert sent").first.evaluate("e=>e.scrollIntoView({block:'end'})")
        page.wait_for_timeout(800)
        shot(page, "person_d")
        LOG["person_line"] = page.get_by_text("alert sent").first.inner_text()
        LOG["person_got"] = GOT[:]
        GOT.clear()
        q.terminate()
    if "phone" in photos:
        q = start("phone-distraction", 8513)
        go(page, 8513)
        slider = page.get_by_role("slider")
        slider.focus(), page.keyboard.press("ArrowLeft"), page.wait_for_timeout(2500)
        shot(page, "phone_a")
        page.get_by_text("Start study session").click()
        for i in range(1, 9):
            page.wait_for_timeout(2500)
            shot(page, f"phone_b{i}")
            if i == 5:
                LOG["phone_got"] = GOT[:]
        page.get_by_text("Start study session").click()
        page.wait_for_timeout(5000)
        shot(page, "phone_c")
        LOG["phone_got"] = GOT[:]
        q.terminate()
    # ---- the night shift: real websites, then one broken page
    LOG["night_1"] = run("night-shift", "check_sites.py")
    LOG["night_2"] = run("night-shift", "check_sites.py", "--break", BOT_TOKEN="", CHAT_ID="")
    LOG["night_report"] = (TMP / "night-shift/report.md").read_text(encoding="utf-8")
    b.close()
LOG["photos"] = photos
(OUT / "log.json").write_text(json.dumps(LOG, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(LOG, ensure_ascii=False, indent=1))
os._exit(0)
