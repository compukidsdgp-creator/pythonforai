"""Records the real invoice desk for the video: order, invoice, PDF, email, payments, receipt, another state, a wrong GST number, a shop without GST. Runs on GitHub (record.yml). All people and numbers are invented."""
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
PRO, OUT, TMP = ROOT / "projects/invoice-desk", ROOT / "studio/screens/pfa_gst_invoice", Path("/tmp/rec_iv")
for d in (TMP, OUT):
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
ENV = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1"}
ENV.pop("SHOP_DB", None)
LOG, RUN = {"when": time.strftime("%Y-%m-%d"), "shots": [], "places": {}, "saw": {}, "sizes": {}}, []
skip = shutil.ignore_patterns("*.db*", "__pycache__", "tests", "outbox")


def run(folder, *a):
    r = subprocess.run([sys.executable, *a], cwd=folder, env=ENV, capture_output=True, text=True, encoding="utf-8")
    print(r.stdout[-2500:], r.stderr[-900:], flush=True)
    r.check_returncode()
    return r.stdout.rstrip().split("\n")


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


def desk(folder, port):
    RUN.append(subprocess.Popen(["streamlit", "run", "desk.py", "--server.port", str(port), "--server.address", "localhost", "--server.headless", "true", "--client.toolbarMode", "minimal"], cwd=folder, env=ENV, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
    time.sleep(6)


PICTURE = """
import sys, invoice, pdf, pypdfium2
c = invoice.connect(); d = invoice.get(c, int(sys.argv[1]))
b = pdf.make(d) if len(sys.argv) < 4 else pdf.receipt(d, d['payments'][int(sys.argv[3])])
pypdfium2.PdfDocument(b)[0].render(scale=2.2).to_pil().convert('RGB').save(sys.argv[2], quality=90)
"""

try:
    copy = TMP / "invoice-desk"
    shutil.copytree(PRO, copy, ignore=skip)
    LOG["practice"] = run(copy, "practice.py")
    desk(copy, 8601)
    with sync_playwright() as pw:
        web = pw.chromium.launch()
        p = web.new_page(viewport={"width": 1280, "height": 900}, device_scale_factor=1.5)
        p.goto("http://localhost:8601")
        p.wait_for_selector("h3")
        quiet(p)
        shot(p, "orders")
        btn = lambda name, exact=False: p.get_by_role("button", name=name, exact=exact)
        texts = lambda: [x for x in p.locator("[data-testid=stMarkdown]").all_inner_texts() if "₹" in x]
        go = lambda page: (place(f"tab_{page}", p.locator("[data-testid=stButtonGroup] button", has_text=page)).click(), quiet(p))

        # ---- Joya: from the order to the paid invoice
        place("open_joya", btn("Joya Sen")).click()
        quiet(p)
        LOG["saw"]["joya"] = texts()
        shot(p, "joya")
        place("make", btn("Make the tax invoice")).click()
        quiet(p)
        shot(p, "joya_made")
        go("Invoices")
        shot(p, "joya_invoice")
        place("mail", btn("Send by email")).click()
        quiet(p)
        shot(p, "joya_sent")

        def money(amount, how, ref, name):
            p.get_by_label("Money came in: rupees").fill(amount)
            if how != "UPI":
                p.get_by_role("combobox", name="How").click()
                p.get_by_role("option", name=how).click()
            p.get_by_label("Reference").fill(ref)
            p.wait_for_timeout(300)
            shot(p, name + "_typed")
            place(name, btn("Write it down")).click()
            quiet(p)
            shot(p, name)
            LOG["saw"][name] = texts()

        money("13230", "UPI", "4471", "half")
        money("13230", "Cash", "", "paid")

        # ---- Kabir: another state, and one wrong character
        go("Orders")
        place("open_kabir", btn("Kabir Das")).click()
        quiet(p)
        shot(p, "kabir_home")
        LOG["saw"]["kabir_home"] = texts()
        p.get_by_role("combobox", name="State where the goods go").click()
        p.wait_for_timeout(300)
        p.keyboard.type("Jhark")
        p.wait_for_timeout(400)
        p.keyboard.press("Enter")
        quiet(p)
        shot(p, "kabir_state")
        LOG["saw"]["kabir_state"] = texts()
        p.get_by_label("Address of the customer").fill("Kabir Sports, 5 Test Street, Ranchi 000000")
        p.keyboard.press("Enter")
        quiet(p)
        box = p.get_by_label("GST number of the customer")
        box.fill("20BBBBB0009B1Z7")
        p.keyboard.press("Enter")
        quiet(p)
        place("gst", box)
        LOG["saw"]["kabir_wrong"] = p.locator("[data-testid=stAlert]").all_inner_texts()
        shot(p, "kabir_wrong")
        LOG["saw"]["closed"] = btn("Make the tax invoice").is_disabled()
        box.fill("20BBBBB0000B1Z7")
        p.keyboard.press("Enter")
        quiet(p)
        shot(p, "kabir_right")
        place("make2", btn("Make the tax invoice")).click()
        quiet(p)

        # ---- Ravi: the two paise
        place("open_ravi", btn("Ravi Ghosh")).click()
        quiet(p)
        LOG["saw"]["ravi"] = texts()
        shot(p, "ravi")

        # ---- Meera: a mistake, cancelled, never deleted
        place("open_meera", btn("Meera Pal")).click()
        quiet(p)
        btn("Make the tax invoice").click()
        quiet(p)
        go("Invoices")
        p.locator("button", has_text="· Meera").first.click()
        quiet(p)
        place("cancel", btn("Cancel it")).click()
        p.wait_for_timeout(700)
        p.get_by_label("Why?").fill("Wrong state chosen")
        p.keyboard.press("Enter")
        quiet(p)
        shot(p, "cancel_why")
        place("cancel_yes", btn("Cancel this invoice")).click()
        quiet(p)
        shot(p, "cancelled")
        go("Orders")
        place("open_ravi2", btn("Ravi Ghosh")).click()
        quiet(p)
        btn("Make the tax invoice").click()
        quiet(p)
        go("Invoices")
        shot(p, "list")
        LOG["saw"]["list"] = [x.strip() for x in p.locator("button", has_text="INV/").all_inner_texts()]
        for name, a in (("pdf_joya", ["1"]), ("pdf_kabir", ["2"]), ("receipt", ["1"])):
            run(copy, "-c", PICTURE, *a, str(OUT / f"{name}.jpg"), *(["0"] if name == "receipt" else []))
        LOG["csv"] = run(copy, "-c", "import invoice as i; c = i.connect(); print(i.month_csv(c, c.execute('SELECT substr(day, 1, 7) FROM invoices').fetchone()[0]).lstrip(chr(65279)))")
        LOG["outbox"] = sorted(f.name for f in (copy / "outbox").iterdir())
        LOG["mail"] = (copy / "outbox" / LOG["outbox"][0]).read_text(encoding="utf-8").split("Content-Type: application/pdf")[0]

        # ---- five clicks at the same moment
        LOG["five_clicks"] = run(copy, "-c", """
import threading, invoice as i, shop
c = i.connect()
with c:
    w = shop.customer(c, 'Test', None, 'test@example.com')
    o = c.execute("INSERT INTO orders (number, customer_id, needed_by, delivery, discount, total, created) VALUES ('O-TEST', ?, '', 0, 0, 54000, ?)", (w, shop.now())).lastrowid
    c.execute("INSERT INTO order_items (order_id, product, detail, qty, price, amount) VALUES (?, 'Dupatta', '', 3, 18000, 54000)", (o,))
out = []
def click():
    k = i.connect(); n, new = i.make(k, o, 'West Bengal'); out.append((k.execute('SELECT number FROM invoices WHERE id = ?', (n,)).fetchone()[0], new)); k.close()
t = [threading.Thread(target=click) for _ in range(5)]; [x.start() for x in t]; [x.join() for x in t]
for n, new in sorted(out, key=lambda x: not x[1]): print(n, 'new invoice' if new else 'the same invoice')
""")
        LOG["paisa"] = run(PRO, "tests/paisa_run.py")

        # ---- the same program for a shop without a GST number: three lines in client.toml
        new = TMP / "tailor"
        shutil.copytree(PRO, new, ignore=skip)
        s = (PRO / "client.toml").read_text(encoding="utf-8")
        for a, b in (('shop = "Demo Kapda Ghar"', 'shop = "Demo Tailor"'), ('gst = "regular"', 'gst = "no"'), ("Team Demo Kapda Ghar", "Demo Tailor")):
            assert s.count(a) == 1, a
            s = s.replace(a, b)
        (new / "client.toml").write_text(s, encoding="utf-8")
        run(new, "practice.py")
        desk(new, 8602)
        p.goto("http://localhost:8602")
        p.wait_for_selector("h3")
        quiet(p)
        btn("Meera Pal").click()
        quiet(p)
        shot(p, "tailor")
        LOG["saw"]["tailor"] = texts()
        btn("Make the bill").click()
        quiet(p)
        run(new, "-c", PICTURE, "1", str(OUT / "pdf_tailor.jpg"))
finally:
    for x in RUN:
        x.terminate()
    from PIL import Image
    for f in OUT.glob("*.jpg"):
        if f.stem not in LOG["shots"]:
            LOG["sizes"][f.stem] = Image.open(f).size
    (OUT / "log.json").write_text(json.dumps(LOG, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(LOG["saw"], ensure_ascii=False, indent=0), LOG["sizes"], LOG["places"])
