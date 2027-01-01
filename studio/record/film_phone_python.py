"""Films the lesson 'A Python app, built only on a phone' on a real Android 14 system (film-android.yml): our App Pad in Chrome, an empty page, every line typed, every run real.
The page is served from the folder website/ of this repository, so the film shows exactly what will be published."""
import difflib
import functools
import http.server
import importlib
import json
import re
import site
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent) if "__file__" in globals() else "studio/record")
import film_phone_app as fa  # noqa: E402
from film_phone_app import ev, press, tap, typ  # noqa: E402
from phone import adb, find, names, pic, sh  # noqa: E402

ROOT = fa.ROOT
fa.OUT = ROOT / "studio/film/pfa_phone_python"
KIT, PAD = ROOT / "projects/kharcha-python-app", "http://localhost:8000/pad/"
STEP = {p.stem[4]: p.read_text(encoding="utf-8").rstrip("\n") for p in (KIT / "steps").glob("step*.py")}


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


# ---- looks into the page: only to know when Python is ready and if every sign arrived
WS, N = [None], [0]


def link():
    import websocket
    t = [x for x in json.load(urllib.request.urlopen("http://localhost:9222/json")) if "/pad" in x["url"]][0]
    WS[0] = websocket.create_connection(t["webSocketDebuggerUrl"], suppress_origin=True)


def js(e):
    N[0] += 1
    try:
        return ask(e)
    except Exception as x:                                     # Chrome was closed by the system: say why, connect again
        print("lost", type(x).__name__, sh("logcat -d -t 4000 | grep -iE 'am_kill|am_proc_died|lowmemory|Killing .*chrome|PackageManager.*chrome|has died' | tail -8"), flush=True)
        pic("lost"); link()
        return ask(e)


def ask(e):
    WS[0].send(json.dumps(dict(id=N[0], method="Runtime.evaluate", params=dict(expression=e, awaitPromise=True, returnByValue=True))))
    while True:
        r = json.loads(WS[0].recv())
        if r.get("id") == N[0]:
            return r["result"].get("result", {}).get("value")


def text():
    return js("document.getElementById('src').value") or ""


def go(url, wait=8):
    sh(f"am start -a android.intent.action.VIEW -d '{url}' com.android.chrome")
    time.sleep(wait)


def ready(name, sec=420):
    a = time.time()
    while time.time() - a < sec:
        r = js("document.documentElement.dataset.ready||''")
        if r:
            ev(f"{name}: runs", ms=int(r))
            return
        time.sleep(.4)
    pic("never"); raise SystemExit(f"{name}: the app did not start")


# ---- typing in the pad
combo = lambda *k: sh("input keycombination " + " ".join(map(str, k)))
CUR = [0]


def line(n):
    """The cursor to the end of line n, with the arrow keys."""
    sh("; ".join([f"input keyevent {20 if n > CUR[0] else 19}"] * abs(n - CUR[0]) + ["input keyevent 123"]))
    CUR[0] = n
    time.sleep(.5)


indent = lambda x: len(x) - len(x.lstrip(" "))


def enter(prev, want):
    """A new line. The pad keeps the distance from the left; the key ⇤ takes 4 spaces back."""
    typ("\n")
    CUR[0] += 1
    have = indent(prev) + (4 if prev.rstrip().endswith(":") else 0)
    while have > indent(want) and want.strip():
        press("4 spaces back", pause=.7); have -= 4
    while have < indent(want):
        press("4 spaces in", pause=.7); have += 4
    typ(want.strip(), .03)


def edit_to(target):
    """Types only what is different, from top to bottom."""
    a, b = text().split("\n"), target.split("\n")
    m = 0
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        new, both = b[j1:j2], min(i2 - i1, j2 - j1)
        for k in range(both):
            line(i1 + m + k + 1); combo(59, 122); time.sleep(.3); sh("input keyevent 67"); time.sleep(.2)
            typ(new[k], .03)
        for k in range(i2 - i1 - both):
            line(i1 + m + both + 1); combo(59, 122); time.sleep(.2); sh("input keyevent 67 67"); CUR[0] -= 1; time.sleep(.3)
        for k in range(both, len(new)):
            n = i1 + m + k
            if CUR[0] != n:
                line(n)
            enter(b[j1 + k - 1] if j1 + k else "", new[k])
        m += (j2 - j1) - (i2 - i1)
        time.sleep(.4)
    same(target)


