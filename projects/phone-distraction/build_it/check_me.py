"""Is your coach right?   python check_me.py
It starts your my_focus.py with an invented camera and an invented clock: two minutes of study in a few seconds. No camera is used, and nothing is sent."""
import json
import random
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = ["Your program runs", "No phone, no message", "A short look is allowed", "A long time on the phone: one message", "The camera misses the phone for a moment, and your coach stays patient", "Put it down, take it again: a new message", "CHALLENGE: it counts the pickups"]
# what stands in the place of the real files while the check runs
STAGE = r'''
import json, runpy, sys, time, types
import numpy as np
SCENE, OUT = json.load(open(sys.argv[2])), dict(sent=[], ended=False)
T = types.SimpleNamespace(now=1000000.0, n=-1)
NAMES = {0: "person", 16: "dog", 65: "remote", 67: "cell phone"}
class Numbers(np.ndarray):
    """A list of numbers that understands the same words as the real one."""
    def __new__(cls, x): return np.asarray(list(x), dtype=float).view(cls)
    cpu = numpy = int = lambda self: self
class Boxes:
    def __init__(self, ids): self.cls, self.conf = Numbers(float(i) for i in ids), Numbers(.9 for _ in ids)
    def __len__(self): return len(self.cls)
    def __iter__(self): return iter(types.SimpleNamespace(cls=Numbers([c]), conf=Numbers([.9])) for c in self.cls)
class Result:
    names = NAMES
    def __init__(self, ids): self.boxes = Boxes(ids)
    def plot(self, **k): return "picture"
class YOLO:
    names = NAMES
    def __init__(self, *a, **k): pass
    def __call__(self, picture=None, classes=None, **k):
        classes = [classes] if isinstance(classes, int) else classes
        return [Result([i for i in SCENE[min(T.n, len(SCENE) - 1)][1] if classes is None or i in classes])]
    predict = track = __call__
class Camera:
    def __init__(self, *a): pass
    def read(self):
        T.n += 1
        if T.n >= len(SCENE) + 60: raise SystemExit("The loop does not stop when show(...) says False")
        T.now = 1000000.0 + SCENE[min(T.n, len(SCENE) - 1)][0]
        return "picture"
def show(picture, text=""): return T.n < len(SCENE) - 1
def send(text="", *a): OUT["sent"].append([round(T.now - 1000000.0, 2), str(text)])
time.time = time.monotonic = time.perf_counter = lambda: T.now
time.time_ns = time.monotonic_ns = lambda: int(T.now * 1e9)
time.sleep = lambda s: None
for name, parts in dict(ultralytics=dict(YOLO=YOLO), camera=dict(Camera=Camera, show=show), send=dict(send=send)).items():
    m = types.ModuleType(name); m.__dict__.update(parts); sys.modules[name] = m
runpy.run_path(sys.argv[1], run_name="__main__")
OUT["pictures"] = T.n
json.dump(OUT, open(sys.argv[3], "w"))
'''


def scene(r):
    """[(second, what the camera sees)] and the three long times on the phone. A short look comes first, then a pause without a phone."""
    parts = [("none", 15), ("short", 1.5), ("none", r.uniform(8, 12))]
    for k in range(3):
        parts += [("long", r.uniform(24, 30) if k else 20), ("none", r.uniform(6, 15))]
    film, t, spans = [], 0.0, []
    for kind, length in parts:
        begin = t
        gap = begin + r.uniform(2, 3)
        while t < begin + length:
            there = kind != "none"
            if kind == "long" and len(spans) > 0 and gap < t < gap + .7 and t < begin + length - 2:            # from the second time on: blurred pictures
                there = False
            elif t >= gap + .7:
                gap = t + r.uniform(1.5, 2.5)
            film.append((round(t, 2), [0] + ([67] if there else []) + ([r.choice([16, 65])] if r.random() < .3 else [])))
            t += r.uniform(.08, .2)
        if kind == "long":
            spans.append((begin, t))
        elif kind == "short":
            spans_short = (begin, t)
    return film, spans_short, spans


def run(here, film):
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "stage.py").write_text(STAGE, encoding="utf-8")
        (tmp / "scene.json").write_text(json.dumps(film))
        try:
            p = subprocess.run([sys.executable, str(tmp / "stage.py"), str(here / "my_focus.py"), str(tmp / "scene.json"), str(tmp / "out.json")], cwd=tmp, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
        except subprocess.TimeoutExpired:
            return None, "", "The program does not stop by itself"
        if (tmp / "out.json").exists():
            return json.loads((tmp / "out.json").read_text()), p.stdout, ""
        lines = p.stderr.strip().splitlines() or ["The program stopped before its end"]
        number = re.findall(r'my_focus\.py", line (\d+)', p.stderr)
        return None, p.stdout, lines[-1] + (f"  (line {number[-1]})" if number else "")


def results(here=HERE, seed=None):
    """[(what, right?, hint)]"""
    here = Path(here)
    if not (here / "my_focus.py").exists():
        return [(n, False, "The file my_focus.py is not in this folder" if i == 0 else "First repair the line above") for i, n in enumerate(NAMES)]
    film, short, (one, two, three) = scene(random.Random(seed))
    out, text, why = run(here, film)
    if why:
        return [(n, False, why if i == 0 else "First repair the line above") for i, n in enumerate(NAMES)]
    sent = [t for t, _ in out["sent"]]
    of = lambda span: [t for t in sent if span[0] <= t <= span[1] + 2.5]
    first = of(one)
    limit = first[0] - one[0] if first else 0
    quiet = len(sent) == sum(len(of(s)) for s in (short, one, two, three))
    alone = len(first) == 1 and 3.5 < limit < 19
    patient = alone and len(of(two)) == 1 and abs(of(two)[0] - two[0] - limit) < 1.3
    said = [x for x in text.strip().splitlines() if "pick" in x.lower()] or text.strip().splitlines()
    number = re.findall(r"\d+", said[-1]) if said else []
    return [(NAMES[0], True, ""), (NAMES[1], bool(sent) and quiet, 'phone = "cell phone" in names. A person, a dog or a remote is no phone' if sent else "No message came at all. Is send(...) there?"),
            (NAMES[2], bool(sent) and not of(short), "if seconds > 5 and not told:"),
            (NAMES[3], alone, "told = True in the line after send(...)" if len(first) > 1 else "if seconds > 5 and not told: send(...)"),
            (NAMES[4], patient, "elif now - last > 2: only then start = None"),
            (NAMES[5], patient and len(of(three)) == 1, "start, told = None, False when the phone is away for 2 seconds"),
            (NAMES[6], number[-1:] == ["4"], 'pickups = 0 before the loop. In "if phone:", ABOVE the line with start, last: if start is None: pickups = pickups + 1. At the end: print("Pickups:", pickups)')]


def main(here=HERE):
    print("\n  Checking my_focus.py: two minutes of study, with four pickups\n")
    done = []
    for what, ok, hint in results(here):
        done.append(bool(ok))
        print(f"  [{'x' if ok else ' '}] {what}" + ("" if ok else f"\n      HINT: {hint}"))
    print(f"\n  {sum(done)} of 7." + (" Your coach is right." if all(done[:6]) else " Repair the first empty box.") + (" And the challenge, too!" if all(done) else "") + "\n")
    return 0 if all(done[:6]) else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(*sys.argv[1:2]))
