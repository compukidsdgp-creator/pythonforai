"""Films the lesson 'Build an app only with your phone' on a real Android 14 system (film-android.yml): the free editor Acode, an empty file, every line typed, every run real.
The screen is recorded by Android itself. Every tap is written into the log, so that the video can show where the finger was."""
import json
import re
import shlex
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent) if "__file__" in globals() else "studio/record")
import phone  # noqa: E402
from phone import adb, box, find, names, pic, sh  # noqa: E402

ROOT = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip())
KIT, OUT = ROOT / "projects/kharcha-phone-app/kharcha", ROOT / "studio/film/pfa_phone_app"
LOG = {"when": time.strftime("%Y-%m-%d"), "size": [1080, 2400], "events": [], "taps": []}
T0 = [time.time()]
now = lambda: round(time.time() - T0[0], 2)
KEYS = {"\n": 66, " ": 62, "⇥": 123, "⇤": 122, "↓": 20, "↑": 19, "←": 21, "→": 22, "⌫": 67}


def ev(name, **more):
    LOG["events"].append({"t": now(), "name": name, **more})
    print(now(), name, flush=True)


def tap(x, y, wait=1.2, hold=0):
    LOG["taps"].append([now(), int(x), int(y)])
    sh(f"input swipe {int(x)} {int(y)} {int(x)} {int(y)} {hold}" if hold else f"input tap {int(x)} {int(y)}")
    time.sleep(wait)


def press(what, wait=12, pause=1.2, must=True):
    b = find(what, wait)
    if not b:
        if must:
            names(); pic("missing"); raise SystemExit(f"not on the screen: {what}")
        return False
    tap((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, pause)
    return True


def typ(s, gap=.05):
    """⇥ end of the line, ↓ next line, ⌫ delete, everything else is typed, one sign after the other."""
    slow = lambda ch, nx: .45 if ch in ">{\n" or nx == ">" else gap              # the editor needs a moment to write the closing part itself
    c = [(f"input keyevent {KEYS[ch]}" if ch in KEYS else "input text " + shlex.quote(ch)) + f"; sleep {slow(ch, nx)}" for ch, nx in zip(s, s[1:] + " ")]
    for i in range(0, len(c), 40):
        r = sh("; ".join(c[i:i + 40]))
        if r.strip():
            print("typing says", r)


board = lambda: "mInputShown=true" in sh("dumpsys input_method")
line = lambda n: tap(700, 360 + (n - 1) * 51.4, .9)      # a line of the editor, when nothing is scrolled
back = lambda w=1.5: (sh("input keyevent 4"), time.sleep(w))
home = lambda w=1.5: (sh("input keyevent 3"), time.sleep(w))


def toast():
    """The blue tip of the editor lies over the save sign: close it, if it is there."""
    raw = adb("exec-out", "screencap", out=False)
    h = len(raw) - 1080 * 2400 * 4
    for y, x in ((2242, 700), (1425, 700)):
        r, g, b = raw[h + (y * 1080 + x) * 4:][:3]
        if b > 180 and r < 60:
            tap(934, y, .8)
            return True
    return False


def save():
    toast(); tap(877, 1362 if board() else 2180, 1.0)


def play(wait=3.5):
    tap(907, 187, wait)


def same(step):
    """The file on the phone is exactly the file of this step."""
    want = next(KIT.glob(f"steps/step{step}_*.html")).read_text(encoding="utf-8").strip()
    for _ in range(12):
        have = sh("cat /sdcard/Download/kharcha/index.html").replace("\r", "").strip()
        if have == want:
            break
        time.sleep(.7)
    if want != have:
        print("WANT\n" + want + "\nHAVE\n" + have); pic("differs"); raise SystemExit(f"step {step} differs")
    ev(f"{step}: saved", lines=len([x for x in have.split("\n") if x.strip()]))


def put(v, field="amount", button="Add"):
    press(field, pause=.8); typ(v, .12); time.sleep(.3); press(button, pause=.9); ev(f"put {v}", total=total())


def total():
    L = names(False)
    return next((x[0] for x in L if re.fullmatch(r"₹?-?\d+", x[0])), "?")


def before():
    """Everything the student has done once: editor installed and its first questions answered, Chrome started once."""
    phone.DUMP = "/data/local/tmp/u.xml"
    for c in ("settings put global device_name 'My phone'", "settings put secure show_ime_with_hard_keyboard 1", "settings put system screen_off_timeout 1800000", "cmd uimode night no",
              "settings put global sysui_demo_allowed 1", "rm -rf /sdcard/Download/kharcha /sdcard/u.xml", "mkdir -p /sdcard/Download/kharcha"):
        sh(c)
    adb("install", "-r", "/tmp/acode.apk"); adb("push", str(KIT) + "/.", "/sdcard/Download/kharcha/")
    sh("am start -a android.intent.action.VIEW -d about:blank com.android.chrome"); time.sleep(8)
    for w in ("Use without an account", "No thanks", "Got it", "No, thanks"):
        press(w, 4, must=False)
    home()
    sh("monkey -p com.foxdebug.acode -c android.intent.category.LAUNCHER 1"); time.sleep(5)
    press("Allow", 40); time.sleep(14)
    tap(337, 1411, 2)                                       # update checks: Cancel
    tap(262, 1509, 3); tap(337, 1463, 1.5); tap(262, 576, 2.5)      # Settings, (question: Cancel), Editor Settings
    tap(650, 1123, 2); typ("⌫⌫⌫⌫⌫14px"); tap(743, 1385, 1.5); tap(743, 1385, 1.5)
    pic("editor_settings"); back(); back(); pic("start")


def demo(*c):
    """A quiet status bar, always the same time. The flight sign is only switched on after the real flight mode."""
    for x in ("exit", "enter", "clock -e hhmm 1015", "battery -e level 90 -e plugged false", "notifications -e visible false", *(c or ("network -e airplane hide -e mobile hide -e wifi show -e level 4 -e fully true",))):
        sh("am broadcast -a com.android.systemui.demo -e command " + x)


def begin():
    demo()
    sh("rm -f /sdcard/film.mp4")
    rec = subprocess.Popen(["adb", "shell", "screenrecord --time-limit 0 --bit-rate 10000000 /sdcard/film.mp4"])
    time.sleep(3); T0[0] = time.time(); ev("sync"); sh("cmd statusbar expand-notifications"); time.sleep(1.5); sh("cmd statusbar collapse"); time.sleep(2)
    return rec


def end(rec):
    sh("pkill -INT screenrecord"); rec.wait(timeout=60); time.sleep(3)
    OUT.mkdir(parents=True, exist_ok=True); raw = "/tmp/raw.mp4"; adb("pull", "/sdcard/film.mp4", raw)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-vf", "fps=15", "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "23", "-pix_fmt", "yuv420p", str(OUT / "film.mp4")], check=True)
    # the first big change of the picture is the notification panel of "sync"
    r = subprocess.run(["ffmpeg", "-i", str(OUT / "film.mp4"), "-t", "12", "-vf", "select='gt(scene,0.02)',showinfo", "-f", "null", "-"], capture_output=True, text=True).stderr
    at = [float(x) for x in re.findall(r"pts_time:([\d.]+)", r)]
    print("changes", at[:5]); LOG["zero"] = at[0] - .15
    (OUT / "log.json").write_text(json.dumps(LOG, ensure_ascii=False, indent=1), encoding="utf-8")


