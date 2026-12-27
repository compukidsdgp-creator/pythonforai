"""Runs a small Python program and records every step, for the animated code views.
The same file runs on our side when a lesson is built, and in the student's browser (Pyodide) for their own code.

trace(source, inputs) -> {"steps": [...], "lines": {...}, "out": "...", "error": None or {...}}
A step is one line that has just run: {"l": line, "v": {name: value}, "o": letters printed so far, "loops": [...], "yes": for if/while}
"""
import ast, contextlib, io, sys

FILE, MAX_STEPS, SHOW = "<program>", 400, 24
OK_CALLS = {"range", "len", "enumerate", "zip", "reversed", "sorted", "list", "str"}


class TooLong(BaseException): pass


def short(x, n=60):
    try: r = repr(x)
    except Exception: r = "?"
    return r if len(r) <= n else r[:n - 1] + "…"


def view(x):
    """A value the page can draw: boxes for lists and words, plain text for the rest."""
    if isinstance(x, (list, tuple)): return {"t": type(x).__name__, "v": [short(i, 24) for i in x[:SHOW]], "n": len(x)}
    if isinstance(x, dict): return {"t": "dict", "v": [[short(k, 20), short(v, 24)] for k, v in list(x.items())[:SHOW]], "n": len(x)}
    if isinstance(x, set): return {"t": "set", "v": sorted(short(i, 24) for i in x)[:SHOW], "n": len(x)}
    if callable(x): return None
    return {"t": type(x).__name__, "v": short(x)}


def describe(tree):
    """What each line is, so the page can explain a step in words."""
    out = {}
    def names(t): return [n.id for n in ast.walk(t) if isinstance(n, ast.Name)]
    for n in ast.walk(tree):
        if not isinstance(n, ast.stmt): continue
        d = None
        if isinstance(n, ast.For): d = {"k": "for", "var": names(n.target), "body": [n.body[0].lineno, n.body[-1].end_lineno]}
        elif isinstance(n, (ast.If, ast.While)): d = {"k": "while" if isinstance(n, ast.While) else "if", "test": ast.unparse(n.test), "body": [n.body[0].lineno, n.body[-1].end_lineno]}
        elif isinstance(n, ast.Assign): d = {"k": "set", "var": [x for t in n.targets for x in names(t)]}
        elif isinstance(n, ast.AugAssign): d = {"k": "change", "var": names(n.target)[:1]}
        elif isinstance(n, ast.Break): d = {"k": "break"}
        elif isinstance(n, ast.Continue): d = {"k": "continue"}
        elif isinstance(n, ast.FunctionDef): d = {"k": "def", "var": [n.name]}
        elif isinstance(n, ast.Return): d = {"k": "return"}
        elif isinstance(n, ast.Expr) and isinstance(n.value, ast.Call): d = {"k": "print" if getattr(n.value.func, "id", "") == "print" else "call"}
        if d: out[n.lineno] = d
    return out


def safe(e):
    """True if looking at the loop's items early cannot change the program."""
    if isinstance(e, (ast.Name, ast.Constant)): return True
    if isinstance(e, (ast.List, ast.Tuple)): return all(map(safe, e.elts))
    if isinstance(e, ast.BinOp): return safe(e.left) and safe(e.right)
    if isinstance(e, ast.UnaryOp): return safe(e.operand)
    if isinstance(e, ast.Call) and not e.keywords and all(map(safe, e.args)):
        return isinstance(e.func, ast.Name) and e.func.id in OK_CALLS or isinstance(e.func, ast.Attribute) and e.func.attr in ("items", "keys", "values", "split") and safe(e.func.value)
    return False


def trace(source, inputs=(), limit=MAX_STEPS):
    out, events, asked, err = io.StringIO(), [], list(inputs), None
    try: tree = ast.parse(source)
    except SyntaxError as e: return {"steps": [], "lines": {}, "out": "", "error": {"line": e.lineno, "text": f"{type(e).__name__}: {e.msg}"}}
    lines, fors = describe(tree), {n.lineno: n for n in ast.walk(tree) if isinstance(n, ast.For)}
    loops = {}                                                    # line -> [items or None, round]

    def ask(prompt=""):
        out.write(str(prompt))
        if not asked: raise EOFError("the program asked for more input than you gave")
        out.write((v := asked.pop(0)) + "\n"); return v

    def look(frame):
        stack, f = [], frame
        while f:
            if f.f_code.co_filename == FILE: stack.append(f)
            f = f.f_back
        return {"v": {k: s for f in reversed(stack) for k, x in f.f_locals.items() if not k.startswith("__") and k != "input" and type(x).__name__ != "module" and (s := view(x))}, "o": len(out.getvalue()), "f": stack[0].f_code.co_name if len(stack) > 1 else ""}

    def watch(frame, event, arg):
        if frame.f_code.co_filename != FILE: return None
        if event != "line": return watch
        l = frame.f_lineno; prev = events[-1]["l"] if events else 0
        for k in [k for k in loops if not fors[k].lineno <= l <= fors[k].body[-1].end_lineno]: del loops[k]          # left the loop
        if l in fors:
            n = fors[l]
            if l in loops and (n.body[0].lineno <= prev <= n.body[-1].end_lineno): loops[l][1] += 1
            else:
                items = None
                if safe(n.iter):
                    try:
                        x = eval(compile(ast.Expression(n.iter), "<look>", "eval"), frame.f_globals, frame.f_locals)
                        if isinstance(x, (list, tuple, str, dict, range, set, enumerate, zip, reversed, type({}.items()), type({}.keys()), type({}.values()))) and not (isinstance(n.iter, ast.Name) and isinstance(x, (enumerate, zip, reversed))): items = [i for i, _ in zip(x, range(200))]
                    except Exception: pass
                loops[l] = [items, 0]
        s = look(frame) | {"l": l, "loops": [{"l": k, "i": i, "items": None if x is None else [short(y, 16) for y in x[:SHOW]], "n": None if x is None else len(x)} for k, (x, i) in sorted(loops.items())]}
        events.append(s)
        if len(events) > limit: raise TooLong
        return watch

    g = {"__name__": "__main__", "input": ask}
    code = compile(tree, FILE, "exec")
    old = sys.gettrace()
    with contextlib.redirect_stdout(out):
        try: sys.settrace(watch); exec(code, g)
        except TooLong: err = {"line": events[-1]["l"], "text": f"Stopped after {limit} steps. Is this a loop that never ends?", "long": True}
        except BaseException as e:
            t, l = e.__traceback__, None
            while t:
                if t.tb_frame.f_code.co_filename == FILE: l = t.tb_lineno
                t = t.tb_next
            err = {"line": l, "text": f"{type(e).__name__}: {e}"}
        finally: sys.settrace(old)
    end = {"v": {k: s for k, x in g.items() if not k.startswith("__") and k != "input" and type(x).__name__ != "module" and (s := view(x))}, "o": len(out.getvalue()), "l": 0, "f": ""}
    steps = []
    for a, b in zip(events, events[1:] + [end]):                    # a line's result is what the next event sees
        d = lines.get(a["l"], {}); s = {"l": a["l"], "v": b["v"], "o": b["o"], "loops": a["loops"]}
        if b["f"]: s["f"] = b["f"]
        if d.get("k") in ("for", "if", "while"): s["yes"] = d["body"][0] <= b["l"] <= d["body"][1]
        steps.append(s)
    if err and err.get("long"): steps = steps[:-1]
    return {"steps": steps, "lines": lines, "out": out.getvalue(), "error": err}


