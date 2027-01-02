"""Is your customer diary right?   python check_me.py
It fills in your own page with invented people and looks into the database. Your diary.db is not touched."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = ["Your page opens", "It saves a customer with the next step and the day", "Today's list shows who is due, and nobody else", "It refuses an order without a day", "Who was lost before comes back on the list", "One click moves a customer two days on", "CHALLENGE: a button for Sold, and he leaves the list"]
STAGE = r'''
import json, re, sqlite3
from datetime import date, timedelta
from pathlib import Path
from streamlit.testing.v1 import AppTest
TODAY, out = date.today(), {}
def problem(at):
    if not at.exception: return ""
    e = at.exception[0]; line = re.findall(r'my_diary\.py", line (\d+)', "\n".join(e.stack_trace or []) + str(e.message))
    words = "Two buttons are the same. Give each one its own number: key=rowid" if "multiple" in e.message and "button" in e.message else e.message.strip().splitlines()[0]
    return words[:160] + (f"  (line {line[-1]})" if line else "")
def rows():
    try: return [list(r) for r in sqlite3.connect("diary.db").execute("SELECT * FROM orders")]
    except sqlite3.OperationalError: return []
def text(at): return "\n".join(str(e.value) for e in at.main if e.type == "markdown")
def start(): return AppTest.from_file("my_diary.py", default_timeout=20).run()
def field(at, word): return next((t for t in at.text_input if word in t.label.lower()), None)
def fill(name, what, step, day):
    at = start()
    if at.exception: return dict(bad=problem(at))
    if len(at.text_input) < 2 or not at.button: return dict(bad="The page needs st.text_input and st.button")
    for w, v in (("name", name), ("want", what), ("step", step)):
        f = field(at, w) or (at.text_input[("name", "want", "step").index(w)] if len(at.text_input) > ("name", "want", "step").index(w) else None)
        if f is not None: f.set_value(v)
    if at.date_input and day: at.date_input[0].set_value(day)
    next((b for b in at.button if b.label == "Save"), at.button[0]).click().run()
    return dict(bad=problem(at), rows=rows(), error=[e.value for e in at.error], text=text(at))
out["due"] = fill("Ravi", "3 sarees", "send photos", TODAY - timedelta(1))
if not out["due"]["bad"] and out["due"]["rows"] and len(out["due"]["rows"][0]) == 4:
    out["later"], out["none"] = fill("Tara", "lehenga", "book a visit", TODAY + timedelta(3)), fill("Neha", "sherwani", "", None)
    out["half"] = fill("Neha", "sherwani", "call", None)
    db = sqlite3.connect("diary.db"); db.execute("DELETE FROM orders WHERE name = 'Neha'"); db.execute("INSERT INTO orders VALUES ('Lost', 'order', NULL, NULL)"); db.execute("INSERT INTO orders VALUES ('Mona', 'scarf', 'call', ?)", (str(TODAY),)); db.commit()
    at = start(); out["list"] = dict(bad=problem(at), text=text(at))
    if not at.exception:
        for kind, who in (("again", "Ravi"), ("sold", "Mona")):
            at = start(); seen, hit = None, None
            for e in at.main:
                if e.type == "markdown": seen = str(e.value)
                elif e.type == "button" and seen and who in seen and kind in e.label.lower(): hit = e; break
            if hit is not None:
                hit.click().run(); out[kind] = dict(bad=problem(at), text=text(at), rows=rows(), soon=str(TODAY + timedelta(2)))
print("RESULT" + json.dumps(out))
'''


def live(here):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        tmp = Path(tmp)
        (tmp / "my_diary.py").write_text((here / "my_diary.py").read_text(encoding="utf-8-sig"), encoding="utf-8")
        (tmp / "stage.py").write_text(STAGE, encoding="utf-8")
        p = subprocess.run([sys.executable, "-X", "utf8", "stage.py"], cwd=tmp, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180)
    line = [x for x in p.stdout.splitlines() if x.startswith("RESULT")]
    return json.loads(line[0][6:]) if line else {"due": {"bad": (p.stderr.strip().splitlines() or ["It stopped"])[-1][:200]}}


def results(here=HERE):
    """[(what, right?, hint)]"""
    here, first = Path(here), "First repair the line above"
    later = lambda hint: [(n, False, hint if i == 0 else first) for i, n in enumerate(NAMES)]
    if not (here / "my_diary.py").exists():
        return later("The file my_diary.py is not in this folder. Is it saved?")
    try:
        compile((here / "my_diary.py").read_text(encoding="utf-8-sig"), "my_diary.py", "exec")
    except SyntaxError as e:
        return later(f"line {e.lineno}: {type(e).__name__}: {e.msg}")
    r = live(here)
    due = r["due"]
    if due["bad"]:
        return later(due["bad"])
    row = due["rows"][0] if due["rows"] else []
    saved = len(row) == 4 and row[:3] == ["Ravi", "3 sarees", "send photos"] and bool(row[3])
    get = lambda k: r.get(k, {})
    on = get("list").get("text", "")
    listed = saved and not get("list")["bad"] and "Ravi" in on and "Mona" in on and "Tara" not in on
    refused = saved and all(not any(x[0] == "Neha" for x in get(k).get("rows", [["Neha"]])) and bool(get(k).get("error")) for k in ("none", "half"))
    again, sold = get("again"), get("sold")
    moved = listed and bool(again) and not again["bad"] and "Ravi" not in again["text"] and [x[3] for x in again["rows"] if x[0] == "Ravi"] == [again["soon"]] and sum(x[3] == again["soon"] for x in again["rows"]) == 1
    gone = listed and bool(sold) and not sold["bad"] and "Mona" not in sold["text"] and any(x[0] == "Mona" for x in sold["rows"])
    return [
        (NAMES[0], True, ""),
        (NAMES[1], saved, "Is the INSERT there (step 2), and db.commit() below it? Without them nothing stays" if not row else "INSERT INTO orders VALUES (?, ?, ?, ?) with name, what, step and the day"),
        (NAMES[2], listed, get("list").get("bad") or "TODAY = \"... day <= date('now', 'localtime')\" and the loop below it"),
        (NAMES[3], refused, "if step and day: save. else: st.error(...)"),
        (NAMES[4], listed and "Lost" in on, "An order without a day is never <= today. TODAY needs: day IS NULL OR ..."),
        (NAMES[5], moved, again.get("bad") or "st.button(\"Again in 2 days\", key=rowid), then UPDATE orders SET day = ... WHERE rowid = ?, commit and st.rerun()"),
        (NAMES[6], gone, "A second button with its own key. He leaves the list of today, but he stays in the diary"),
    ]


def main(here=HERE):
    print("\n  Checking your diary. Please wait a few seconds.\n")
    done = []
    for what, ok, hint in results(here):
        done.append(bool(ok))
        print(f"  [{'x' if ok else ' '}] {what}" + ("" if ok else f"\n      HINT: {hint}"))
    print(f"\n  {sum(done)} of 7." + (" Your diary is right." if all(done[:6]) else " Repair the first empty box.") + (" And the challenge, too!" if all(done) else "") + "\n")
    return 0 if all(done[:6]) else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(*sys.argv[1:2]))
