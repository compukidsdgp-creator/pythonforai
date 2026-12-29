"""Records the real lead desk for the video: real pages, real AI model, a real internet link. Runs on GitHub (record.yml).
Everything on these pictures was done by the program. All people and messages are invented."""
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
PRO, OUT, TMP = ROOT / "projects/lead-desk", ROOT / "studio/screens/pfa_lead_form", Path("/tmp/rec")
AI = "--no-ai" not in sys.argv
shutil.rmtree(TMP, ignore_errors=True)
shutil.rmtree(OUT, ignore_errors=True)
for d in ("a", "b"):
    (TMP / d).mkdir(parents=True)
OUT.mkdir(parents=True)
shutil.copy(PRO / "client.toml", TMP / "a")
(TMP / "b/client.toml").write_text((PRO / "client.toml").read_text(encoding="utf-8").replace("Demo Kapda Ghar", "Demo Mithai Ghar").replace("clothing shop", "sweet shop").replace('"clothes"', '"sweets"')
                                   .replace("5 cotton kurtas for a wedding on 20 February", "20 boxes of kaju katli for 10 March"), encoding="utf-8")
LOG, RUN = {"when": time.strftime("%Y-%m-%d"), "shots": []}, []


def env(d):
    return {**os.environ, "SHOP_DB": str(TMP / d / "shop.db"), "PYTHONIOENCODING": "utf-8"}


def py(d, *a):
    r = subprocess.run([sys.executable, *a], cwd=PRO, env=env(d), capture_output=True, text=True, encoding="utf-8")
    print(a, r.returncode, r.stdout[-1500:], r.stderr[-800:])
    return r.stdout