def same(target):
    strip = lambda t: [x.rstrip() for x in t.rstrip().split("\n")]
    have = text()
    if strip(have) != strip(target):
        print("DIFFERS", *[x for x in difflib.ndiff(strip(target), strip(have)) if x[0] != " "], sep="\n"); pic("differs"); raise SystemExit("the text differs")


def step(n, target=None):
    press("Code", pause=1.2)
    tap(640, 640, 1.5)                                         # the keyboard opens
    combo(113, 122); CUR[0] = 1; time.sleep(.4)
    ev(f"{n}: typing"); edit_to(target or STEP[n]); time.sleep(.8); ev(f"{n}: typed"); pic(f"{n}_code")


def run(n):
    js("delete document.documentElement.dataset.ready"); ev(f"{n}: run"); press("▶ Run", pause=.3); ready(n); time.sleep(2)


def field(k, v):
    b = [x for x in names(False) if x[1] == "EditText" and x[2][1] > 600][k][2]
    tap(b[0] + 120, (b[1] + b[3]) / 2, 1.3); sh("input keyevent 123 67 67 67 67 67 67 67 67"); typ(str(v), .12); time.sleep(.4)


def total():
    """The number under the word Total, read from the screen: the app lives in a closed frame, the page cannot look into it."""
    seen = [str(x[0]).strip() for x in names(False)]
    for i, x in enumerate(seen):
        if x.startswith("Total"):
            for y in [x[5:]] + seen[i + 1:i + 5]:
                if re.fullmatch(r"[\d,.]+", y.strip()):
                    return y.strip()
    return "?"


def add(v, what=None, want=None):
    if what:
        field(0, what); sh("input keyevent 66"); time.sleep(.6)
    field(-1, v); sh("input keyevent 66"); time.sleep(.6)
    fa.back(1.2)                                               # the keyboard goes away
    old = total(); press("Add", pause=1.0)
    for _ in range(12):
        t = total()
        if t != old:
            break
        time.sleep(.5)
    time.sleep(.6); ev(f"put {v}", total=t)
    if want is not None and t != str(want):
        pic("total"); raise SystemExit(f"total {t}, not {want}")


def bytes_in():
    return sum(int(x.split(":")[1].split()[0]) for x in sh("cat /proc/net/dev").splitlines() if re.match(r"\s*(eth0|wlan0|radio0|dummy0)", x) and ":" in x)


def before():
    fa.phone.DUMP = "/data/local/tmp/u.xml"
    subprocess.run([sys.executable, "-m", "pip", "install", "--user", "-q", "websocket-client", "--break-system-packages"], capture_output=True)
    sys.path.append(site.getusersitepackages()); importlib.invalidate_caches()
    sh("pm disable-user --user 0 com.android.vending")         # the store would update Chrome in the middle of the film and close it
    time.sleep(45)                                             # a system that has just started is busy with itself
    threading.Thread(target=http.server.ThreadingHTTPServer(("", 8000), functools.partial(Quiet, directory=str(ROOT / "website"))).serve_forever, daemon=True).start()
    adb("reverse", "tcp:8000", "tcp:8000")
    for c in ("settings put secure show_ime_with_hard_keyboard 1", "settings put system screen_off_timeout 1800000", "cmd uimode night no", "settings put global sysui_demo_allowed 1"):
        sh(c)
    go("about:blank")
    for w in ("Use without an account", "No thanks", "Got it", "No, thanks"):
        press(w, 4, must=False)
    go(PAD, 6); press("No thanks", 3, must=False); adb("forward", "tcp:9222", "localabstract:chrome_devtools_remote"); link(); pic("start")
    # the finished app, already open, for the opening of the video
    js("var s_=document.getElementById('src');s_.value=" + json.dumps(STEP["6"]) + ";s_.dispatchEvent(new Event('input'));1"); n = bytes_in(); press("▶ Run", pause=.5); ready("warm"); LOG_MB = round((bytes_in() - n) / 1e6, 1); print("first start loads", LOG_MB, "MB", flush=True); fa.LOG["first_start_mb"] = LOG_MB


