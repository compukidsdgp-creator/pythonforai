"""Did you really build it?   python check_me.py
It runs your own my_shield.py with pretend photos and a pretend sign, and looks at what your sign says.
No window opens. Nothing is paid and nothing is sent anywhere."""
import re
import sys
import traceback
import types
from pathlib import Path

PHOTOS = {
    "refund": "upi://pay?pa=refund.desk@example&pn=Refund%20Department&am=4999&cu=INR",
    "mine": "upi://pay?pa=asha.tea@example&pn=Asha%20Tea%20Stall&cu=INR",
    "sticker": "upi://pay?pa=quick.cash77@example&pn=Asha%20Tea%20Stall&cu=INR",
    "website": "https://example.com/pay-your-electricity-bill-now",
    "autopay": "upi://mandate?pa=lucky.offer@example&pn=Lucky%20Offer&am=999&cu=INR",
}


class Done(BaseException):
    pass


def run(file, order=tuple(PHOTOS)):
    """Shows the photos one after the other: {photo: [(colour, headline, small)]}, and the error, if there is one."""
    code = Path(file).read_text(encoding="utf-8-sig")
    own = re.search(r"^MY_ID\s*=\s*[\"']([^\"']+)", code, re.M)
    log, crash = {}, None

    def read(*_):
        if len(log) == len(order):
            raise Done
        name = order[len(log)]
        log[name] = []
        return PHOTOS[name].replace("asha.tea@example", own[1]) if own and name == "mine" else PHOTOS[name]

    def show(colour="", headline="", small=""):
        log[list(log)[-1]].append((str(colour), str(headline), str(small)))
    pretend = {"photo": types.SimpleNamespace(read=read, choose=lambda: "photo"), "sign": types.SimpleNamespace(show=show)}
    old = {k: sys.modules.get(k) for k in pretend}
    sys.modules.update(pretend)
    try:
        exec(compile(code, str(file), "exec"), {"__name__": "__main__"})
    except Done:
        pass
    except SyntaxError:
        raise
    except Exception:
        crash = traceback.format_exc(limit=-1).strip().splitlines()
    finally:
        for k, v in old.items():
            sys.modules.pop(k, None) if v is None else sys.modules.__setitem__(k, v)
    return log, crash


def results(log, loops=True):
    """[(what, right?, hint)]"""
    first = lambda k: (log.get(k) or [("", "", "")])[0]
    colour, words = (lambda k: first(k)[0]), (lambda k: " ".join(first(k)[1:]))
    once = all(len(v) <= 1 for v in log.values())
    return [
        ("It reads a photo and shows a sign", any(log.values()) and once, "It shows two signs for one photo. Is 'continue' below the yellow sign, and is there an else?" if not once else "Is there a line with sign.show(...) after photo.read(...)?"),
        ("The refund code is red and says Rs 4999", colour("refund") == "red" and "4999" in words("refund"), 'Look at the line cost = ... and at sign.show("red", "You will PAY " + cost, ...).'),
        ("Your own shop code is green", colour("mine") == "green", "Look at MY_ID and at the if above the green sign."),
        ("The stranger's sticker is red", colour("sticker") == "red", "Do you still compare the name? Anyone can write any name. Compare: if to == MY_ID:"),
        ("A website is yellow", colour("website") == "yellow", 'Look at if link.scheme != "upi":  It must stand above parts = ...'),
        ("It goes on with the next photo", loops, "Put while True: above, and all lines below it 4 spaces further in."),
        ("CHALLENGE: autopay is red and says that money can go LATER", colour("autopay") == "red" and re.search("later|बाद", words("autopay").lower()) is not None, 'if link.netloc == "mandate": a red sign with LATER (or बाद में).\n        Then the line  if to == MY_ID:  becomes  elif to == MY_ID:'),
    ]


def main(file="my_shield.py"):
    if not Path(file).exists():
        print(f"\n  I cannot find {file}. Is it in the same folder as check_me.py, and is it saved?\n")
        return 1
    try:
        log, crash = run(file)
    except SyntaxError as e:
        print(f"\n  Python cannot read line {e.lineno}: {(e.text or '').strip()}\n  {e.msg}\n")
        return 1
    loops = len(log) > 1
    for k in PHOTOS:                                           # no loop yet: every photo in a new start
        if k not in log:
            log.update(run(file, (k,))[0])
    rows = results(log, loops)
    print("\n  My UPI shield\n")
    for what, right, hint in rows:
        print(f"  {'[x]' if right else '[ ]'} {what}" + ("" if right else f"\n        Hint: {hint}"))
    if crash:
        print("\n  Your program stopped with an error:\n    " + "\n    ".join(crash[-3:]))
    n = sum(r[1] for r in rows)
    print(f"\n  {n} of {len(rows)}")
    if n == len(rows):
        print("\n  You can build this alone. You wrote the last part yourself.\n")
    elif n == len(rows) - 1 and not rows[-1][1]:
        print("\n  Your shield is complete. Now the challenge: that part you do alone.\n")
    else:
        print("\n  Repair the first open point, save, and run this again.\n")
    return 0 if n == len(rows) else 1


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(*sys.argv[1:2]))
