"""Is your enquiry desk right?   python check_me.py
It fills in your own form with invented people, and looks at your board. The AI and the phone are pretended, your enquiries.csv is not touched."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = ["Your form opens", "Every enquiry is saved", "The customer gets the answer before the AI starts", "The phone of the shop says who and how hot", "Your board shows hot, then warm, then cold", "You can decide, and the AI may be wrong", "CHALLENGE: an empty message is not saved"]
AI = '''
import json
from pathlib import Path
LOG = Path("log.json")
def log(*what): LOG.write_text(json.dumps((json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else []) + [what], ensure_ascii=False), encoding="utf-8")
MINE = {}
def sort(m):
    log("ai", m)
    if Path("ai_off").exists(): raise RuntimeError("Ollama does not answer")
    return MINE.get(m) or ("hot" if "shaadi" in m else "cold" if "job" in m else "warm")
def decide(m, heat): MINE[m] = heat; log("decide", m, heat)
'''
STAGE = '''
import csv, json, re, sys
from pathlib import Path
import streamlit as st
from streamlit.testing.v1 import AppTest
import ai
out, real = {}, st.success
def success(text, *a, **k): ai.log("answer", str(text)); return real(text, *a, **k)
st.success = success
def problem(at):
    if not at.exception: return ""
    e = at.exception[0]
    line = re.findall(r'my_(?:form|board)\\.py", line (\\d+)', "\\n".join(e.stack_trace or []) + str(e.message)) or re.findall(r"line (\\d+)", str(e.message))
    words = "Two buttons are the same. Give each one its own number: key=i" if "multiple" in e.message and "button" in e.message else e.message.strip().splitlines()[0]
    return words[:160] + (f"  (line {line[-1]})" if line else "")
def rows(): return [r for r in csv.reader(open("enquiries.csv", encoding="utf-8"))] if Path("enquiries.csv").exists() else []
def fill(name, need, off=False):
    Path("log.json").unlink(missing_ok=True); Path("ai_off").touch() if off else Path("ai_off").unlink(missing_ok=True)
    at = AppTest.from_file("my_form.py", default_timeout=20).run()
    if at.exception: return dict(bad=problem(at))
    if not at.text_input or not at.text_area or not at.button: return dict(bad="The form needs st.text_input, st.text_area and st.button")
    at.text_input[0].set_value(name); at.text_area[0].set_value(need); at.button[0].click().run()
    return dict(bad="" if off else problem(at), log=json.loads(Path("log.json").read_text(encoding="utf-8")) if Path("log.json").exists() else [], rows=rows(), seen=[s.value for s in at.success])
out["one"] = fill("Pooja", "Behen ki shaadi hai, 8 lehenga\\nchahiye")
if not out["one"]["bad"]:
    out["two"], out["off"], out["empty"] = fill("रवि", 'Price, "please"?'), fill("Asha", "saree", True), fill("Nobody", "")
Path("enquiries.csv").unlink(missing_ok=True); Path("ai_off").unlink(missing_ok=True)
if Path("my_board.py").exists():
    csv.writer(open("enquiries.csv", "w", newline="", encoding="utf-8")).writerows([["Kabir", "job please"], ["Tara", "Lehenga ki range batao"], ["Meera", "shaadi 2 March, 6 pagdi"], ["Ravi", "price?"]])
    at = AppTest.from_file("my_board.py", default_timeout=20).run()
    read = lambda at: [e.value for e in at.main if getattr(e, "value", None) is not None and e.type in ("title", "header", "subheader", "markdown")]
    out["board"] = dict(bad=problem(at), text=[str(x) for x in read(at)], buttons=len(at.button))
    if at.button and not at.exception:
        keys = [b for b in at.button if str(b.key) == "1"] or [at.button[0]]
        Path("log.json").unlink(missing_ok=True); keys[0].click().run()
        out["moved"] = dict(bad=problem(at), text=[str(x) for x in read(at)], log=json.loads(Path("log.json").read_text(encoding="utf-8")))
print("RESULT" + json.dumps(out))
'''


def live(here):
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for f in ("my_form.py", "my_board.py"):
            if (here / f).exists():
                (tmp / f).write_text((here / f).read_text(encoding="utf-8-sig"), encoding="utf-8")
        (tmp / "ai.py").write_text(AI, encoding="utf-8")
        (tmp / "send.py").write_text('import ai\ndef send(text): ai.log("phone", str(text))\n', encoding="utf-8")
        (tmp / "stage.py").write_text(STAGE, encoding="utf-8")
        p = subprocess.run([sys.executable, "-X", "utf8", "stage.py"], cwd=tmp, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180)
    line = [x for x in p.stdout.splitlines() if x.startswith("RESULT")]
    return json.loads(line[0][6:]) if line else {"one": {"bad": (p.stderr.strip().splitlines() or ["It stopped"])[-1][:200]}}


def results(here=HERE):
    """[(what, right?, hint)]"""
    here, first = Path(here), "First repair the line above"
    if not (here / "my_form.py").exists():
        return [(n, False, "The file my_form.py is not in this folder. Is it saved?" if i == 0 else first) for i, n in enumerate(NAMES)]
    for f in ("my_form.py", "my_board.py"):
        try:
            compile((here / f).read_text(encoding="utf-8-sig") if (here / f).exists() else "", f, "exec")
        except SyntaxError as e:
            return [(n, False, f"{f}, line {e.lineno}: {type(e).__name__}: {e.msg}" if i == 0 else first) for i, n in enumerate(NAMES)]
    r = live(here)
    one = r["one"]
    if one["bad"]:
        return [(n, False, one["bad"] if i == 0 else first) for i, n in enumerate(NAMES)]
    log = lambda k: r[k].get("log", [])
    kinds = [x[0] for x in log("one")]
    saved = one["rows"] == [["Pooja", "Behen ki shaadi hai, 8 lehenga\nchahiye"]] and r["two"]["rows"][1:] == [["रवि", 'Price, "please"?']]
    asked = "ai" in kinds
    early = "answer" in kinds and asked and kinds.index("answer") < kinds.index("ai") and any("Asha" in s for s in r["off"]["seen"]) and ["Asha", "saree"] in r["off"]["rows"]
    phone = [x[1] for x in log("one") if x[0] == "phone"]
    board = r.get("board")
    good = False
    if board and not board["bad"]:
        t = "\n".join(board["text"])
        spot = [t.find(x) for x in ("Meera", "Tara", "Ravi", "Kabir")]
        good = min(spot) >= 0 and spot[0] < min(spot[1:3]) and max(spot[1:3]) < spot[3] and all(t.count(x) == 1 for x in ("Meera", "Tara", "Ravi", "Kabir"))
    moved = r.get("moved", {})
    mt = "\n".join(moved.get("text", []))
    person = bool(moved) and not moved["bad"] and any(x[0] == "decide" and x[2] == "hot" for x in moved["log"]) and "warm" in mt and -1 < mt.find("Tara") < mt.find("warm")
    no_board = "The file my_board.py is not in this folder. It comes in step 5"
    return [
        (NAMES[0], True, ""),
        (NAMES[1], saved, 'Inside the if: with open("enquiries.csv", "a", ...) and writerow([name, need])' if not one["rows"] else 'The mode is "a" (add), not "w", and the row is [name, need]'),
        (NAMES[2], saved and early, "ai.sort(need) is missing: step 3" if not asked else "Save, answer, and only then think: st.success(...) stands above ai.sort(need)"),
        (NAMES[3], len(phone) == 1 and "hot" in phone[0] and "Pooja" in phone[0], 'The last line: send(f"{heat}: {name}, {need}")'),
        (NAMES[4], good, no_board if not board else board["bad"] or 'for heat in ["hot", "warm", "cold"]: and inside it the loop over people with if ai.sort(need) == heat'),
        (NAMES[5], good and person, no_board if not board else moved.get("bad") or 'if heat != "hot" and st.button("This is hot", key=i): then ai.decide(need, "hot") and st.rerun()'),
        (NAMES[6], saved and not any(x[0] == "Nobody" for x in r["empty"]["rows"]), "Somebody presses Send without a word. What else must be true in the if?"),
    ]


def main(here=HERE):
    print("\n  Checking your form and your board. Please wait a few seconds.\n")
    done = []
    for what, ok, hint in results(here):
        done.append(bool(ok))
        print(f"  [{'x' if ok else ' '}] {what}" + ("" if ok else f"\n      HINT: {hint}"))
    print(f"\n  {sum(done)} of 7." + (" Your enquiry desk is right." if all(done[:6]) else " Repair the first empty box.") + (" And the challenge, too!" if all(done) else "") + "\n")
    return 0 if all(done[:6]) else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(*sys.argv[1:2]))
