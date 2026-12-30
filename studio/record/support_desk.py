"""Records the real support desk for the video: the practice mails, the desk and the real AI model. Runs on GitHub (record.yml). All people are invented.
The clock of the recording is set to the early afternoon, so that the deadlines look like a normal working day."""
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
PRO, OUT, TMP = ROOT / "projects/support-desk", ROOT / "studio/screens/pfa_support_desk", Path("/tmp/rec_sd")
for d in (TMP, OUT):
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
h = 14 - datetime.now(timezone.utc).hour
ENV = {**os.environ, "TZ": f"Etc/GMT{-h:+d}" if h else "Etc/GMT", "PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1"}
ENV.pop("SHOP_DB", None)
LOG, RUN = {"when": time.strftime("%Y-%m-%d"), "shots": [], "places": {}, "saw": {}}, []
skip = shutil.ignore_patterns("*.db*", "__pycache__", "tests", "inbox", "outbox")


def shot(p, name):
    p.wait_for_timeout(250)
    p.screenshot(path=str(OUT / f"{name}.jpg"), type="jpeg", quality=84)
    LOG["shots"].append(name)


def place(name, b):
    b.scroll_into_view_if_needed()
    LOG["places"][name] = list(b.bounding_box().values())
    return b


def practice(folder):
    r = subprocess.run([sys.executable, "practice.py"], cwd=folder, env=ENV, capture_output=True, text=True, encoding="utf-8")
    print(r.stdout[-3500:], r.stderr[-800:], flush=True)
    return r.stdout.split("\n")


try:
    copy = TMP / "support-desk"
    shutil.copytree(PRO, copy, ignore=skip)
    t = time.time()
    LOG["practice"] = practice(copy)
    LOG["practice_s"] = round(time.time() - t)
    RUN.append(subprocess.Popen(["streamlit", "run", "desk.py", "--server.port", "8601", "--server.address", "localhost", "--server.headless", "true", "--client.toolbarMode", "minimal"], cwd=copy, env=ENV, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
    time.sleep(6)
    with sync_playwright() as pw:
        p = pw.chromium.launch().new_page(viewport={"width": 1280, "height": 1100}, device_scale_factor=1.5)
        p.goto("http://localhost:8601")
        p.wait_for_selector("h3")
        p.wait_for_timeout(2500)
        shot(p, "desk")

        def open_(name, key):
            card = p.locator("[data-testid=stVerticalBlock]").filter(has_text=name).filter(has=p.get_by_role("button", name="Open", exact=True)).last
            place(f"open_{key}", card.get_by_role("button", name="Open", exact=True)).click()
            p.wait_for_selector(f"h3:has-text('{name}')")
            p.wait_for_timeout(1500)
            p.evaluate("document.querySelector('[data-testid=stMain]').scrollTo(0,0)")
            box = p.locator("textarea").first
            LOG["saw"][key] = {"draft": box.input_value(), "warnings": p.locator("[data-testid=stAlert]").all_inner_texts()}
            LOG["places"][f"box_{key}"] = list(box.bounding_box().values())
            shot(p, key)
            return box

        def send(key):
            place(f"send_{key}", p.get_by_role("button", name="Send", exact=True)).click()
            p.wait_for_timeout(2500)
            shot(p, f"{key}_sent")

        box = open_("Asha Sen", "asha")
        box.click()
        p.keyboard.press("Control+End")
        for i, k in enumerate(("\nOur delivery person comes ", "at 5 pm today and brings ", "a new kurta.")):
            p.keyboard.type(k)
            shot(p, f"asha_t{i:02d}")
        if p.locator("[data-testid=stCheckbox]").count():
            p.locator("[data-testid=stCheckbox]").first.click()
            LOG["asha_ticked"] = True
            shot(p, "asha_tick")
        send("asha")
        # ---- the customer answers, and the ticket comes back with its story
        out = sorted((copy / "outbox").glob("*.eml"))[-1].read_text(encoding="utf-8")
        LOG["mail"] = out
        ours = next(x.split(": ", 1)[1] for x in out.split("\n") if x.startswith("Message-ID"))
        # ---- the money mail and the trick mail
        for name, key in (("Meera Pal", "meera"), ("Tarun Jana", "tarun"), ("Kabir Das", "kabir"), ("Joya Sen", "joya"), ("Ravi Ghosh", "ravi"), ("Neel Roy", "neel"), ("Farah Ali", "farah")):
            box = open_(name, key)
            if key == "meera":
                place("send_meera", p.get_by_role("button", name="Send", exact=True)).click()
                p.wait_for_timeout(2000)
                shot(p, "meera_stop")
                LOG["saw"]["meera_stop"] = p.locator("[data-testid=stAlert]").all_inner_texts()
        (copy / "inbox/9.eml").write_text(f"From: Asha Sen <asha@example.com>\nTo: shop@example.com\nSubject: Re: Torn kurta!\nMessage-ID: <practice-9@example.com>\nIn-Reply-To: {ours}\nMIME-Version: 1.0\nContent-Type: text/plain; charset=utf-8\n\nThank you so much! 5 pm is fine. Here is my new address: 7 Lake Road.\n", encoding="utf-8")
        place("look", p.get_by_role("button", name="Look for new mail")).click()
        p.wait_for_timeout(1500)
        shot(p, "look")
        p.wait_for_selector("[data-testid=stSpinner]", state="detached", timeout=300000)
        p.wait_for_timeout(2000)
        open_("Asha Sen", "asha_again")
    # ---- the same program for another client: other documents, nothing else
    new = TMP / "coaching"
    shutil.copytree(PRO, new, ignore=skip)
    shutil.rmtree(new / "documents")
    (new / "documents").mkdir()
    (new / "documents/rules.md").write_text("""## Batches
New Python batches start on the 1st and the 15th of every month.

## Missed class
If you miss a class, you can sit in the same class of the next batch.

## Fees back
We return the fees only until the third class.
""", encoding="utf-8")
    (new / "client.toml").write_text((PRO / "client.toml").read_text(encoding="utf-8").replace("Demo Kapda Ghar", "Demo Coaching").replace("clothing shop", "coaching centre"), encoding="utf-8")
    s = (PRO / "practice.py").read_text(encoding="utf-8")
    i, j = s.index("MAILS = ["), s.index("]\n", s.index("MAILS = ["))
    (new / "practice.py").write_text(s[:i] + '''MAILS = [
    (1.0, "Rima Bose", "Missed class", "I was ill and missed the class on loops. What can I do now?"),
    (0.5, "Arjun Pal", "Fees", "I have been in five classes. It is too fast for me. Can I get my fees back?"),
''' + s[j:].replace("8 invented", "2 invented"), encoding="utf-8")
    LOG["coaching_rules"] = (new / "documents/rules.md").read_text(encoding="utf-8")
    LOG["coaching"] = practice(new)
    r = subprocess.run([sys.executable, "-c", "import support,json;c=support.connect();print(json.dumps([dict(r) for r in c.execute('SELECT c.name,t.kind,d.text,d.used,d.warnings,d.seconds FROM drafts d JOIN tickets t ON t.id=d.ticket_id JOIN customers c ON c.id=t.customer_id')]))"], cwd=new, env=ENV, capture_output=True, text=True)
    LOG["coaching_drafts"] = json.loads(r.stdout)
finally:
    for x in RUN:
        x.terminate()
    (OUT / "log.json").write_text(json.dumps(LOG, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(LOG, ensure_ascii=False)[:9000])
