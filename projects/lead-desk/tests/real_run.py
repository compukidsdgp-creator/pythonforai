"""The real run of the video. 1: the real AI model sorts 30 enquiries. 2: a real browser fills in the form, a mail server on the same computer notes when the reply arrives.
Needs Ollama, playwright with chromium, aiosmtpd."""
import json, os, subprocess, sys, time, urllib.request
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R)); os.chdir(R)
import leads, practice
from aiosmtpd.controller import Controller
from playwright.sync_api import sync_playwright
real = leads.requests.post
def cpu(*a, json, **k): json["options"]["num_gpu"] = 0; return real(*a, json=json, **k)
leads.requests.post = cpu
out = {"model": leads.MODEL, "day": time.strftime("%Y-%m-%d"), "sorted": [], "replies": []}
leads.think("hello")                                             # load the model once
for text, source, ours in practice.LEADS:
    t = time.time(); heat, why = leads.think(text); out["sorted"].append({"text": text, "ours": ours, "ai": heat, "why": why, "s": round(time.time() - t, 1)}); print("SORT", "OK " if heat == ours else "BAD", json.dumps(out["sorted"][-1], ensure_ascii=False), flush=True)
print("RIGHT", sum(x["ai"] == x["ours"] for x in out["sorted"]), "of", len(out["sorted"]))
got = []
class Box:
    async def handle_DATA(self, server, session, envelope): got.append((time.time(), envelope.rcpt_tos[0], envelope.content.decode())); return "250 OK"
c = Controller(Box(), hostname="127.0.0.1", port=8925); c.start()
(R / "secrets.toml").write_text('[mail]\naddress = "shop@example.com"\nserver = "127.0.0.1"\nport = 8925\ntls = false\n')
ASK = "5 cotton kurta chahiye, 20 February ko shaadi hai"
with sync_playwright() as p:
    b = p.chromium.launch()
    for order, file in (("reply first", "form.py"), ("AI first", "tests/ai_first.py")):
        for k in range(3):
            db = R / f"tests/_{order[:2]}{k}.db"; db.unlink(missing_ok=True); port = 8600 + len(out["replies"])
            s = subprocess.Popen([sys.executable, "-m", "streamlit", "run", file, "--server.port", str(port), "--server.headless", "true", "--browser.gatherUsageStats", "false"], env={**os.environ, "SHOP_DB": str(db), "PYTHONPATH": str(R)}, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
            for _ in range(60):
                try: urllib.request.urlopen(f"http://127.0.0.1:{port}/_stcore/health"); break
                except OSError: time.sleep(.5)
            g = b.new_page(); g.goto(f"http://127.0.0.1:{port}/?from=instagram"); g.get_by_label("Your name").fill("Asha Sen"); g.get_by_label("Mobile number").fill("9000000001"); g.get_by_label("Email (for an instant reply)").fill(f"asha{k}@example.com"); g.get_by_label("What do you need?").fill(ASK)
            g.get_by_text(leads.PERMISSION).click(); time.sleep(1); got.clear(); t = time.time(); g.get_by_role("button", name="Send").dblclick() if k == 2 else g.get_by_role("button", name="Send").click()
            g.get_by_text("We have your enquiry").first.wait_for(timeout=180000); seen = time.time() - t; time.sleep(3); con = leads.connect(db); n = len(con.execute("SELECT id FROM enquiries").fetchall()); src = con.execute("SELECT source FROM enquiries").fetchone()[0]
            out["replies"].append({"order": order, "mail_s": round(got[0][0] - t, 2), "page_s": round(seen, 2), "mails": len(got), "enquiries": n, "source": src, "double": k == 2}); print("REPLY", json.dumps(out["replies"][-1]), flush=True)
            for _ in range(90):
                if order == "AI first" or leads.board(con)[0]["heat"] != "new": break
                time.sleep(1)
            print("  heat", leads.board(con)[0]["heat"], "after", round(time.time() - t, 1), "s", flush=True); con.close(); g.close(); s.terminate(); s.wait(); 
print(got[0][2]); c.stop(); (R / "secrets.toml").unlink(); [f.unlink() for f in R.glob("tests/_*.db*")]
(R / "tests/real_run.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
