"""Is your guard right?   python check_me.py
It starts your my_guard.py with an invented door and an invented clock. No camera is used, nothing is sent, and no photo is kept."""
import json
import random
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = ["Your program runs", "Nobody at the door: no message", "The photo is saved first, then sent", "One visit, one message", "It waits for a good photo", "A later visitor: a new message", "CHALLENGE: by day it is quiet, at night it guards"]
# what stands in the place of the real files while the check runs
STAGE = r'''
import datetime, json, os, runpy, sys, time, types
import numpy as np
JOB, OUT = json.load(open(sys.argv[2])), dict(sent=[])
SCENE, START = JOB["scene"], JOB["start"]
T = types.SimpleNamespace(now=START, n=-1)
real_localtime, real_strftime = time.localtime, time.strftime
NAMES = {0: "person", 16: "dog", 56: "chair"}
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
    def __len__(self): return len(self.boxes)
    def plot(self, **k): return "picture"
    def save(self, filename=None, *a, **k):
        folder = os.path.dirname(str(filename))
        if folder: os.makedirs(folder, exist_ok=True)
        open(str(filename), "w").write(str(T.n)); return filename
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
        T.now = START + SCENE[min(T.n, len(SCENE) - 1)][0]
        return "picture"
def show(picture, text=""): return T.n < len(SCENE) - 1
def send(text="", photo=None, *a):
    good = bool(photo) and os.path.exists(str(photo))
    OUT["sent"].append([T.n, good and open(str(photo)).read() == str(T.n)])
time.time = time.monotonic = time.perf_counter = lambda: T.now
time.time_ns = time.monotonic_ns = lambda: int(T.now * 1e9)
time.sleep = lambda s: None
time.localtime = lambda s=None: real_localtime(T.now if s is None else s)
time.strftime = lambda f, t=None: real_strftime(f, t or time.localtime())
class Day(datetime.datetime):
    @classmethod
    def now(cls, tz=None): return cls.fromtimestamp(T.now, tz)
    today = now
datetime.datetime = Day
for name, parts in dict(ultralytics=dict(YOLO=YOLO), camera=dict(Camera=Camera, show=show), send=dict(send=send)).items():
    m = types.ModuleType(name); m.__dict__.update(parts); sys.modules[name] = m
runpy.run_path(sys.argv[1], run_name="__main__")
json.dump(OUT, open(sys.argv[3], "w"))
'''


def scene(r, visits=2):
    """[(second, what the camera sees)] and the number of the first and the last picture of every visit. In between: a dog, a chair, and one single wrong picture."""
    film, t, spans, wrong = [], 0.0, [], []

    def part(seconds, who):
        nonlocal t
        end, first = t + seconds, len(film)
        while t < end:
            film.append([round(t, 2), who + ([56] if r.random() < .3 else [])])
            t += r.uniform(.1, .2)
        return first, len(film) - 1
    part(r.uniform(5, 8), [])
    for _ in range(visits):
        wrong.append(len(film))
        film.append([round(t, 2), [0]])                                      # the model is wrong in one picture
        t += .15
        part(r.uniform(3, 5), [16])                                          # a dog in front of the door
        part(r.uniform(2, 3), [])
        spans.append(part(r.uniform(9, 13), [0] * r.choice([1, 1, 2])))
        part(700, []) if visits > 1 else part(5, [])                         # twelve minutes of an empty door
    return film, spans, wrong


def run(here, film, hour):
    import time
    start = time.mktime((2027, 2, 9, hour, 30, 0, 0, 0, -1))
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "stage.py").write_text(STAGE, encoding="utf-8")
        (tmp / "job.json").write_text(json.dumps(dict(scene=film, start=start)))
        try:
            p = subprocess.run([sys.executable, str(tmp / "stage.py"), str(here / "my_guard.py"), str(tmp / "job.json"), str(tmp / "out.json")], cwd=tmp, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=90)
        except subprocess.TimeoutExpired:
            return None, "The program does not stop by itself"
        if (tmp / "out.json").exists():
            return json.loads((tmp / "out.json").read_text())["sent"], ""
        lines = p.stderr.strip().splitlines() or ["The program stopped before its end"]
        number = re.findall(r'my_guard\.py", line (\d+)', p.stderr)
        return None, lines[-1] + (f"  (line {number[-1]})" if number else "")


def results(here=HERE, seed=None):
    """[(what, right?, hint)]"""
    here, r = Path(here), random.Random(seed)
    if not (here / "my_guard.py").exists():
        return [(n, False, "The file my_guard.py is not in this folder" if i == 0 else "First repair the line above") for i, n in enumerate(NAMES)]
    film, spans, wrong = scene(r)
    sent, why = run(here, film, 23)                                          # at night, so that the challenge does not disturb
    if why:
        return [(n, False, why if i == 0 else "First repair the line above") for i, n in enumerate(NAMES)]
    of = lambda s: [n for n, _ in sent if s[0] <= n <= s[1]]
    one, two = of(spans[0]), of(spans[1])
    nobody = len(sent) == len(one) + len(two) + sum(n in wrong for n, _ in sent)
    good = [not any(n in wrong for n, _ in sent) and all(v[0] - s[0] >= 3 for v, s in ((one, spans[0]), (two, spans[1])) if v)]
    hours = []
    for hour in (12, 18, 23, 3):
        short, span, _ = scene(r, 1)
        s, why = run(here, short, hour)
        hours.append(len(s or []))
    there = bool(sent)
    none = "No message came at all. Is send(...) inside the if?"
    if "night" in (here / "my_guard.py").read_text(encoding="utf-8"):
        none = "No message came at 23:30. Is night True then? Can an hour be 22 or more, and below 6, at the same time?"
    return [(NAMES[0], True, ""), (NAMES[1], there and nobody, "classes=[0]: only people count, no dog. And when nobody is there: seen = 0" if there else none),
            (NAMES[2], there and all(ok for _, ok in sent), "first result.save(name), then send(text, name), with the same name" if there else none),
            (NAMES[3], len(one) == 1 and len(two) < 2, ("now - last > 20, and last = now below send(...)" if there else none)),
            (NAMES[4], there and good[0], "seen > 10 in the if, not people" if there else none),
            (NAMES[5], bool(one) and bool(two), "last = now only when a message was sent, and a pause below 10 minutes" if there else none),
            (NAMES[6], hours[:2] == [0, 0] and min(hours[2:]) > 0, 'hour = time.localtime().tm_hour. Then night = ..., and "if night and seen > 10 and ...". Between the two hours: and, or or?')]


def main(here=HERE):
    print("\n  Checking my_guard.py: an invented door, two visitors, one dog\n")
    done = []
    for what, ok, hint in results(here):
        done.append(bool(ok))
        print(f"  [{'x' if ok else ' '}] {what}" + ("" if ok else f"\n      HINT: {hint}"))
    print(f"\n  {sum(done)} of 7." + (" Your guard is right." if all(done[:6]) else " Repair the first empty box.") + (" And the challenge, too!" if all(done) else "") + "\n")
    return 0 if all(done[:6]) else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(*sys.argv[1:2]))
