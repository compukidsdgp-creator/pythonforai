"""Records the real mini CRM for the video: real pages, real AI model. Runs on GitHub (record.yml). All people are invented."""
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
PRO, OUT, TMP = ROOT / "projects/mini-crm", ROOT / "studio/screens/pfa_mini_crm", Path("/tmp/rec_crm")
AI = "--no-ai" not in sys.argv
for d in (TMP, OUT):
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
(TMP / "b").mkdir()
(TMP / "b/client.toml").write_text('shop = "Demo Coaching"\nkind = "coaching centre"\n', encoding="utf-8")
(TMP / "c").mkdir()
(TMP / "c/client.toml").write_text('shop = "Demo Darzi"\nkind = "tailor shop"\n', encoding="utf-8")
LOG, RUN = {"when": time.strftime("%Y-%m-%d"), "shots": [], "places": {}}, []
env = lambda d="": {**os.environ, "SHOP_DB": str(TMP / d / "shop.db"), "PYTHONIOENCODING": "utf-8"}


def start(port, d=""):
    RUN.append(subprocess.Popen(["streamlit", "run", "desk.py", "--server.port", str(port), "--server.address", "localhost", "--server.headless", "true"], cwd=PRO, env=env(d), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
    time.sleep(5)


def settle(p, ms=700):
    p.wait_for_timeout(300)
    p.wait_for_function("!document.querySelector('[data-testid=stStatusWidget]')", timeout=60000)
    p.wait_for_timeout(ms)


def shot(p, name):
    p.screenshot(path=str(OUT / f"{name}.jpg"), type="jpeg", quality=82)
    LOG["shots"].append(name)


def box(p, loc, key):
    LOG["places"][key] = [round(v, 1) for v in loc.bounding_box().values()] if loc.bounding_box() else None


def center(p, words, key):
    b = p.evaluate("""w=>{const e=[...document.querySelectorAll('*')].filter(x=>x.children.length==0&&x.textContent.includes(w)).pop();e.scrollIntoView({block:'center'});const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]}""", words)
    p.wait_for_timeout(500)
    LOG["places"][key] = [round(v, 1) for v in b]


def write(p, box_, text, name, step=3):
    box_.click()
    for i in range(0, len(text), step):
        p.keyboard.type(text[i:i + step])
        p.wait_for_timeout(50)
        shot(p, f"{name}{i // step:02d}")


def open_card(p, name):
    p.get_by_text(name, exact=False).first.scroll_into_view_if_needed()
    row = p.locator("[data-testid=stVerticalBlockBorderWrapper], [data-testid=stLayoutWrapper]").filter(has_text=name).filter(has=p.get_by_role("button", name="Open")).last
    b = row.get_by_role("button", name="Open").first
    box(p, b, f"open {name}")
    shot(p, f"before_{name.split()[0].lower()}")
    b.click()
    settle(p)


with sync_playwright() as pw:
    p = pw.chromium.launch().new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1.5)
    try:
        r = subprocess.run([sys.executable, "practice.py"], cwd=PRO, env=env(), capture_output=True, text=True)
        LOG["practice"] = r.stdout
        start(8505)
        p.goto("http://localhost:8505")
        p.wait_for_selector("h1")
        settle(p, 1500)
        shot(p, "home")
        open_card(p, "Neha Gupta")
        shot(p, "neha")
        center(p, "What was said?", "said")
        shot(p, "neha_form")
        said = p.get_by_label("What was said?").first
        write(p, said, "Advance 5000 dene ko taiyar hain", "neha_s")
        p.get_by_role("button", name="Save the talk").first.scroll_into_view_if_needed()
        b = p.get_by_role("button", name="Save the talk").first
        box(p, b, "save")
        shot(p, "neha_nostep")
        b.click()
        settle(p)
        p.mouse.move(5, 5)
        err = p.locator("[data-testid=stAlert]").last
        LOG["refused"] = err.inner_text()
        err.scroll_into_view_if_needed()
        p.wait_for_timeout(400)
        box(p, err, "refused")
        shot(p, "neha_refused")
        write(p, p.get_by_label("Next step").last, "Collect the advance", "neha_t")
        b = p.get_by_role("button", name="Save the talk").first
        b.scroll_into_view_if_needed()
        box(p, b, "save2")
        shot(p, "neha_ready")
        b.click()
        settle(p, 1200)
        p.evaluate("()=>{const m=document.querySelector('[data-testid=stMain]');m&&m.scrollTo(0,0)}")
        p.wait_for_timeout(600)
        shot(p, "neha_saved")
        p.get_by_role("tab", name="Same person?").click()
        settle(p)
        shot(p, "same")
        LOG["pairs"] = p.get_by_role("button", name="One person: join").count()
        b = p.get_by_role("button", name="One person: join").first
        box(p, b, "join")
        b.click()
        settle(p)
        shot(p, "same_1")
        LOG["pairs_1"] = p.get_by_role("button", name="One person: join").count()
        b = p.get_by_role("button", name="One person: join").first
        b.click()
        settle(p)
        shot(p, "same_2")
        LOG["pairs_2"] = p.get_by_role("button", name="One person: join").count()
        t = p.get_by_role("button", name="Two people").first
        if t.count():
            t.scroll_into_view_if_needed()
            box(p, t, "two people")
            shot(p, "family")
            t.click()
            settle(p)
            shot(p, "family_done")
        p.get_by_role("tab", name="Today").click()
        settle(p)
        open_card(p, "Asha Sen")
        shot(p, "asha")
        center(p, "The whole story", "story")
        shot(p, "asha_story")
        p.evaluate("()=>{const m=document.querySelector('[data-testid=stMain]');m&&m.scrollTo(0,0)}")
        if AI:
            b = p.get_by_role("button", name="Three notes before the call")
            box(p, b, "ai")
            t0 = time.time()
            b.click()
            p.wait_for_timeout(600)
            shot(p, "ai_reading")
            p.get_by_text("The AI only chose the notes").or_(p.get_by_text("did not")).first.wait_for(timeout=240000)
            LOG["ai_s"] = round(time.time() - t0, 1)
            settle(p)
            shot(p, "ai_notes")
        p.get_by_role("button", name="Save a copy of shop.db").scroll_into_view_if_needed()
        p.get_by_role("button", name="Save a copy of shop.db").click()
        settle(p)
        shot(p, "backup")
        # ---- the same program for another client
        start(8506, "b")
        p.goto("http://localhost:8506")
        p.wait_for_selector("h1")
        settle(p, 1200)
        p.get_by_role("tab", name="People").click()
        settle(p)
        shot(p, "coach_a")
        for lab, text, n in (("Name", "Riya Pal", "coach_n"), ("Email", "riya@example.com", "coach_e"), ("What does the customer want?", "Python batch from 15 January", "coach_w"), ("Next step", "Call with the timings", "coach_s")):
            q = p.get_by_label(lab, exact=True).last
            q.scroll_into_view_if_needed()
            write(p, q, text, n, 4)
        b = p.get_by_role("button", name="Add", exact=True)
        b.scroll_into_view_if_needed()
        shot(p, "coach_ready")
        b.click()
        settle(p, 1000)
        p.evaluate("()=>{const m=document.querySelector('[data-testid=stMain]');m&&m.scrollTo(0,0)}")
        p.wait_for_timeout(500)
        shot(p, "coach_done")
        # ---- a demo: three open orders of a client, with changed names and invented addresses
        start(8507, "c")
        p.goto("http://localhost:8507")
        p.wait_for_selector("h1")
        settle(p, 1000)
        for i, (what, step) in enumerate((("2 suits, trial on Friday", "Call before the trial"), ("Blouse for a wedding", "Ask for the colour"), ("6 school shirts", "Tell him the price")), 1):
            p.get_by_role("tab", name="People").click()
            settle(p, 300)
            f = p.locator("[data-testid=stForm]").filter(has_text="Add a customer by hand")
            for lab, text in (("Name", f"Customer {i}"), ("Email", f"c{i}@example.com"), ("What does the customer want?", what), ("Next step", step)):
                f.get_by_label(lab, exact=True).fill(text)
            d = f.locator("[data-testid=stDateInput]")       # year, month and day are three small fields
            d.get_by_role("spinbutton").first.click()
            p.keyboard.type(time.strftime("%Y%m%d"))
            p.keyboard.press("Escape")
            p.wait_for_timeout(300)
            if i == 1:
                p.get_by_role("button", name="Add", exact=True).scroll_into_view_if_needed()
                shot(p, "demo_form")
            p.get_by_role("button", name="Add", exact=True).click()
            settle(p, 700)
            p.get_by_role("tab", name="Today").click()
            settle(p, 400)
            p.evaluate("()=>{const m=document.querySelector('[data-testid=stMain]');m&&m.scrollTo(0,0)}")
            p.wait_for_timeout(400)
            shot(p, f"demo_{i}")
    finally:
        for x in RUN:
            x.terminate()
        shutil.rmtree(PRO / "backup", ignore_errors=True)
        (OUT / "log.json").write_text(json.dumps(LOG, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(LOG, ensure_ascii=False)[:3000])
