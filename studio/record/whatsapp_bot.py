"""Records the real WhatsApp desk for the video: the practice chat, the real server with signed messages, the desk and the real AI model.
Only the last step to Meta is replaced: the answer is written into a list and not sent. Runs on GitHub (record.yml). All people are invented."""
import hashlib
import hmac
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import requests
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
PRO, OUT, TMP = ROOT / "projects/whatsapp-desk", ROOT / "studio/screens/pfa_whatsapp_bot", Path("/tmp/rec_wa")
AI = "--no-ai" not in sys.argv
for d in (TMP, OUT):
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
LOG, RUN = {"when": time.strftime("%Y-%m-%d"), "shots": [], "places": {}}, []
ENV = {**os.environ, "SHOP_DB": str(TMP / "shop.db"), "PYTHONIOENCODING": "utf-8", **{k: "record-only" for k in ("WA_TOKEN", "WA_PHONE_ID", "WA_APP_SECRET", "WA_VERIFY")}}
META = '''"""Only for the recording: writes down what would go to Meta."""
import json
import time
NEEDED = ()
missing = lambda: []
def send(to, words):
    with open(%r, "a", encoding="utf-8") as f:
        f.write(json.dumps([time.time(), to, words], ensure_ascii=False) + "\\n")
    return f"wamid.out{time.time_ns()}"
''' % str(TMP / "out.jsonl")


def ask(user, name, text, id=None, secret="record-only"):
    m = {"id": id or f"wamid.{time.time_ns()}", "from": user, "from_user_id": "IN." + user, "timestamp": str(int(time.time())), "type": "text", "text": {"body": text}}
    v = {"messaging_product": "whatsapp", "contacts": [{"profile": {"name": name}, "wa_id": user, "user_id": "IN." + user}], "messages": [m]}
    body = json.dumps({"object": "whatsapp_business_account", "entry": [{"id": "1", "changes": [{"field": "messages", "value": v}]}]}, ensure_ascii=False).encode()
    sign = "sha256=" + hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    return requests.post("http://localhost:8600/webhook", data=body, headers={"X-Hub-Signature-256": sign}, timeout=30).status_code


sent = lambda: [json.loads(x) for x in (TMP / "out.jsonl").read_text(encoding="utf-8").splitlines()] if (TMP / "out.jsonl").exists() else []


def wait_sent(n, limit=90):
    t = time.time()
    while len(sent()) < n and time.time() - t < limit:
        time.sleep(.2)
    return round(time.time() - t, 1)


def settle(p, ms=700):
    p.wait_for_timeout(300)
    p.wait_for_timeout(ms)


def shot(p, name):
    p.screenshot(path=str(OUT / f"{name}.jpg"), type="jpeg", quality=82)
    LOG["shots"].append(name)


def talk_in(folder, lines, db):
    """The practice chat, exactly as a viewer sees it."""
    db.mkdir(parents=True, exist_ok=True)
    r = subprocess.run([sys.executable, "practice.py"], cwd=folder, env={**os.environ, "SHOP_DB": str(db / "shop.db"), "PYTHONIOENCODING": "utf-8"}, input="\n".join(lines) + "\n\n", capture_output=True, text=True, encoding="utf-8")
    print(r.stdout[-1500:], r.stderr[-500:])
    parts = r.stdout.split("you> ")
    return [[q, parts[i + 1].strip("\n").split("\n")] for i, q in enumerate(lines)]