def run(source, inputs=()):
    """Plain run without recording. Returns (printed text, error or None)."""
    out, asked = io.StringIO(), list(inputs)
    def ask(prompt=""):
        out.write(str(prompt))
        if not asked: raise EOFError("the program asked for more input than you gave")
        out.write((v := asked.pop(0)) + "\n"); return v
    with contextlib.redirect_stdout(out):
        try: exec(compile(source, FILE, "exec"), {"__name__": "__main__", "input": ask})
        except SyntaxError as e: return out.getvalue(), {"line": e.lineno, "text": f"{type(e).__name__}: {e.msg}"}
        except BaseException as e:
            t, l = e.__traceback__, None
            while t:
                if t.tb_frame.f_code.co_filename == FILE: l = t.tb_lineno
                t = t.tb_next
            return out.getvalue(), {"line": l, "text": f"{type(e).__name__}: {e}"}
    return out.getvalue(), None


def swap(source, values):
    """Replaces the first `name = ...` line of each name, to try the code with other data."""
    L = source.split("\n")
    for name, new in values.items():
        i = next((i for i, x in enumerate(L) if x.replace(" ", "").startswith(name + "=") and not x.replace(" ", "").startswith(name + "==")), None)
        if i is None: return None
        L[i] = f"{name} = {new}"
    return "\n".join(L)


def tidy(s): return "\n".join(x.rstrip() for x in s.strip().split("\n"))


NEED = {"For": "for", "While": "while", "If": "if", "IfExp": "if ... else in one line", "Match": "match", "JoinedStr": "an f-string", "FunctionDef": "def", "Return": "return", "ListComp": "a list comprehension", "DictComp": "a dictionary comprehension", "Lambda": "lambda", "Try": "try", "With": "with", "ClassDef": "class", "Yield": "yield"}


def plain(s):
    """The code without comments, spaces and quote style, so a check for a part of it is fair."""
    import tokenize
    out = []
    try:
        for t in tokenize.generate_tokens(io.StringIO(s).readline):
            if t.type == tokenize.STRING: out.append(repr(ast.literal_eval(t.string)) if not t.string[0] in "fFrRbB" else t.string.replace('"', "'"))
            elif t.type not in (tokenize.COMMENT, tokenize.NL, tokenize.INDENT, tokenize.DEDENT, tokenize.ENDMARKER): out.append("\n" if t.type == tokenize.NEWLINE else t.string)
    except (tokenize.TokenError, SyntaxError, ValueError): return s.replace(" ", "")
    return "".join(out)


def grade(source, cases, need=("For",), must=()):
    """cases: [{"set": {name: value as code}, "in": [typed lines], "out": expected}]; must: parts of code that have to be there, "a|b" for either.
    Returns {"ok", "why", ...} for the first case that fails."""
    text, err = run(source, cases[0].get("in", ()))
    if err: return {"ok": False, "why": "error", "error": err, "got": text}
    have = {type(n).__name__ for n in ast.walk(ast.parse(source))}
    for n in need:
        if n not in have: return {"ok": False, "why": "need", "need": NEED.get(n, n.lower())}
    code = plain(source)
    for c in cases:
        s = swap(source, c.get("set", {}))
        if s is None: return {"ok": False, "why": "first", "name": next(iter(c["set"]))}
        got, err = run(s, c.get("in", ())); data = ", ".join([f"{k} = {v}" for k, v in c.get("set", {}).items()] + ["input " + repr(x) for x in c.get("in", ())])
        if err: return {"ok": False, "why": "error", "error": err, "got": got, "data": data}
        if tidy(got) != tidy(c["out"]): return {"ok": False, "why": "wrong", "got": tidy(got), "want": tidy(c["out"]), "data": data}
    for m in must:                                               # after the output, so a wrong output is explained first
        if not any(plain(x).strip() in code for x in m.split("|")): return {"ok": False, "why": "need", "need": m.split("|")[0]}
    return {"ok": True}
