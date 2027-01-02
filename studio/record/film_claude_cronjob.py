"""Films the lesson 'Build a night watch with me' on a real Windows computer (film-windows.yml): three practice websites that are broken on camera, then a real bell for night-kit.yml on GitHub. The token is in the environment and is never shown."""
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import film_free_website as web  # noqa: E402
import win  # noqa: E402
from win import command, edit_to, editor, event, key, same, shot, terminal, u, window, write  # noqa: E402

KIT, FILE = "night-shift/build_it", "my_watch.py"
STEP = {p.stem[4]: p.read_text(encoding="utf-8") for p in (win.ROOT / "projects" / KIT / "steps").glob("step*.py")}
REPO = "compukidsdgp-creator/pythonforai"
PAGE = f"https://github.com/{REPO}/actions/workflows/night-kit.yml"
SITES, STATES = ("shop", "school", "blog"), ("Fine", "For sale", "No answer")


def see(name, wait, **k):
    event(name, **k)
    shot(name.replace(": ", "_").replace(" ", "_"))
    time.sleep(wait)


def press(site, state):
    """A click on a button of the practice internet."""
    h = win.ctypes.c_void_p(window("Practice internet"))
    p = win.ctypes.wintypes.POINT(0, 0)
    u.ClientToScreen(h, win.ctypes.byref(p))
    x, y = p.x + 28 + STATES.index(state) * 184 + 87, p.y + 50 + SITES.index(site) * 128 + 79
    u.SetCursorPos(x - 120, y + 40)
    time.sleep(.4)
    win.click(x, y)
    event("press", site=site, state=state)
    time.sleep(1.5)


def messages():
    boxes = sorted(Path(tempfile.gettempdir()).glob("tmp*/inbox.txt"), key=lambda p: p.stat().st_mtime)
    return [json.loads(x)[1] for x in boxes[-1].read_text(encoding="utf-8").splitlines()] if boxes else []


def put_away():
    subprocess.run(["taskkill", "/F", "/FI", "WINDOWTITLE eq Practice phone"], capture_output=True)
    for b in Path(tempfile.gettempdir()).glob("tmp*/inbox.txt"):
        b.unlink(missing_ok=True)
    time.sleep(1)


def run(name, wait=5, phone=None):
    """phone: the messages that must be there at the end."""
    command("python my_watch.py", name)
    time.sleep(3.5)
    if phone:
        begin = time.time()
        while len(messages()) < len(phone):
            if time.time() - begin > 25:
                shot("problem")
                raise SystemExit("no message came")
            time.sleep(.05)
        event(f"{name}: sent")
        time.sleep(2.5)
    see(f"{name}: seen", wait, messages=messages())
    if messages() != (phone or []):
        raise SystemExit(f"{messages()} is another story")


def step(n):
    editor()
    event(f"{n}: typing")
    edit_to(FILE, STEP[n])
    event(f"{n}: typed")
    time.sleep(1.2)


def close(part):
    kind = win.ctypes.WINFUNCTYPE(win.ctypes.c_bool, win.ctypes.c_void_p, win.ctypes.c_void_p)

    def one(h, _):
        b = win.ctypes.create_unicode_buffer(300)
        u.GetWindowTextW(win.ctypes.c_void_p(h), b, 300)
        if part in b.value:
            u.PostMessageW(win.ctypes.c_void_p(h), 0x10, 0, 0)
        return True
    u.EnumWindows(kind(one), 0)


def browser(url, width):
    subprocess.Popen([web.EDGE, "--new-window", url])
    begin = time.time()
    while not web.find("Edge"):
        if time.time() - begin > 30:
            shot("problem")
            raise SystemExit("no browser")
        time.sleep(.5)
    time.sleep(3)
    web.place("Edge", 0, width)
    time.sleep(1.5)


