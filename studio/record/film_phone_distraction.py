"""Films the lesson 'Build a focus coach with me' on a real Windows computer (film-windows.yml). This computer has no webcam, so the sample video of the kit takes its place. The video says so."""
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import win  # noqa: E402
from win import command, edit_to, editor, event, gone, key, same, shot, u, window, write  # noqa: E402

KIT, FILE, COACH = "phone-distraction/build_it", "my_focus.py", "My focus coach"
STEP = {p.stem[4]: p.read_text(encoding="utf-8") for p in (win.ROOT / "projects" / KIT / "steps").glob("step*.py")}


def see(name, wait):
    event(name)
    shot(name.replace(": ", "_").replace(" ", "_"))
    time.sleep(wait)


def phone(name, timeout):
    """Waits for the practice phone. Nobody clicks it."""
    begin = time.time()
    while not u.FindWindowW(None, "Practice phone"):
        if time.time() - begin > timeout:
            shot("problem")
            raise SystemExit("the phone did not come")
        time.sleep(.05)
    time.sleep(1.2)
    see(f"{name}: phone", 1)


def run(name, seconds, message=False):
    """Starts the program, looks at the picture window, and stops it with Q."""
    command("python my_focus.py", name)
    window(COACH, 90)
    event(f"{name}: window")
    begin = time.time()
    if message:
        phone(name, 40)
    time.sleep(max(1, seconds - (time.time() - begin)))
    see(f"{name}: seen", 1)
    window(COACH)
    win.click(700, 500)
    key("q", .5)
    gone(COACH)
    event(f"{name}: closed")
    if message:
        window("Practice phone")
        key("alt+f4" if "f4" in win.VK else "esc", .2)
        subprocess.run(["taskkill", "/F", "/FI", "WINDOWTITLE eq Practice phone"], capture_output=True)
    time.sleep(1)


def step(n):
    editor()
    event(f"{n}: typing")
    edit_to(FILE, STEP[n])
    event(f"{n}: typed")
    time.sleep(1.2)


def start_here():
    """The folder in the Explorer, and a double click on start_here.bat."""
    env = {k: v for k, v in win.os.environ.items() if k != "CI"}
    subprocess.Popen(["explorer", str(win.WORK)])
    time.sleep(5)
    see("0: folder", 3)
    subprocess.Popen(["cmd", "/c", "start", "Get ready", "cmd", "/c", "start_here.bat"], cwd=win.WORK, env=env)
    time.sleep(2)
    event("0: start")
    begin = time.time()
    while not (win.WORK / "yolo26s.pt").exists() and time.time() - begin < 120:
        time.sleep(1)
    time.sleep(16)
    see("0: ready", 5)
    key("enter", 1.5)
    subprocess.run(["taskkill", "/F", "/FI", "WINDOWTITLE eq Get ready*"], capture_output=True)
    kind = win.ctypes.WINFUNCTYPE(win.ctypes.c_bool, win.ctypes.c_void_p, win.ctypes.c_void_p)

    def close(h, _):
        b = win.ctypes.create_unicode_buffer(200)
        u.GetWindowTextW(win.ctypes.c_void_p(h), b, 200)
        if "File Explorer" in b.value:
            u.PostMessageW(win.ctypes.c_void_p(h), 0x10, 0, 0)
        return True
    u.EnumWindows(kind(close), 0)
    time.sleep(1.5)


def lesson():
    code = win.WORK / FILE
    start_here()
    # the finished coach: the opening of the video
    code.write_text(STEP["5"], encoding="utf-8")
    run("a", 24, message=True)
    code.unlink()
    time.sleep(1.5)
    # 1 see
    command("code my_focus.py", "1n")
    time.sleep(5)
    editor()
    event("1: typing")
    write(STEP["1"].rstrip("\n"))
    same(FILE, STEP["1"])
    event("1: typed")
    run("1", 16)
    step("2")
    run("2", 16)
    # 3 the seconds, and the mistake: they start again and again
    step("3")
    run("3", 27)
    step("4")
    run("4", 20)
    step("5")
    run("5", 24, message=True)
    key("f10", 1)
    command("python check_me.py", "c")
    time.sleep(8)
    see("c: result", 9)
    key("f10", 1)
    r = subprocess.run([sys.executable, "check_me.py"], cwd=win.WORK, capture_output=True, text=True, encoding="utf-8")
    if "6 of 7" not in r.stdout:
        raise SystemExit("the work of this take is not right:\n" + r.stdout)
    # the own camera: only one line changes
    editor()
    event("6: typing")
    edit_to(FILE, STEP["5"].replace('Camera("sample.mp4")', "Camera(0)"))
    see("6: typed", 4)


if __name__ == "__main__":
    win.film("pfa_phone_distraction", KIT, r"C:\focus", lesson, FILE)
