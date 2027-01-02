"""Is your shop bot right?   python check_me.py
It talks to your own reply(who, text). The AI and the phone are simulated, and nothing is sent."""
import sys
import traceback
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = ["Your bot answers", "Every answer is one that you wrote", "It asks the AI, and nothing fits: a person", "A complaint goes to a person, before the AI is asked", "The phone of the shop rings with name and words", "STOP: this customer gets no word more", "CHALLENGE: START brings the bot back"]


def load(here, seen):
    """Your my_bot.py with a pretended AI and a pretended phone."""
    def pick(text, answers):
        seen.append(("ai", text))
        t = str(text).lower()
        words = {"sunday": "hour", "khula": "hour", "kurta": "price", "bhej": "deliver"}
        kind = next((k for w, k in words.items() if w in t), None)
        return next((a for a in answers if kind and kind in a.lower()), None)
    pretend = {"ai": types.SimpleNamespace(pick=pick), "send": types.SimpleNamespace(send=lambda text, *a: seen.append(("phone", str(text))))}
    old = {k: sys.modules.get(k) for k in pretend}
    sys.modules.update(pretend)
    m = types.ModuleType("my_bot")
    try:
        exec(compile((here / "my_bot.py").read_text(encoding="utf-8-sig"), str(here / "my_bot.py"), "exec"), m.__dict__)
    finally:
        for k, v in old.items():
            sys.modules.pop(k, None) if v is None else sys.modules.__setitem__(k, v)
    return m


def reason():
    kind, e, tb = sys.exc_info()
    line = [x.lineno for x in traceback.extract_tb(tb) if x.filename.endswith("my_bot.py")]
    return f"{kind.__name__}: {e}" + (f"  (line {line[-1]})" if line else "")


def results(here=HERE):
    """[(what, right?, hint)]"""
    here, seen, first = Path(here), [], "First repair the line above"
    later = lambda hint: [(n, False, hint if i == 0 else first) for i, n in enumerate(NAMES)]
    if not (here / "my_bot.py").exists():
        return later("The file my_bot.py is not in this folder. Is it saved?")
    try:
        bot = load(here, seen)
    except SyntaxError as e:
        return later(f"{type(e).__name__}: {e.msg}  (line {e.lineno})")
    except Exception:
        return later(reason())
    if not callable(getattr(bot, "reply", None)):
        return later("There is no def reply(who, text): in it yet")

    def ask(who, text):
        """(the answer, what the AI was asked, what the phone got)"""
        seen.clear()
        got = bot.reply(who, text)
        return got, [x for k, x in seen if k == "ai"], [x for k, x in seen if k == "phone"]
    try:
        hello = ask("Asha", "Sunday ko khula hai?")
        other = ask("Asha", "Do you hire people?")
        sad = [ask("Ravi", t) for t in ("Kal wala kurta fata hua nikla", "FATA hua kurta, PAISE WAPAS karo", "I want a refund")]
        stop = [ask("Meera", "Stop"), ask("Meera", "Sunday ko khula hai?"), ask("Meera", "kurta fata hai")]
        asha = ask("Asha", "Sunday ko khula hai?")
        back = [ask("Meera", "start"), ask("Meera", "Sunday ko khula hai?")]
    except Exception:
        return later(reason())
    mine = getattr(bot, "ANSWERS", {})
    own = isinstance(mine, dict) and len(mine) > 1 and hello[0] in mine.values()
    ai = bool(hello[1]) and bool(other[1]) and own and bool(other[0]) and other[0] not in mine.values()
    person = ai and all(x[0] and x[0] not in mine.values() and not x[1] for x in sad)
    rings = person and all(len(x[2]) == 1 and "Ravi" in x[2][0] and t in x[2][0].lower() for x, t in zip(sad, ("fata", "paise", "refund"))) and not hello[2]
    quiet = own and bool(stop[0][0]) and stop[1][0] is None and not stop[1][1] and stop[2][0] is None and asha[0] in mine.values()
    return [
        (NAMES[0], bool(hello[0]), "reply(who, text) must give something back: return ..."),
        (NAMES[1], own, "The dictionary ANSWERS, and return ANSWERS[...]: the customer reads only what you wrote"),
        (NAMES[2], ai, "title = ai.pick(text, ANSWERS), and when title is None: a person will answer" if not hello[1] else "When the AI finds nothing, the last line of reply tells the customer that a person will answer"),
        (NAMES[3], person, "The AI was asked. TROUBLE stands above ai.pick, and the question has .lower(), because people write FATA, too" if ai and any(x[1] for x in sad) else "if any(word in text.lower() for word in TROUBLE): and .lower(), because people write FATA, too"),
        (NAMES[4], rings, 'send(f"Call {who} now: {text}") in the part of TROUBLE, and only there'),
        (NAMES[5], quiet, "He said stop, and only he: QUIET.add(who), and after it: if who in QUIET: return None. Both stand above everything else"),
        (NAMES[6], quiet and bool(back[0][0]) and back[1][0] in mine.values(), "The same pattern as stop. Where must the new lines stand, so that a quiet customer is heard?"),
    ]


def main(here=HERE):
    print("\n  Checking your bot. Nothing is sent.\n")
    done = []
    for what, ok, hint in results(here):
        done.append(bool(ok))
        print(f"  [{'x' if ok else ' '}] {what}" + ("" if ok else f"\n      HINT: {hint}"))
    print(f"\n  {sum(done)} of 7." + (" Your shop bot is right." if all(done[:6]) else " Repair the first empty box.") + (" And the challenge, too!" if all(done) else "") + "\n")
    return 0 if all(done[:6]) else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(*sys.argv[1:2]))
