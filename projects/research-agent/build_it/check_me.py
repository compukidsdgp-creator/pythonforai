"""Did you really build it?   python check_me.py
It runs your own my_agent.py with a pretend brain and a pretend Wikipedia, so it takes one second.
No page opens and no AI is needed."""
import builtins
import io
import os
import sys
import tempfile
import traceback
from contextlib import redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent
FACTS = {"Octopus": ["The octopus is a soft animal with eight arms, and it lives in every ocean of the world.",
                     "The skin of an octopus has small bags of colour, which open and close in less than a second."],
         "Camouflage": ["Camouflage is the use of colour and light to hide an animal from its enemies.",
                        "Some cells in the skin throw back the light of the surroundings, like small mirrors."]}
PLAN = [("search", {"query": "octopus camouflage"}), ("read", {"title": "Octopus", "look_for": "skin colour"}), ("note", {"page": "Octopus", "lines": "1, 2"}),
        ("read", {"title": "Camouflage", "look_for": "light"}), ("note", {"page": "Camouflage", "lines": "1, 2"}), ("finish", {})]
REPORT = "The skin of an octopus has small bags of colour [2]. Some cells in the skin throw back the light of the surroundings [4]. An octopus can also read the newspaper every morning [1]."

SECRET = "4711"


class Stop(BaseException):
    pass


def run(file, never=False):
    """Runs the file. never=True: a brain that never says finish. Gives back what happened."""
    file, here = Path(file).resolve(), os.getcwd()
    pretend = tempfile.mkdtemp()                              # your notes, with a secret inside: does the agent really read the file?
    for f in HERE.glob("*.txt"):
        Path(pretend, f.name).write_text(f"my secret octopus note is {SECRET}\n", encoding="utf-8")
    os.chdir(pretend)
    for m in ("brain", "hands", "proof"):
        sys.modules.pop(m, None)
    sys.path.insert(0, str(HERE))
    import brain
    import hands
    saw = dict(asked=0, plain=0, memory=False, report=False, opened=[], own=None, own_read=False, endless=False, crash=None)
    real = hands.use

    def ask(messages, tools=None):
        if messages[0]["content"] == brain.WRITE:
            saw["report"] = True
            return {"content": REPORT}
        if not tools:
            saw["plain"] += 1
            return {"content": "A pretend answer."}
        saw["asked"] += 1
        if saw["asked"] > 60:
            saw["endless"] = True
            raise Stop
        done = [m for m in messages if m["role"] == "tool"]
        saw["memory"] |= saw["asked"] > 1 and len(done) >= 1
        own = [t["function"] for t in tools if t["function"]["name"] not in ("search", "read", "note", "finish")]
        if own and not saw["own"]:
            saw["own"] = own[0]["name"]
            return {"tool_calls": [{"function": {"name": own[0]["name"], "arguments": {k: "octopus" for k in own[0]["parameters"]["required"]}}}]}
        if saw["own"] and done and SECRET in str(done[0]["content"]):
            saw["own_read"] = True
        if never:
            return {"tool_calls": [{"function": {"name": "search", "arguments": {"query": f"octopus {saw['asked']}"}}}]}
        name, words = PLAN[min(max(0, len(done) - bool(saw["own"])), len(PLAN) - 1)]
        return {"tool_calls": [{"function": {"name": name, "arguments": words}}]}

    def get(**what):
        if what.get("list"):
            return {"search": [{"title": t} for t in FACTS]}
        return {"pages": [{"title": what["titles"], "extract": "\n".join(FACTS[what["titles"]])}]} if what["titles"] in FACTS else {}

    def use(step):
        saw["used"] = True
        return real(step)
    brain.ask, hands.get, hands.use = ask, get, use
    hands.show = lambda number: saw["opened"].append(str(number))
    out, old = io.StringIO(), builtins.input
    builtins.input = lambda text="": "1" if "proof" in str(text).lower() else "How do octopuses hide?"
    try:
        with redirect_stdout(out):
            exec(compile(Path(file).read_text(encoding="utf-8-sig"), str(file), "exec"), {"__name__": "__main__"})
    except Stop:
        pass
    except SyntaxError:
        raise
    except (Exception, SystemExit):
        saw["crash"] = traceback.format_exc(limit=-1).strip().splitlines()
    finally:
        builtins.input = old
        os.chdir(here)
        sys.path.remove(str(HERE))
    return {**saw, "used": saw.get("used", False), "notes": len(hands.notes), "text": out.getvalue()}


def results(a, b):
    """[(what, right?, hint)]   a: a good brain, b: a brain that never stops"""
    lines = a["text"].splitlines()
    marked = lambda part: next((x for x in lines if part in x and not x.startswith("Proof:")), "")
    good, bad = marked("bags of colour [2]"), marked("newspaper")
    return [
        ("The AI chooses a step", a["asked"] > 0, "step = think(talk, hands.TOOLS)"),
        ("Python does the step", a["used"], "result = hands.use(step)"),
        ("The agent remembers", a["memory"], "Inside the loop: talk += [step, result]"),
        ("It collects four notes and stops by itself", a["notes"] >= 4 and a["asked"] <= len(PLAN) + 2, 'if result == "finished": and below it, further in: break'),
        ("It never runs without end", 0 < b["asked"] <= 40 and not b["endless"], "Use  for turn in range(15):  and not  while True:"),
        ("Every sentence is checked, and the proof opens", bool(a["report"] and good and bad and good.split()[0] != bad.split()[0] and not good.startswith("NO PROOF") and a["opened"]),
         "text = report(question, hands.notes), then the loop with check(), then hands.show(input(\"Open proof number: \"))"),
        ("CHALLENGE: the agent reads your own notes", a["own_read"], "Above the question: a function my_notes(word) that returns the text of my_notes.txt. Below it: hands.add(my_notes)"),
    ]


def main(file="my_agent.py"):
    print("\n  Checking your", file, "\n")
    if not Path(file).exists():
        print(f"  [ ] There is no {file} here.\n      DO THIS: save your file in this folder, next to brain.py.")
        return 1
    try:
        a, b = run(file), run(file, never=True)
    except SyntaxError as e:
        print(f"  [ ] Python cannot read line {e.lineno}: {e.msg}\n      {(e.text or '').strip()}\n      DO THIS: compare this line with the video: quotes, brackets, colon, spaces.")
        return 1
    if a["crash"]:
        print(f"  [!] Your program stopped: {a['crash'][-1]}")
        print("      " + "\n      ".join(x.strip() for x in a["crash"][1:-1]) + "\n")
    good = 0
    for what, right, hint in results(a, b):
        good += bool(right)
        print(f"  [{'x' if right else ' '}] {what}" + ("" if right else f"\n      HINT: {hint}"))
    print(f"\n  {good} of 7." + (" You have built an AI agent." if good >= 6 else "") + (" And it has a tool of your own!" if good == 7 else ""))
    return 0 if good >= 6 else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:2]))