try:
    LINES = ["Hello", "Sunday ko khula hai?", "UPI chalega?", "cotton kurta kitne ka hai?", "mera kurta phata hua nikla"]
    LOG["practice"] = talk_in(PRO, LINES, TMP / "p1")
    # ---- the same program for another client: other answers, nothing else
    new = TMP / "coaching"
    shutil.copytree(PRO, new, ignore=shutil.ignore_patterns("*.db*", "__pycache__", "tests"))
    (new / "client.toml").write_text('shop = "Demo Coaching"\nkind = "coaching centre"\n', encoding="utf-8")
    (new / "answers.md").write_text("""## Batches
New Python batches start on the 1st and the 15th of every month.

## Fees
Please visit us for the fees of each course. The first class is free.

## Address
Demo Coaching, Main Road, first floor.
""", encoding="utf-8")
    LOG["coaching_file"] = (new / "answers.md").read_text(encoding="utf-8")
    LOG["coaching"] = talk_in(new, ["naya batch kab se hai?", "address bhejiye", "fees kam ho sakti hai?"], TMP / "p2")
    # ---- the real server
    copy = TMP / "copy"
    shutil.copytree(PRO, copy, ignore=shutil.ignore_patterns("*.db*", "__pycache__", "tests"))
    (copy / "meta.py").write_text(META, encoding="utf-8")
    RUN.append(subprocess.Popen(["uvicorn", "server:app", "--port", "8600", "--no-access-log", "--log-level", "error"], cwd=copy, env=ENV))
    RUN.append(subprocess.Popen(["streamlit", "run", "desk.py", "--server.port", "8601", "--server.address", "localhost", "--server.headless", "true"], cwd=copy, env=ENV, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
    time.sleep(6)
    LOG["wrong_signature"] = ask("919000000009", "Stranger", "hi", secret="guess")
    with sync_playwright() as pw:
        p = pw.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]).new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1.5)
        p.goto("http://localhost:8601")
        p.wait_for_selector("h1")
        settle(p, 1500)
        shot(p, "desk_empty")
        LOG["codes"] = [ask("919000000002", "Ravi Das", "UPI chalega?", id="wamid.same") for _ in range(3)]
        LOG["answer_s"] = wait_sent(1)
        time.sleep(3)
        LOG["answers_for_three_copies"] = len(sent())
        ask("919000000003", "Meera Pal", "Sunday ko khula hai?")
        wait_sent(2)
        settle(p, 6500)
        shot(p, "desk_two")
        ask("919000000001", "Asha Sen", "कल वाला कुर्ता फटा हुआ है")
        wait_sent(3)
        for i in range(8):                                     # the bell comes within 5 seconds
            p.wait_for_timeout(900)
            if p.locator("[data-testid=stToast]").count():
                break
        LOG["toast"] = p.locator("[data-testid=stToast]").count()
        p.wait_for_timeout(500)
        shot(p, "desk_bell")
        b = p.get_by_role("button", name="Open").first
        LOG["places"]["open"] = list(b.bounding_box().values())
        b.click()
        settle(p, 1500)
        shot(p, "desk_asha")
        box = p.get_by_label("Your answer")
        box.scroll_into_view_if_needed()
        box.click()
        for i, k in enumerate(("Sorry Asha ji! ", "Kal dukaan le aaiye, ", "hum badal denge.")):
            p.keyboard.type(k)
            p.wait_for_timeout(100)
            shot(p, f"desk_t{i:02d}")
        b = p.get_by_role("button", name="Send")
        LOG["places"]["send"] = list(b.bounding_box().values())
        b.click()
        wait_sent(4)
        settle(p, 6000)
        shot(p, "desk_sent")
        ask("919000000001", "Asha Sen", "UPI chalega?")          # a person talks: the bot is quiet
        time.sleep(4)
        LOG["quiet"] = len(sent()) == 4
        b = p.get_by_role("button", name="Finished: the bot may answer again")
        b.scroll_into_view_if_needed()
        LOG["places"]["finished"] = list(b.bounding_box().values())
        shot(p, "desk_finished")
        b.click()
        settle(p, 1500)
        shot(p, "desk_free")
    LOG["sent"] = [x[1:] for x in sent()]
finally:
    for x in RUN:
        x.terminate()
    (OUT / "log.json").write_text(json.dumps(LOG, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(LOG, ensure_ascii=False)[:5000])