def start_here():
    env = {k: v for k, v in win.os.environ.items() if k not in ("CI", "GH_TOKEN")}
    subprocess.Popen(["explorer", str(win.WORK)])
    time.sleep(5)
    see("0: folder", 3)
    subprocess.Popen(["cmd", "/c", "start", "Get ready", "cmd", "/c", "start_here.bat"], cwd=win.WORK, env=env)
    time.sleep(2)
    event("0: start")
    time.sleep(13)
    see("0: ready", 5)
    key("enter", 1.5)
    subprocess.run(["taskkill", "/F", "/FI", "WINDOWTITLE eq Get ready*"], capture_output=True)
    close("File Explorer")
    time.sleep(1.5)


def lesson():
    code, memory = win.WORK / FILE, win.WORK / "yesterday.txt"
    start_here()
    command("python practice_web.py", "0w")
    window("Practice internet", 30)
    time.sleep(1.5)
    see("0w: seen", 3)
    terminal()                                                 # the keyboard was in the window of the practice internet
    key("f12", 4)
    shot("0w_second")
    # the finished watch: the opening of the video
    code.write_text(STEP["5"], encoding="utf-8")
    press("shop", "For sale")
    run("a", 6, ["Problem: Shop"])
    put_away()
    press("shop", "Fine")
    code.unlink()
    memory.unlink()
    time.sleep(1)
    # 1 one website, 2 the list
    command("code my_watch.py", "1n")
    time.sleep(5)
    editor()
    event("1: typing")
    write(STEP["1"].rstrip("\n"))
    same(FILE, STEP["1"])
    event("1: typed")
    run("1", 4)
    step("2")
    run("2", 4)
    # the shop is gone, and the number says that all is fine
    press("shop", "For sale")
    browser("http://127.0.0.1:8000/shop", 1260)
    see("2: page", 5)
    web.close()
    run("2b", 6)
    step("3")
    run("3", 5)
    # a website that does not answer at all
    press("school", "No answer")
    run("3b", 8)
    step("4")
    run("4", 5)
    step("5")
    run("5", 6, ["Problem: Shop", "Problem: School"])
    put_away()
    run("5b", 6)                                               # the next morning: nothing new, so no message
    key("f10", 1)
    command("python check_me.py", "c")
    time.sleep(6)
    see("c: result", 9)
    key("f10", 1)
    r = subprocess.run([sys.executable, "check_me.py"], cwd=win.WORK, capture_output=True, text=True, encoding="utf-8")
    if "6 of 7" not in r.stdout:
        raise SystemExit("the work of this take is not right:\n" + r.stdout)
    # 6 the bell: our public repository has the same program, with our own websites
    close("Practice internet")
    time.sleep(1)
    command("code sites.csv", "6s")
    time.sleep(4)
    editor()
    event("6: typing")
    edit_to("sites.csv", (win.ROOT / "projects/night-shift/sites_own.csv").read_text(encoding="utf-8"))
    event("6: typed")
    run("6", 6)
    command("code night.yml", "6y")
    time.sleep(4)
    see("6: file", 8)
    key("f10", 1)
    command(f"python ring.py {REPO} night-kit.yml", "6r")
    time.sleep(12)
    see("6: rang", 5)
    key("f10", 1)
    browser(PAGE, 1920)
    web.zoom(2)
    time.sleep(4)
    see("6: page", 28)
    key("f5", 5)
    see("6: green", 8)
    import urllib.request
    with urllib.request.urlopen(urllib.request.Request(f"https://api.github.com/repos/{REPO}/actions/workflows/night-kit.yml/runs?per_page=1", headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"]}), timeout=30) as r:
        last = json.load(r)["workflow_runs"][0]
    event("github", created=last["created_at"], started=last["run_started_at"], ended=last["updated_at"], result=last["conclusion"])
    if last["conclusion"] != "success":
        raise SystemExit("the run on GitHub is " + str(last["conclusion"]))
    web.close()


if __name__ == "__main__":
    import ctypes.wintypes  # noqa: F401
    web.settings()
    os.environ.pop("GITHUB_ACTIONS", None)                     # in the film this is a computer at home
    win.film("pfa_claude_cronjob", KIT, r"C:\night", lesson, FILE)
