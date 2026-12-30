"""Records the real quotation desk for the video: the practice requests, the desk, the PDF, the order and the real AI model. Runs on GitHub (record.yml). All people are invented."""
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
PRO, OUT, TMP = ROOT / "projects/quotation-desk", ROOT / "studio/screens/pfa_quotation", Path("/tmp/rec_qd")
for d in (TMP, OUT):
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
h = 14 - datetime.now(timezone.utc).hour
ENV = {**os.environ, "TZ": f"Etc/GMT{-h:+d}" if h else "Etc/GMT", "PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1"}
ENV.pop("SHOP_DB", None)
LOG, RUN = {"when": time.strftime("%Y-%m-%d"), "shots": [], "places": {}, "saw": {}}, []
skip = shutil.ignore_patterns("*.db*", "__pycache__", "tests", "outbox")


def practice(folder):
    r = subprocess.run([sys.executable, "practice.py"], cwd=folder, env=ENV, capture_output=True, text=True, encoding="utf-8")
    print(r.stdout[-3500:], r.stderr[-800:], flush=True)
    return r.stdout.split("\n")


def shot(p, name):
    p.wait_for_timeout(300)
    p.screenshot(path=str(OUT / f"{name}.jpg"), type="jpeg", quality=84)
    LOG["shots"].append(name)


def place(name, b):
    b.scroll_into_view_if_needed()
    LOG["places"][name] = list(b.bounding_box().values())
    return b


def quiet(p):
    p.wait_for_timeout(600)
    p.wait_for_function("!document.querySelector('[data-testid=stStatusWidget]')", timeout=60000)
    p.wait_for_timeout(900)


