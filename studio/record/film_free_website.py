"""Films the lesson 'Free website in one evening' on a real Windows computer (film-windows.yml): an empty index.html, every line typed, VS Code on the left, the real browser on the right."""
import ctypes
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from PIL import ImageGrab

sys.path.insert(0, str(Path(__file__).parent))
import win  # noqa: E402
from win import click, command, edit_to, editor, event, key, same, shot, terminal, u, write  # noqa: E402

KIT, FILE = "evening-website/build_it", "my_site/index.html"
STEP = {p.stem[4]: p.read_text(encoding="utf-8") for p in (win.ROOT / "projects" / KIT / "steps").glob("step?_[!c]*.html")}
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
SPLIT = 1040                                                  # VS Code from 0 to here, the browser from here to 1920


def find(words):
    out, kind = [], ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)

    def one(h, _):
        b = ctypes.create_unicode_buffer(300)
        u.GetWindowTextW(ctypes.c_void_p(h), b, 300)
        if u.IsWindowVisible(ctypes.c_void_p(h)) and words in b.value:
            out.append(h)
            words or print(h, repr(b.value))
        return True
    u.EnumWindows(kind(one), 0)
    return out


def place(words, x, w):
    for h in find(words):
        h = ctypes.c_void_p(h)
        u.ShowWindow(h, 9)
        time.sleep(.3)
        u.MoveWindow(h, x - 7, 0, w + 14, 1047, True)          # Windows keeps 7 invisible points around a window
        time.sleep(.5)


def page():
    """Into the browser."""
    click(1880, 1010)


def zoom(n=2):
    page()
    for _ in range(n):
        key("ctrl+plus", .3)


def reload(name, wait=2.2):
    page()
    event(f"{name}: reload")
    key("f5", .2)
    time.sleep(wait)
    event(f"{name}: seen")
    shot(name)


