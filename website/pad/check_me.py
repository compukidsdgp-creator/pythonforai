"""Did you really build it?   python check_me.py   (or the button Check in the App Pad)
It runs your own app with a pretend Streamlit: it types names and numbers, presses your buttons and looks at the total.
Nothing is sent anywhere."""
import re
import sys
import traceback
import types


class Quiet:
    """Stands for everything that the check does not need: columns, forms, sidebars ..."""
    def __getattr__(self, name): return self
    def __call__(self, *a, **k): return self
    def __enter__(self): return self
    def __exit__(self, *a): return False
    def __iter__(self): return iter([self] * 4)
    def __bool__(self): return False


class Memory(dict):
    __getattr__ = dict.get
    __setattr__ = dict.__setitem__


class Fake(types.ModuleType):
    def __init__(self, memory, what, number, press):
        super().__init__("streamlit")
        self.session_state, self.told, self._in = memory, [], (what, number, press)

    def number_input(self, label="", min_value=None, *a, **k):
        self.told.append(("number_input", label))
        return self._in[1]

    def text_input(self, label="", value="", *a, **k):
        self.told.append(("text_input", label))
        return self._in[0]

    def button(self, label="", *a, **k):
        self.told.append(("button", label))
        return self._in[2] in str(label).lower() if self._in[2] else False

    def slider(self, label="", min_value=0, max_value=100, value=None, *a, **k):
        self.told.append(("slider", label))
        return min_value if value is None else value

    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)

        def call(*a, **k):
            self.told.append((name, *a, k))
            return Quiet()
        return Quiet() if name in ("sidebar",) else call


def run(code, steps):
    """steps = [(name, amount, button)]. Every step runs the whole file again, as Streamlit does. Gives what the app told each time, and the error."""
    memory, seen, old = Memory(), [], sys.modules.get("streamlit")
    try:
        for step in steps:
            fake = sys.modules["streamlit"] = Fake(memory, *step)
            exec(compile(code, "app.py", "exec"), {"__name__": "__main__"})
            seen.append(fake.told)
    except SyntaxError:
        raise
    except Exception:
        return seen, traceback.format_exc(limit=-1).strip().splitlines()[-2:]
    finally:
        sys.modules.pop("streamlit", None)
        if old:
            sys.modules["streamlit"] = old
    return seen, None


def total(told):
    m = [t for t in told if t[0] == "metric"]
    n = re.sub(r"[^\d.\-]", "", re.sub(r"(?i)rs\.?", "", str(m[-1][2]))) if m and len(m[-1]) > 3 else ""
    return float(n) if re.fullmatch(r"-?\d+(\.\d+)?", n) else None


def chart(told):
    """The names and numbers that the chart gets."""
    c = [t for t in told if t[0] == "bar_chart"]
    return str(c[-1][1]) if c and len(c[-1]) > 2 else ""


def results(code):
    """[(what, right?, hint)] and the error, if there is one."""
    tea, bus, shoes, undo = ("Tea", 40, "add"), ("Bus", 25, "add"), ("Shoes", 90000, "add"), ("", 0, "undo")
    seen, crash = run(code, [("", 0, ""), tea, bus])
    told = lambda n: seen[n] if len(seen) > n else []
    big, _ = run(code, [shoes])
    back, _ = run(code, [undo, tea, bus, undo])
    kinds = {t[0] for t in told(0)}
    alarm = lambda t: any(x[0] in ("error", "warning", "balloons", "snow") for x in t)
    names = chart(told(2))
    return [
        ("It has a title, a number field and the button Add", {"title", "number_input"} <= kinds and any("add" in str(t[1]).lower() for t in told(0) if t[0] == "button"), "Look at step 1 and at the line with st.button."),
        ("40, then Add: the total is 40", total(told(1)) == 40, "Is the line with append 4 spaces further in, and does st.metric come after it?"),
        ("Then 25, then Add: the total is 65, not 25", total(told(2)) == 65, 'The list is empty again after every press. Keep it in st.session_state["items"].'),
        ("Every entry has a name", "text_input" in kinds and "Tea" in names and "Bus" in names, 'Look at st.text_input and at {"What": what, "Rs": amount}.'),
        ("The bar chart shows both entries", "40" in names and "25" in names, 'Look at st.bar_chart(items, x="What", y="Rs").'),
        ("It warns above your limit, and only then", bool(big) and alarm(big[-1]) and bool(told(1)) and not alarm(told(1)), "Look at if total > limit: and at st.error."),
        ("CHALLENGE: Undo takes the last entry away", len(back) == 4 and total(back[3]) == 40, 'A second button "Undo", right below the lines of Add and before the total. items.pop() takes the last one away, but only if the list has something in it.'),
    ], crash


def report(code):
    """The whole answer as text."""
    try:
        rows, crash = results(code)
    except SyntaxError as e:
        return f"Python cannot read line {e.lineno}:\n    {(e.text or '').strip()}\n{e.msg}"
    out = ["My expenses", ""]
    for what, right, hint in rows:
        out += [f"{'[x]' if right else '[ ]'} {what}"] + ([] if right else [f"      Hint: {hint}"])
    if crash:
        out += ["", "Your app stopped with an error:"] + [f"    {x.strip()}" for x in crash]
    n = sum(r[1] for r in rows)
    end = "You can build this alone. You wrote the last part yourself." if n == len(rows) else "Your app is complete. Now the challenge: that part you do alone." if n == len(rows) - 1 and not rows[-1][1] else "Repair the first open point, then check again."
    return "\n".join(out + ["", f"{n} of {len(rows)}", "", end])


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    name = sys.argv[1] if len(sys.argv) > 1 else "app.py"
    try:
        text = report(open(name, encoding="utf-8-sig").read())
    except FileNotFoundError:
        text = f"I cannot find {name}. Is it in the same folder as check_me.py?"
    print("\n" + text + "\n")
    sys.exit("7 of 7" not in text)
