"""Are the hands of your Jarvis right?   python check_me.py
It calls your own do(...) with sentences, and looks what would be opened. Nothing is really opened, and no microphone is needed."""
import os
import sys
import tempfile
import traceback
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = ["Your program runs", "It opens the right app", "मत means: open nothing", "It opens only when you ask for it", "It finds your files and songs by their sound", "Jarvis uses your hands", "CHALLENGE: it says so when nothing was found"]
FILES = ["Resume_Old.pdf", "Resume.pdf", "Bijli_Bill_January.pdf", "Barish.wav", "Budget.xlsx"]


class Hands:
    """Your my_hands.py with a pretend os.startfile and five invented files."""
    def __init__(self, here, folder):
        self.opened, self.why, self.do = [], "", None
        import my_files
        my_files.FOLDERS[:] = [folder]
        os.startfile = lambda what, *a, **k: self.opened.append(Path(str(what)).name)
        m = types.ModuleType("my_hands")
        m.__file__ = str(here / "my_hands.py")
        try:
            exec(compile((here / "my_hands.py").read_text(encoding="utf-8-sig"), str(here / "my_hands.py"), "exec"), m.__dict__)
            self.do = m.__dict__.get("do")
            self.early = list(self.opened)
        except SyntaxError as e:
            self.why = f"{type(e).__name__}: {e.msg}  (line {e.lineno})"
        except Exception:
            self.why = self.reason()

    @staticmethod
    def reason():
        kind, e, tb = sys.exc_info()
        line = [x.lineno for x in traceback.extract_tb(tb) if x.filename.endswith("my_hands.py")]
        return f"{kind.__name__}: {e}" + (f"  (line {line[-1]})" if line else "")

    def ask(self, text):
        """(what was opened, what he says, the problem)"""
        self.opened.clear()
        try:
            say = self.do(text)
            return list(self.opened), say, ""
        except Exception:
            return list(self.opened), None, self.reason()


def results(here=HERE):
    """[(what, right?, hint)]"""
    here = Path(here)
    later = lambda first: [(n, False, first if i == 0 else "First repair the line above") for i, n in enumerate(NAMES)]
    if not (here / "my_hands.py").exists():
        return later("The file my_hands.py is not in this folder. Is it saved?")
    with tempfile.TemporaryDirectory() as tmp:
        for i, name in enumerate(FILES):
            (Path(tmp) / name).write_text("x", encoding="utf-8")
            os.utime(Path(tmp) / name, (1_700_000_000 + i, 1_700_000_000 + i))
        h = Hands(here, Path(tmp))
        if h.why:
            return later(h.why)
        if not callable(h.do):
            return later("There is no def do(text): in it yet. It comes in step 2")
        if h.early:
            return later("It opens something before anybody asks. Delete the line of the test: print(do(...)), or os.startfile(...) without spaces in front")
        ask = h.ask
        a = [ask(f"जार्विस {app} खोलो") for app in ("नोटपैड", "कैलकुलेटर", "पेंट")]
        crash = next((x[2] for x in a if x[2]), "")
        apps = [x[0] for x in a] == [["notepad.exe"], ["calc.exe"], ["mspaint.exe"]]
        spoken = all(x[1] for x in a)
        no = [ask(t) for t in ("जार्विस नोटपैड मत खोलो", "जार्विस नोटपैड खोलो मत", "जार्विस पेंट नहीं खोलो")]
        quiet = [ask(t) for t in ("जार्विस पेंट क्या होता है", "जार्विस अभी समय क्या हुआ है", "जार्विस आज किस्मत कैसी है")]
        found = [ask(t) for t in ("जार्विस मेरा रिज़्यूमे खोलो", "जार्विस बिजली का बिल दिखाओ", "जार्विस बारिश वाला गाना चलाओ")]
        fcrash = next((x[2] for x in found if x[2]), "")
        files = [x[0] for x in found] == [["Resume.pdf"], ["Bijli_Bill_January.pdf"], ["Barish.wav"]]
        none = ask("जार्विस मेरी मार्कशीट खोलो")
    talk = (here / "my_jarvis.py").read_text(encoding="utf-8-sig") if (here / "my_jarvis.py").exists() else ""
    joined = "import my_hands" in talk and "my_hands.do(" in talk
    wrong = sum(len(x[0]) for x in found)
    return [
        (NAMES[0], not crash, crash),
        (NAMES[1], apps and spoken, "First repair the line above" if crash else "Look at the loop: for name in APPS, if ..., os.startfile(APPS[name])" if not apps else 'After os.startfile(...) comes: return name + " खोल रहा हूँ।"'),
        (NAMES[2], apps and not any(x[0] or x[2] for x in no), 'The list NO with मत and नहीं, and above the loop: if any(word in text.split() for word in NO): return ...'),
        (NAMES[3], apps and not any(x[0] or x[1] or x[2] for x in quiet), "The list OPEN, and as the first thing in do(text): if not any(word in text for word in OPEN): return None"),
        (NAMES[4], files, fcrash or ("It opens more than one thing. return ... stands inside the if, below os.startfile(file)" if wrong > 3 else "for file in my_files.all_files(): and below it: if sounds.same(text, file.stem):")),
        (NAMES[5], joined, "In my_jarvis.py: import my_hands at the top, and below else: answer = my_hands.do(text) or ..."),
        (NAMES[6], files and not none[0] and bool(none[1]), "When both loops are over and nothing was opened, what should Jarvis say? One line"),
    ]


def main(here=HERE):
    print("\n  Checking my_hands.py with ten sentences. Nothing is really opened.\n")
    done = []
    for what, ok, hint in results(here):
        done.append(bool(ok))
        print(f"  [{'x' if ok else ' '}] {what}" + ("" if ok else f"\n      HINT: {hint}"))
    print(f"\n  {sum(done)} of 7." + (" The hands of your Jarvis are right." if all(done[:6]) else " Repair the first empty box.") + (" And the challenge, too!" if all(done) else "") + "\n")
    return 0 if all(done[:6]) else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(*sys.argv[1:2]))