def dark(x, y):
    """Is this switch off?"""
    raw = adb("exec-out", "screencap", out=False)
    r, g, b = raw[len(raw) - 1080 * 2400 * 4 + (y * 1080 + x) * 4:][:3]
    return not (b > 180 and r < 90)


def settings():
    """Two switches. With live autocompletion the editor writes its own words into the lines: list becomes FileList."""
    ev("s: start"); tap(262, 1509, 2.5); ev("s: settings"); tap(262, 576, 2.5); ev("s: editor"); tap(980, 1434, 1.5); ev("s: wrap"); sh("input swipe 500 1800 500 700 700"); time.sleep(2); ev("s: down")
    tap(980, 1823, 1.6); ev("s: off"); pic("switches")
    if not dark(950, 1812) or dark(950, 366):
        raise SystemExit("the switches stand wrong")
    time.sleep(1); back(); back()


def ready():
    settings(); ev("0: acode"); tap(280, 962, 2.5); ev("0: browser"); tap(903, 187, 1.8); ev("0: plus"); tap(630, 216, 2.2); tap(370, 1145, 3); ev("0: picker")
    press("Download"); press("kharcha", pause=1.8); ev("0: folder"); press("USE THIS FOLDER"); press("ALLOW", pause=3); ev("0: allowed"); tap(743, 1450, 2.2)
    tap(240, 461, 2.2); tap(988, 2245, 3); ev("0: opened"); tap(60, 187, 2); ev("0: side"); tap(707, 177, 1.8); ev("0: menu"); tap(460, 1028, 1.8); ev("0: name")
    typ("index.html", .1); time.sleep(.6); tap(743, 975 if board() else 1385, 1); time.sleep(1)
    if sh("ls /sdcard/Download/kharcha/index.html").strip().endswith("No such file or directory"):
        tap(743, 1385, 1.5)
    ev("0: made"); time.sleep(1); tap(327, 717, 2.5); ev("0: empty")


def s1():
    tap(500, 900, 1.5); ev("1: typing")
    typ('<h1 id="total">0'); ev("1: closed"); time.sleep(1); typ('⇥\n<input id="amount" type="number">⇥\n<button onclick="add()">Add⇥'); time.sleep(.8); ev("1: typed"); save(); same(1); time.sleep(1); ev("1: play"); play()
    ev("1: runs"); press("Add"); press("Add"); ev("1: nothing", total=total()); time.sleep(1); back(3); toast()


def s2():
    line(3); ev("2: typing"); typ("⇥\n<script>\nlet items = [];\n"); ev("2: add"); typ('function add() {\nitems.push(Number(amount.value));\namount.value = "";\nshow();↓⇥\n'); ev("2: show")
    typ("function show() {\nlet sum = 0;\nfor (let x of items) {\nsum += x;↓⇥\ntotal.textContent = sum;↓⇥\n"); ev("2: last"); typ("show();\n</script>"); time.sleep(.8); ev("2: typed"); save(); same(2); time.sleep(1); ev("2: play"); play(); ev("2: runs"); put("40"); put("25"); time.sleep(1); ev("2: works"); back(3)


