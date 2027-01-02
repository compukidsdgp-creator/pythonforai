"""Films the lesson 'Build a door guard with me' on a real Windows computer (film-windows.yml). This computer has no camera and no phone, so the sample video and the practice camera of the kit take their place. The video says so."""
import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import win  # noqa: E402
from win import command, edit_to, editor, event, gone, key, same, shot, u, window, write  # noqa: E402

KIT, FILE, GUARD = "person-alert/build_it", "my_guard.py", "My door guard"
STEP = {p.stem[4]: p.read_text(encoding="utf-8") for p in (win.ROOT / "projects" / KIT / "steps").glob("step*.py")}


def see(name, wait, **k):
    event(name, **k)
    shot(name.replace(": ", "_").replace(" ", "_"))
    time.sleep(wait)


def inbox():
    """The messages on the practice phone that runs now."""
    boxes = sorted(Path(tempfile.gettempdir()).glob("tmp*/inbox.txt"), key=lambda p: p.stat().st_mtime)
    return [json.loads(x) for x in boxes[-1].read_text(encoding="utf-8").splitlines()] if boxes else []


def put_away():
    subprocess.run(["taskkill", "/F", "/FI", "WINDOWTITLE eq Practice phone"], capture_output=True)
    for b in Path(tempfile.gettempdir()).glob("tmp*/inbox.txt"):
        shutil.rmtree(b.parent, ignore_errors=True)
    time.sleep(1)


def run(name, seconds, messages=None):
    """Starts the program, looks at the picture window, and stops it with Q. messages: how many must be on the phone at the end."""
    shutil.rmtree(win.WORK / "photos", ignore_errors=True)
    command("python my_guard.py", name)
    window(GUARD, 90)
    event(f"{name}: window")
    begin = time.time()
    if messages:
        while not inbox():
            if time.time() - begin > 25:
                shot("problem")
                raise SystemExit("no message came")
            time.sleep(.05)
        event(f"{name}: sent")
        time.sleep(2)
        see(f"{name}: phone", 1, when=inbox()[0][0])
    time.sleep(max(1, seconds - (time.time() - begin)))
    see(f"{name}: seen", 1.5, messages=len(inbox()) if messages else 0, photos=len(list((win.WORK / "photos").glob("*.jpg"))))
    if messages and not messages[0] <= len(inbox()) <= messages[1]:
        raise SystemExit(f"{len(inbox())} messages, this is another story")
    window(GUARD)
    win.click(700, 500)
    key("q", .5)
    gone(GUARD)
    event(f"{name}: closed")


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
    # the finished guard: the opening of the video
    code.write_text(STEP["5"], encoding="utf-8")
    run("a", 17, (1, 1))
    time.sleep(3)
    put_away()
    code.unlink()
    time.sleep(1.5)
    # 1 see
    command("code my_guard.py", "1n")
    time.sleep(5)
    editor()
    event("1: typing")
    write(STEP["1"].rstrip("\n"))
    same(FILE, STEP["1"])
    event("1: typed")
    run("1", 14)
    # 2 the photos
    step("2")
    run("2", 16)
    command(r"dir /b photos", "2d")
    time.sleep(3)
    see("2: files", 3)
    last = sorted((win.WORK / "photos").glob("*.jpg"))[-1].name
    command(rf"code photos\{last}", "2o")
    time.sleep(4)
    see("2: photo", 4)
    editor()
    key("ctrl+f4" if "f4" in win.VK else "ctrl+w", 1)
    command("code my_guard.py", clear=False)
    time.sleep(2)
    # 3 the message, and the flood
    step("3")
    run("3", 19, (16, 400))
    time.sleep(1)
    see("3: flood", 4, messages=len(inbox()))
    put_away()
    # 4 a pause, and the foot
    step("4")
    run("4", 14, (1, 1))
    see("4: foot", 4)
    put_away()
    # 5 a better photo
    step("5")
    run("5", 17, (1, 1))
    see("5: whole", 4)
    put_away()
    key("f10", 1)
    command("python check_me.py", "c")
    time.sleep(6)
    see("c: result", 9)
    key("f10", 1)
    r = subprocess.run([sys.executable, "check_me.py"], cwd=win.WORK, capture_output=True, text=True, encoding="utf-8")
    if "6 of 7" not in r.stdout:
        raise SystemExit("the work of this take is not right:\n" + r.stdout)
    # 6 the phone as the camera: the practice camera sends its pictures through the network, as the app does
    command("python practice_camera.py", "6p")
    time.sleep(5)
    see("6: camera on", 2)
    key("f12", 3)
    editor()
    event("6: typing")
    edit_to(FILE, STEP["5"].replace('"door.mp4"', '"http://127.0.0.1:8080/video"'))
    see("6: typed", 2)
    run("6", 17, (1, 1))
    see("6: whole", 4)
    put_away()


if __name__ == "__main__":
    win.film("pfa_person_alert", KIT, r"C:\guard", lesson, FILE)