try:
    copy = TMP / "quotation-desk"
    shutil.copytree(PRO, copy, ignore=skip)
    t = time.time()
    LOG["practice"] = practice(copy)
    LOG["practice_s"] = round(time.time() - t)
    joya = "\n".join(LOG["practice"]).split("Joya Sen")[1].split("Kabir Das")[0]
    if "!" in joya:                                            # the AI can answer differently on another machine; the video shows the way without a warning
        sys.exit("Joya has a warning today, start again:" + joya)
    RUN.append(subprocess.Popen(["streamlit", "run", "desk.py", "--server.port", "8601", "--server.address", "localhost", "--server.headless", "true", "--client.toolbarMode", "minimal"], cwd=copy, env=ENV, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
    time.sleep(6)
    with sync_playwright() as pw:
        p = pw.chromium.launch().new_page(viewport={"width": 1280, "height": 900}, device_scale_factor=1.5)
        p.goto("http://localhost:8601")
        p.wait_for_selector("h3")
        quiet(p)
        shot(p, "drafts")
        btn = lambda name, exact=True: p.get_by_role("button", name=name, exact=exact)
        for name in ("Lata Mondal", "Ravi Ghosh", "Kabir Das", "Meera Pal", "Joya Sen"):
            key = name.split()[0].lower()
            place(f"open_{key}", btn(name, False)).click()
            quiet(p)
            LOG["saw"][key] = {"warnings": p.locator("[data-testid=stAlert]").all_inner_texts(), "total": p.locator("strong", has_text="Total").first.inner_text()}
            shot(p, key)
            if key == "lata" and "10 ×" in " ".join(LOG["saw"][key]["warnings"]):       # a person repairs the table: 10 becomes 35
                p.mouse.move(700, 700)
                p.mouse.wheel(0, 900)
                p.wait_for_timeout(500)
                LOG["saw"]["send_closed"] = place("send_closed", btn("Send to the customer")).is_disabled()
                shot(p, "lata_closed")
                p.mouse.wheel(0, -2000)
                p.wait_for_timeout(500)
                box = p.locator("[data-testid=stDataFrame]").bounding_box()
                LOG["places"]["cell"] = [box["x"] + box["width"] - 130, box["y"] + 70, 120, 35]
                p.mouse.move(box["x"] + box["width"] - 60, box["y"] + 88)
                p.wait_for_timeout(300)
                p.mouse.down()                                 # a slow click: the table is a drawing and needs a moment
                p.wait_for_timeout(80)
                p.mouse.up()
                p.wait_for_timeout(400)
                p.keyboard.press("Enter")                      # opens the cell
                p.wait_for_timeout(400)
                p.keyboard.press("Control+A")
                p.keyboard.type("35")
                shot(p, "lata_typing")
                p.keyboard.press("Enter")
                quiet(p)
                shot(p, "lata_35")
                p.mouse.wheel(0, 900)
                p.wait_for_timeout(500)
                tick = place("tick", p.locator("[data-testid=stCheckbox] label"))
                tick.click()
                quiet(p)
                p.mouse.wheel(0, 900)
                p.wait_for_timeout(300)
                LOG["saw"]["lata_after"] = [p.locator("strong", has_text="Total").first.inner_text(), btn("Send to the customer").is_enabled()]
                place("send_open", btn("Send to the customer"))
                assert LOG["saw"]["lata_after"] == ["Total ₹21,750", True], LOG["saw"]["lata_after"]      # 75 shirts at 290
                shot(p, "lata_open")
                p.mouse.wheel(0, -2000)
                p.wait_for_timeout(300)
        place("show_pdf", btn("Show the PDF")).click()
        quiet(p)
        p.wait_for_selector("[data-testid=stImage] img")
        img = p.locator("[data-testid=stImage] img").first
        img.scroll_into_view_if_needed()
        p.wait_for_timeout(700)
        img.screenshot(path=str(OUT / "pdf_page.jpg"), type="jpeg", quality=90)
        LOG["pdf_size"] = [round(img.bounding_box()["width"]), round(img.bounding_box()["height"])]
        shot(p, "joya_pdf")
        place("send", btn("Send to the customer")).click()
        quiet(p)
        shot(p, "joya_sent")
        LOG["outbox"] = sorted(f.name for f in (copy / "outbox").iterdir())
        LOG["mail"] = (copy / "outbox" / next(n for n in LOG["outbox"] if n.endswith(".eml"))).read_text(encoding="utf-8").split("Content-Type: application/pdf")[0]

        def go(page):
            place(f"tab_{page}", p.locator("[data-testid=stButtonGroup] button", has_text=page)).click()
            quiet(p)

        go("Sent")
        shot(p, "sent")
        # ---- the price list changes, the sent quotation does not
        f = copy / "prices.csv"
        f.write_text(f.read_text(encoding="utf-8").replace("Cotton kurta,50,420", "Cotton kurta,50,460"), encoding="utf-8")
        p.reload()
        p.wait_for_selector("h3")
        quiet(p)
        go("Sent")
        shot(p, "sent_after_new_price")
        LOG["saw"]["after_new_price"] = p.locator("[data-testid=stMarkdown]", has_text="Joya").first.inner_text()
        place("yes", btn("Yes from the customer → order")).click()
        quiet(p)
        shot(p, "ordered")
        # two more orders, made with the same functions as the buttons, so that the list is a list
        subprocess.run([sys.executable, "-c", """
import pdf, quote
c = quote.connect()
for name, steps in (('Kabir Das', ['in work']), ('Meera Pal', [])):
    q = c.execute("SELECT q.id FROM quotations q JOIN customers c ON c.id = q.customer_id WHERE c.name = ?", (name,)).fetchone()[0]
    assert quote.send(c, q, pdf.make) == ''
    o, _ = quote.accept(c, q, 'on the phone')
    [quote.step(c, o, s) for s in steps]
"""], cwd=copy, env=ENV, check=True)
        go("Orders")
        shot(p, "orders_new")
        for to in ("in work", "ready", "delivered"):
            place(f"to_{to.replace(' ', '_')}", p.locator("[data-testid=stVerticalBlock]").filter(has_text="Joya Sen").filter(has=btn(f"→ {to}")).last.get_by_role("button", name=f"→ {to}")).click()
            quiet(p)
            shot(p, f"orders_{to.replace(' ', '_')}")
        LOG["saw"]["orders"] = p.locator("[data-testid=stMain]").inner_text()
    # ---- two clicks at the same moment, on a new quotation
    r = subprocess.run([sys.executable, "-c", """
import threading, quote
c = quote.connect(); q = quote.draft(c, 'Test', 'test@example.com', None, 'x', [{'product': 'Dupatta', 'detail': '', 'qty': 3}]); quote.send(c, q, lambda d: b'%PDF')
out = []
def click():
    k = quote.connect(); o, new = quote.accept(k, q, 'x'); out.append((k.execute('SELECT number FROM orders WHERE id = ?', (o,)).fetchone()[0], new)); k.close()
t = [threading.Thread(target=click) for _ in range(5)]; [x.start() for x in t]; [x.join() for x in t]
for n, new in sorted(out, key=lambda x: not x[1]): print('click:', n, 'new order' if new else 'the same order')
"""], cwd=copy, env=ENV, capture_output=True, text=True)
    LOG["five_clicks"] = r.stdout.strip().split("\n")
    print(r.stdout, r.stderr[-500:])
    # ---- the same program for another client: other prices, nothing else
    new = TMP / "print-shop"
    shutil.copytree(PRO, new, ignore=skip)
    (new / "prices.csv").write_text("product,from,price\nVisiting cards,1,3\nVisiting cards,500,1.80\nPoster A3,1,60\nPoster A3,20,45\n", encoding="utf-8")
    (new / "client.toml").write_text((PRO / "client.toml").read_text(encoding="utf-8").replace("Demo Kapda Ghar", "Demo Print Shop").replace("clothing shop", "print shop").replace("Colours can look a little different on a screen.", "We print after you have seen a sample.").replace('"logo", "print", "embroider", "stitch", "urgent"', '"design", "lamination", "urgent"').replace('"S", "M", "L", "XL", "XXL", "small", "medium", "large", "red", "blue", "green", "black", "white", "yellow", "pink", "grey", "maroon"', '"A3", "A4", "thick", "glossy"'), encoding="utf-8")
    s = (PRO / "practice.py").read_text(encoding="utf-8")
    i, j = s.index("REQUESTS = ["), s.index("]\n", s.index("REQUESTS = ["))
    (new / "practice.py").write_text(s[:i] + 'REQUESTS = [\n    ("Rima Bose", "Hello, I need 500 visiting cards on thick paper and 25 posters in A3 before Monday."),\n' + s[j:].replace("5 invented requests", "1 invented request"), encoding="utf-8")
    LOG["print_prices"] = (new / "prices.csv").read_text(encoding="utf-8")
    assert "lamination" in (new / "client.toml").read_text(encoding="utf-8") and "glossy" in (new / "client.toml").read_text(encoding="utf-8")
    LOG["print"] = practice(new)
finally:
    for x in RUN:
        x.terminate()
    (OUT / "log.json").write_text(json.dumps(LOG, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(LOG, ensure_ascii=False)[:6000])