def s3():
    line(3); ev("3: typing"); typ('⇥\n<ul id="list">⇥'); time.sleep(.8); ev("3: empty it"); typ('↓↓↓↓↓↓↓↓↓⇥\nlist.innerHTML = "";'); time.sleep(.6); ev("3: li"); typ('↓↓⇥\nlist.innerHTML += "<li>" + x;'); time.sleep(.8); ev("3: typed"); save(); same(3); time.sleep(1); ev("3: play"); play(); ev("3: runs")
    put("40"); put("25"); put("150"); time.sleep(1.5); ev("3: works"); tap(958, 187, 3); ev("3: gone", total=total()); time.sleep(2); back(3)


def s4():
    line(6); ev("4: typing"); typ('⇥⌫⌫⌫JSON.parse(localStorage.kharcha || "[]");'); time.sleep(.6); ev("4: write"); typ("↓↓↓⇥\nlocalStorage.kharcha = JSON.stringify(items);"); time.sleep(.8); ev("4: typed"); save(); same(4); time.sleep(1); ev("4: play"); play(); ev("4: runs")
    put("40"); put("25"); put("150"); time.sleep(1); ev("4: before reload"); tap(958, 187, 3); ev("4: still there", total=total()); time.sleep(2); back(3)


def s5():
    line(1); ev("5: typing"); typ('⇤<link rel="stylesheet" href="style.css">'); time.sleep(.4); typ("\n"); time.sleep(.6); ev("5: end"); typ("↓" * 24 + '⇥\n<script src="app.js"></script>'); time.sleep(.8); ev("5: typed"); save(); same(5); time.sleep(1); ev("5: play"); play(4); ev("5: looks", total=total()); put("60"); time.sleep(2); ev("5: done")


def install():
    home(); ev("6: home"); press("Chrome", pause=3); press(".*url_bar", pause=1.2); ev("6: address"); typ("127.0.0.1:8158/index.html", .08); time.sleep(.5); typ("\n"); time.sleep(4); ev("6: page", total=total())
    put("40"); put("25"); ev("6: menu"); press("More options|Customize and control Google Chrome", pause=1.8); ev("6: menu open"); pic("menu")
    if not press("Install app", 4, must=False):
        press("Add to Home screen")
    time.sleep(1.5); ev("6: ask"); pic("ask"); press("Install", pause=2.5); ev("6: install"); press("Add to home screen", pause=2.5, wait=20); ev("6: added"); home(2.5); ev("6: icon"); pic("icon")


def offline():
    sh("input keyevent 187"); time.sleep(2); ev("7: all apps")
    for _ in range(3):
        sh("input swipe 540 1300 540 200 220"); time.sleep(1.1)
    home(1.5); sh("am force-stop com.foxdebug.acode"); ev("7: editor off"); sh("cmd statusbar expand-settings"); time.sleep(2); pic("tiles"); ev("7: tiles"); press("Airplane mode.*"); time.sleep(1); demo("network -e wifi hide -e mobile hide -e airplane show"); time.sleep(1); ev("7: airplane"); pic("air"); sh("cmd statusbar collapse"); time.sleep(1.5)
    r = sh("ping -c 1 -W 2 8.8.8.8 2>&1"); ev("7: no net", ping=r[-120:]); find_icon(); time.sleep(4); ev("7: opens", total=total()); put("150"); time.sleep(2); ev("7: works", total=total()); pic("offline")


def editor():
    sh("monkey -p com.foxdebug.acode -c android.intent.category.LAUNCHER 1"); time.sleep(16); pic("editor_again")


def yours():
    """One changed line of style.css, and the app has another colour."""
    sh("cmd connectivity airplane-mode disable"); demo(); editor(); ev("8: editor"); tap(60, 187, 2); tap(330, 985, 2.5); ev("8: style"); line(1); ev("8: typing"); typ("⇥←←←⌫⌫⌫⌫⌫⌫ffb35c"); time.sleep(.8); ev("8: typed"); save(); time.sleep(1); play(4); ev("8: orange", total=total()); pic("orange"); time.sleep(2); back(3)


def check():
    tap(60, 187, 2); ev("c: side"); tap(385, 540, 2.5); ev("c: file"); tap(907, 187, 1, hold=1100); time.sleep(5); ev("c: result", score=[x[0] for x in names(False) if " of 7" in x[0]]); pic("check"); time.sleep(2); sh("input swipe 500 1900 500 1000 600"); time.sleep(3); ev("c: end"); pic("check2")


def find_icon():
    if not find("Kharcha", 3):
        sh("input swipe 900 1200 150 1200 250"); time.sleep(1.5)
    press("Kharcha", pause=.5)


if __name__ == "__main__":
    before(); rec = begin()
    try:
        ready(); s1(); s2(); s3(); s4(); s5(); install(); offline(); yours(); check()
    finally:
        end(rec)
