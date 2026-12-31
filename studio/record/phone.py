"""Drives a real Android system through adb: finds things by their text, taps, types like a person, takes pictures."""
import random
import re
import subprocess
import time
import xml.etree.ElementTree as ET
from pathlib import Path

PICS = Path("/tmp/pics")
PICS.mkdir(exist_ok=True)
rnd = random.Random(3)
N = [0]
DUMP = "/sdcard/u.xml"


def adb(*a, out=True):
    r = subprocess.run(["adb", *a], capture_output=True, timeout=120)
    return r.stdout.decode("utf-8", "replace") if out else r.stdout


sh = lambda c: adb("shell", c)


def pic(name):
    N[0] += 1
    raw = adb("exec-out", "screencap", "-p", out=False)
    p = PICS / f"{N[0]:02d}_{name}.png"
    p.write_bytes(raw)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(p), "-vf", "scale=432:-2", str(p.with_suffix(".jpg"))])
    p.unlink()


def nodes():
    for _ in range(3):
        sh(f"uiautomator dump {DUMP}")
        x = sh(f"cat {DUMP}")
        if "<hierarchy" in x:
            try:
                return [n.attrib for n in ET.fromstring(x[x.index("<?xml"):]).iter("node")]
            except (ET.ParseError, ValueError):
                pass
        time.sleep(1)
    return []


def box(n):
    a, b, c, d = map(int, re.findall(r"-?\d+", n["bounds"]))
    return a, b, c, d


def names(show=True):
    L = [(n["text"] or n["content-desc"] or n["resource-id"], n["class"].split(".")[-1], box(n)) for n in nodes()]
    L = [x for x in L if x[0]]
    if show:
        print("SCREEN", *L, sep="\n  ", flush=True)
    return L


def find(what, wait=10):
    end = time.time() + wait
    while True:
        for n in nodes():
            if any(re.fullmatch(what, n[k], re.I) for k in ("text", "content-desc", "resource-id")) and box(n)[2] > box(n)[0]:
                return box(n)
        if time.time() > end:
            return None


def tap(x, y):
    sh(f"input tap {int(x)} {int(y)}")


def press(what, wait=10, must=True, pause=1.2):
    b = find(what, wait)
    if not b:
        if must:
            names(); pic("missing"); raise SystemExit(f"not on the screen: {what}")
        return False
    tap((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
    time.sleep(pause)
    return True