def glass(tries=10):
    """Where is the dial? The red needle and the amber glass are found by their colours."""
    im = ImageGrab.grab().convert("RGB")
    px = im.load()
    red = [(x, y) for x in range(SPLIT + 10, 1900, 1) for y in range(120, 1000, 3) if px[x, y][0] > 200 and px[x, y][1] < 60 and px[x, y][2] < 50]
    if len(red) < 15:
        if tries:
            time.sleep(.5)
            return glass(tries - 1)
        shot("problem")
        raise SystemExit("no needle on the page")
    nx, low = sorted(x for x, _ in red)[len(red) // 2], max(y for _, y in red)
    amber = [x for x in range(SPLIT + 10, 1900) if px[x, low - 60][0] > 200 and px[x, low - 60][1] > 130 and px[x, low - 60][2] < 210]
    if len(amber) < 300 and tries:
        time.sleep(.5)
        return glass(tries - 1)
    return nx, low + 34, min(amber), max(amber)


def turn(name, to, sec=3.0):
    """Takes the knob with the mouse and turns to a place between 0 and 1."""
    x, y, a, b = glass()
    goal = a + (b - a) * (.09 + .82 * to)
    u.SetCursorPos(int(x), int(y))
    time.sleep(.6)
    event(f"{name}: turn", to=to)
    u.mouse_event(2, 0, 0, 0, 0)
    n = int(sec * 40)
    for i in range(1, n + 1):
        t = i / n
        t = t * t * (3 - 2 * t)
        u.SetCursorPos(int(x + (goal - x) * t), int(y))
        time.sleep(sec / n)
    u.mouse_event(4, 0, 0, 0, 0)
    event(f"{name}: turned", to=to)
    time.sleep(1.6)


def go(url, name):
    page()
    key("ctrl+l", .4)
    write(url)
    time.sleep(.3)
    key("enter", .2)
    time.sleep(2.5)
    event(f"{name}: page")
    shot(name)


def step(n, name=None, target=None):
    editor()
    event(f"{name or n}: typing")
    edit_to(FILE, target or STEP[n])
    event(f"{name or n}: typed")
    time.sleep(1.2)


def double_click(name, n=2):
    """What a double click on index.html does."""
    event(f"{name}: open")
    subprocess.Popen([EDGE, (win.WORK / FILE).as_uri()])        # this rented computer has no program chosen for .html
    for _ in range(40):
        time.sleep(.5)
        if find("Edge"):
            break
    else:
        print("WINDOWS", find(""), flush=True); shot("problem")
        raise SystemExit("no browser")
    time.sleep(2)
    place("Edge", SPLIT, 1920 - SPLIT)
    time.sleep(1)
    zoom(n)
    time.sleep(1)
    event(f"{name}: seen")
    shot(name)


def close():
    subprocess.run(["taskkill", "/IM", "msedge.exe"], capture_output=True)
    time.sleep(1.5)
    subprocess.run(["taskkill", "/F", "/T", "/IM", "msedge.exe"], capture_output=True)
    time.sleep(1)


def answered(url="http://127.0.0.1:8000/", limit=20):
    a = time.time()
    while time.time() - a < limit:
        try:
            urllib.request.urlopen(url, timeout=2)
            return
        except OSError:
            time.sleep(.3)
    shot("problem")
    raise SystemExit("serve.py does not answer")


def lesson():
    code = win.WORK / FILE
    place("Visual Studio Code", 0, SPLIT)
    # the finished page: the opening of the video
    code.write_text(STEP["6"], encoding="utf-8")
    double_click("a")
    turn("a", 1, 3.5)
    time.sleep(1.5)
    turn("a2", 0, 3)
    page()
    key("end", 1)
    shot("a_picture")
    event("a: picture")
    time.sleep(3)
    code.unlink()
    time.sleep(1)
    # 1 an empty file, the first page
    command("code my_site\\index.html", "1n")
    time.sleep(5)
    editor()
    event("1: typing")
    write(STEP["1"].rstrip("\n"))
    same(FILE, STEP["1"])
    event("1: typed")
    time.sleep(1.5)
    close()
    double_click("1", 0)
    time.sleep(5)
    # one changed word: save, F5
    step("1", "1b", STEP["1"].replace("old radios", "very old radios"))
    reload("1b")
    time.sleep(4)
    step("1", "1c")
    # 2 facts, 3 the look, 4 the dial
    step("2")
    reload("2")
    time.sleep(5)
    step("3")
    reload("3")
    time.sleep(6)
    step("4")
    reload("4")
    time.sleep(3)
    turn("4", .5, 2.5)
    event("4: between")
    shot("between")
    time.sleep(2.5)
    turn("4b", 1, 2)
    time.sleep(2)
    turn("4c", 0, 2)
    # 5 a picture: on Windows all is well
    step("5")
    reload("5")
    key("end", 1)
    event("5: picture")
    shot("5_picture")
    time.sleep(6)
    # the same page, as GitHub shows it
    command("python serve.py", "s")
    answered()
    time.sleep(1.5)
    go("localhost:8000", "s")
    zoom()
    key("end", 1)
    event("s: gone")
    shot("s_gone")
    time.sleep(8)
    # 6 the repair
    step("6")
    reload("6")
    key("end", 1)
    event("6: back")
    shot("6_back")
    time.sleep(5)
    terminal()
    key("ctrl+c", 1.5)
    # the checker
    key("f10", 1)                                              # the terminal as high as the window
    command("python check_me.py", "c")
    time.sleep(3)
    event("c: result")
    shot("c")
    time.sleep(9)
    terminal()
    key("f10", 1)
    # our real files on GitHub, as everybody sees them
    go("github.com/compukidsdgp-creator/pythonforai/tree/main/projects/evening-website/build_it/my_site", "g")
    time.sleep(9)
    event("g: files")
    shot("g")
    time.sleep(2)


def settings():
    """The browser without its first questions. Other films use it, too."""
    import winreg
    win.VK.update(plus=0xBB, f5=0x74)
    for k in (r"Microsoft\Edge", r"Google\Chrome"):
        with winreg.CreateKey(winreg.HKEY_LOCAL_MACHINE, "SOFTWARE\\Policies\\" + k) as h:
            for n, v in (("HideFirstRunExperience", 1), ("HideRestoreDialogEnabled", 1), ("DefaultBrowserSettingEnabled", 0), ("ShowRecommendationsEnabled", 0), ("HubsSidebarEnabled", 0), ("NewTabPageContentEnabled", 0), ("PasswordManagerEnabled", 0)):
                winreg.SetValueEx(h, n, 0, winreg.REG_DWORD, v)
    import webbrowser
    for _ in range(2):
        webbrowser.open("https://github.com/compukidsdgp-creator/pythonforai")
        time.sleep(12)
        close()


if __name__ == "__main__":
    settings()
    win.film("pfa_free_website", KIT, "C:/website", lesson, FILE)
