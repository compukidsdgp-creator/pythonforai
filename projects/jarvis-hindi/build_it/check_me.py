"""Did you really build it?   python check_me.py
It runs your own my_jarvis.py with pretend ears, a pretend mouth and a pretend AI, asks questions and looks at the answers.
No microphone and no AI model are needed. Nothing is sent anywhere."""
import datetime
import re
import sys
import traceback
import types
from pathlib import Path

ASK = {"clock": "जार्विस अभी समय क्या हुआ है", "clock 2": "जार्विस टाइम बताओ", "open": "जार्विस यूट्यूब खोलो", "ai": "जार्विस चाँद क्यों चमकता है", "date": "जार्विस आज क्या तारीख है", "ai 2": "जार्विस आसमान नीला क्यों है"}


class Done(BaseException):
    pass


def run(file, order=tuple(ASK)):
    """Asks the questions one after the other and keeps what happened after each."""
    log, crash = [], None

    def listen():
        if len(log) == len(order):
            raise Done
        log.append(dict(ask=order[len(log)], said=[], opened=[], ai=0))
        return ASK[log[-1]["ask"]]

    now = lambda: log[-1] if log else dict(said=[], opened=[], ai=0)

    def chat(*a, **k):
        now()["ai"] += 1
        return {"message": {"content": "यह AI का जवाब है।"}}
    pretend = {"ears": types.SimpleNamespace(listen=listen, HINT=""), "mouth": types.SimpleNamespace(say=lambda t: now()["said"].append(str(t)), VOICE=""),
               "face": types.SimpleNamespace(show=lambda *a: None, state=lambda *a: None), "ollama": types.SimpleNamespace(chat=chat),
               "webbrowser": types.SimpleNamespace(open=lambda u, *a, **k: now()["opened"].append(u))}
    old = {k: sys.modules.get(k) for k in pretend}
    sys.modules.update(pretend)
    try:
        exec(compile(Path(file).read_text(encoding="utf-8-sig"), str(file), "exec"), {"__name__": "__main__"})
    except Done:
        pass
    except Exception:
        crash = traceback.format_exc(limit=-1).strip().splitlines()
    finally:
        for k, v in old.items():
            sys.modules.pop(k, None) if v is None else sys.modules.__setitem__(k, v)
    return {x["ask"]: x for x in log}, crash


def results(log, loops=True):
    """[(what, right?, hint)]"""
    today = datetime.date.today()
    get = lambda k: log.get(k, dict(said=[], opened=[], ai=0))
    said = lambda k: " ".join(get(k)["said"])
    clock = lambda k: bool(re.search(r"\d", said(k))) and not get(k)["ai"]
    echo = len(get("clock")["said"]) > 1 and said("clock").startswith("आपने कहा")
    return [
        ("It hears you and answers", bool(said("clock")) and not echo, 'Delete the old line mouth.say("आपने कहा, " + text).' if echo else "Is mouth.say(answer) at the end?"),
        ("It tells the time from the clock, not from the AI", clock("clock"), 'Look at the if with "समय" and at datetime.now().'),
        ("It keeps listening after an answer", loops, "Put while True: above, and all lines below it 4 spaces further in."),
        ("It understands टाइम too", clock("clock 2"), "Is टाइम in your list TIME, and does the if use any(...)?"),
        ("It opens YouTube", any("youtube" in u for u in get("open")["opened"]), "Look at the elif with OPEN and webbrowser.open(...)."),
        ("It asks the AI when it does not know", get("ai")["ai"] == 1 and get("ai 2")["ai"] == 1 and "AI" in said("ai"), "Look at the else with ollama.chat(...)."),
        ("CHALLENGE: it tells today's date", str(today.day) in re.findall(r"\d+", said("date")) and not get("date")["ai"], "One more list and one more elif, above the else. now.day gives the day."),
    ]


def main(file="my_jarvis.py"):
    if not Path(file).exists():
        print(f"\n  I cannot find {file}. Is it in the same folder as check_me.py, and is it saved?\n")
        return 1
    log, crash = run(file)
    loops = len(log) > 1
    for k in ASK:                                              # no loop yet: ask every question in a new start
        if k not in log:
            log.update(run(file, (k,))[0])
    if "NameError" not in str(crash) and log.get("date", {}).get("said"):  # does the date also work as the very first question?
        first, wrong = run(file, ("date",))
        if wrong:
            log["date"], crash = first["date"], wrong
    rows = results(log, loops)
    print("\n  Your Jarvis\n")
    for what, right, hint in rows:
        print(f"  {'[x]' if right else '[ ]'} {what}" + ("" if right else f"\n        Hint: {hint}"))
    if crash:
        print("\n  Your program stopped with an error:\n    " + "\n    ".join(crash[-3:]))
    n = sum(r[1] for r in rows)
    print(f"\n  {n} of {len(rows)}")
    if n == len(rows):
        print("\n  You can build this alone. The challenge was not shown in the video: you solved it yourself.\n")
    elif n == len(rows) - 1 and not rows[-1][1]:
        print("\n  Your Jarvis is complete. Now the challenge: that part you do alone.\n")
    else:
        print("\n  Repair the first open point, save, and run this again.\n")
    return 0 if n == len(rows) else 1


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(*sys.argv[1:2]))