def opening():
    ev("a: app"); add(40, "Tea", 40); add(25, "Bus", 65); add(1500, "Shoes", 1565); time.sleep(1.5); ev("a: chart"); sh("input swipe 540 1900 540 900 700"); time.sleep(2.5); ev("a: limit"); pic("a"); time.sleep(1)
    js("localStorage.clear();setTimeout(()=>location.reload(),100)"); time.sleep(4); js("1"); ev("a: empty")


def s1():
    tap(640, 640, 1.8); ev("1: typing"); CUR[0] = 1
    rows = STEP["1"].split("\n"); typ(rows[0], .03)
    for p, r in zip(rows, rows[1:]):
        enter(p, r)
    same(STEP["1"]); time.sleep(.8); ev("1: typed"); pic("1_code"); run("1"); pic("1"); time.sleep(2)


def s2():
    step("2"); run("2"); add(40, want=40); time.sleep(1.5); ev("2: forty"); add(25, want=25); ev("2: wrong"); pic("2"); time.sleep(3)


def s3():
    step("3"); run("3"); add(40, want=40); add(25, want=65); ev("3: works"); pic("3"); time.sleep(3)


def s4():
    step("4"); run("4"); add(40, "Tea", 40); add(25, "Bus", 65); add(60, "Lunch", 125); time.sleep(1); ev("4: chart"); pic("4"); time.sleep(3)


def s5():
    step("5"); run("5"); add(40, "Tea", 40); add(1500, "Shoes", 1540); time.sleep(1); ev("5: over"); sh("input swipe 540 1900 540 900 700"); time.sleep(3); ev("5: alarm"); pic("5"); time.sleep(2)


def check():
    ev("c: press"); press("✓ Check", pause=4); ev("c: result", score=js("document.querySelector('#res pre').innerText")[-90:]); pic("check"); time.sleep(5); press("Close")


def share():
    """The app travels inside its link. A new tab is like the phone of a friend."""
    u = js("(async()=>{const b=new Uint8Array(await new Response(new Blob([document.getElementById('src').value]).stream().pipeThrough(new CompressionStream('deflate-raw'))).arrayBuffer());return btoa(String.fromCharCode(...b)).replace(/\\+/g,'-').replace(/\\//g,'_').replace(/=+$/,'')})()")
    ev("l: press", length=len(u)); press("Link", pause=3.5); ev("l: link"); pic("link"); time.sleep(2); fa.back(1)
    WS[0].close(); sh("am force-stop com.android.chrome"); time.sleep(1.5); ev("l: friend"); go(PAD + "#run=" + u, 7); link(); ev("l: card"); pic("card"); time.sleep(2); press(".*Start the app", pause=.3); ready("l"); add(30, "Tea", 30); ev("l: works"); pic("friend"); time.sleep(2)


def yours():
    t = STEP["5"].replace("My expenses", "Shop sales").replace('st.error("Over your limit!")', "st.balloons()").replace("My limit", "My goal")
    js("var s_=document.getElementById('src');s_.value=" + json.dumps(STEP["5"]) + ";s_.dispatchEvent(new Event('input'));1")
    step("8", t); run("8"); add(700, "Samosa", 700); add(900, "Chai", 1600); ev("8: party"); time.sleep(1); pic("party"); time.sleep(4)


def github():
    go("https://github.com/compukidsdgp-creator/pythonforai/tree/main/projects/kharcha-python-app", 9); ev("g: folder"); pic("github"); time.sleep(3)
    go("https://github.com/compukidsdgp-creator/pythonforai/blob/main/projects/kharcha-python-app/app.py", 8); ev("g: file"); pic("file"); time.sleep(4); ev("g: end")


if __name__ == "__main__":
    before(); rec = fa.begin()
    try:
        opening(); s1(); s2(); s3(); s4(); s5(); check(); share(); yours(); github()
    finally:
        fa.end(rec)