def start(d, file, port, *more):
    p = subprocess.Popen(["streamlit", "run", file, "--server.port", str(port), "--server.headless", "true", *more], cwd=PRO, env=env(d), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    RUN.append(p)
    time.sleep(5)


def tunnel(port):
    f = open(TMP / f"t{port}.log", "w+")
    RUN.append(subprocess.Popen(["cloudflared", "tunnel", "--url", f"http://localhost:{port}"], stdout=f, stderr=f))
    for _ in range(60):
        time.sleep(1)
        m = re.search(r"https://[a-z0-9-]+\.trycloudflare\.com", (TMP / f"t{port}.log").read_text())
        if m:
            host = m[0].split("//")[1]
            for _ in range(40):                                # the new name needs a moment until everybody knows it
                time.sleep(3)
                r = subprocess.run(["curl", "-s", "-H", "accept: application/dns-json", f"https://1.1.1.1/dns-query?name={host}&type=A"], capture_output=True, text=True).stdout
                ip = re.search(r'"data":"(\d+\.\d+\.\d+\.\d+)"', r)
                if ip:
                    print("tunnel", host, ip[1])
                    return m[0], [f"--host-resolver-rules=MAP {host} {ip[1]}"]
            print((TMP / f"t{port}.log").read_text()[-2500:])
    raise SystemExit("no tunnel: " + (TMP / f"t{port}.log").read_text()[-1500:])


def shot(page, name, **k):
    page.screenshot(path=str(OUT / f"{name}.jpg"), type="jpeg", quality=82, **k)
    LOG["shots"].append(name)


def settle(page, ms=900):
    page.wait_for_timeout(300)
    page.wait_for_function("!document.querySelector('[data-testid=stStatusWidget]')", timeout=30000)
    page.wait_for_timeout(ms)


def go(page, url):
    for i in range(8):
        try:
            page.goto(url, timeout=30000)
            page.wait_for_selector("h1", timeout=25000)
            return settle(page, 1200)
        except Exception as x:
            print("again", str(x)[:200])
            time.sleep(6)
    raise SystemExit("page does not open")


def center(page, words):
    """The place of these words on the picture is saved, so that the video can zoom in on it."""
    page.wait_for_timeout(600)
    box = page.evaluate("""w=>{const e=[...document.querySelectorAll('*')].filter(x=>x.children.length==0&&x.textContent.includes(w))[0];e.scrollIntoView({block:'center'});const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]}""", words)
    page.wait_for_timeout(500)
    LOG.setdefault("places", {})[words] = box


def write(page, label, text, name, step=3):
    box = page.get_by_label(label)
    box.click()
    for i in range(0, len(text), step):
        page.keyboard.type(text[i:i + step])
        page.wait_for_timeout(60)
        shot(page, f"{name}{i // step:02d}")


def order(page, prefix, name, email, words, wrong=True):
    shot(page, f"{prefix}_a")
    write(page, "Your name", name, f"{prefix}_n", 2)
    write(page, "Email (for an instant reply)", email, f"{prefix}_m")
    write(page, "What do you need?", words, f"{prefix}_w", 3)
    send = page.get_by_role("button", name="Send")
    if wrong:
        send.click()
        settle(page)
        page.get_by_text("Please allow us").scroll_into_view_if_needed()
        shot(page, f"{prefix}_x")
    page.get_by_text("You may contact me").click()
    settle(page, 400)
    send.scroll_into_view_if_needed()
    shot(page, f"{prefix}_y")
    t = time.time()
    send.click()
    page.get_by_text("We have your enquiry").wait_for(timeout=30000)
    LOG[f"{prefix}_answer_s"] = round(time.time() - t, 2)
    settle(page)
    shot(page, f"{prefix}_z")


def heats(d):
    import sqlite3
    c = sqlite3.connect(TMP / d / "shop.db")
    return c.execute("SELECT id, message, heat, why, heat_by, source FROM enquiries ORDER BY id").fetchall()


def wait_sorted(d, limit=900):
    t = time.time()
    while time.time() - t < limit and any(r[2] == "new" and not r[4] for r in heats(d)):
        time.sleep(2)
    LOG[f"{d}_sorted"] = heats(d)


with sync_playwright() as p:
    b = p.chromium.launch()
    wide = b.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1.5)
    PHONE = dict(viewport={"width": 390, "height": 780}, device_scale_factor=2, is_mobile=True, has_touch=True)
    try:
        LOG["practice"] = py("a", "practice.py")
        start("a", "board.py", 8502, "--server.address", "localhost")
        go(wide, "http://localhost:8502")
        shot(wide, "board_0")
        t = time.time()
        for i in range(1, 9):
            if not AI:
                break
            time.sleep(12)
            go(wide, "http://localhost:8502")
            shot(wide, f"board_{i}")
            LOG.setdefault("board_new", []).append([round(time.time() - t), sum(r[2] == "new" for r in heats("a"))])
        if AI:
            wait_sorted("a")
        LOG["a_30"] = heats("a")
        go(wide, "http://localhost:8502")
        shot(wide, "board_done")
        start("a", "form.py", 8501)
        link, rules = tunnel(8501) if shutil.which("cloudflared") else ("http://localhost:8501", [])
        phone = p.chromium.launch(args=rules).new_context(**PHONE).new_page()
        LOG["link"] = link
        go(phone, link + "/?from=instagram")
        order(phone, "f", "Pooja", "pooja@example.com", "Behen ki shaadi hai, 10 March se pehle 8 lehenga chahiye")
        go(wide, "http://localhost:8502")
        shot(wide, "board_pooja_new")
        LOG["pooja_first"] = heats("a")[-1]
        if AI:
            wait_sorted("a")
        go(wide, "http://localhost:8502")
        center(wide, "Behen ki shaadi hai")
        shot(wide, "board_pooja_hot")
        mails = sorted((PRO / "outbox").glob("*.eml"), key=lambda f: f.stat().st_mtime)
        LOG["mail"] = mails[-1].read_text(encoding="utf-8") if mails else ""
        row = wide.get_by_text("Lehenga ki range batao")
        center(wide, "Lehenga ki range")
        shot(wide, "change_a")
        boxes = wide.get_by_role("button", name="Warm").all() or wide.get_by_text("Warm", exact=True).all()
        y = row.bounding_box()["y"]
        near = min(boxes, key=lambda k: abs((k.bounding_box() or {"y": 9e9})["y"] - y))
        LOG["warm_button"] = near.bounding_box()
        near.click()
        settle(wide)
        center(wide, "Lehenga ki range")
        shot(wide, "change_b")
        go(wide, "http://localhost:8502")
        wide.get_by_text("Where do they come from?").scroll_into_view_if_needed()
        shot(wide, "chart")
        LOG["remind"] = py("a", "remind.py")
        # ---- the same programs for another client: only client.toml is different
        start("b", "form.py", 8503)
        start("b", "board.py", 8504, "--server.address", "localhost")
        go(phone, "http://localhost:8503/?from=whatsapp")
        order(phone, "g", "Kabir", "kabir@example.com", "50 box kaju katli chahiye, 10 March ko office party hai", wrong=False)
        if AI:
            wait_sorted("b")
        go(wide, "http://localhost:8504")
        shot(wide, "board_b")
        mails = sorted((PRO / "outbox").glob("*.eml"), key=lambda f: f.stat().st_mtime)
        LOG["mail_b"] = mails[-1].read_text(encoding="utf-8")
    finally:
        for x in RUN:
            x.terminate()
        (OUT / "log.json").write_text(json.dumps(LOG, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(LOG, ensure_ascii=False)[:6000])
