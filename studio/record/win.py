"""Tools for filming a lesson on a real Windows computer (film-windows.yml): keyboard, mouse, VS Code, the film itself and its log. Used by film_upi_scams.py and later films."""
import ctypes
import difflib
import json
import os
import random
import shutil
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import sounddevice as sd

ROOT = Path(__file__).resolve().parents[2]
sys.stdout.reconfigure(encoding="utf-8")
u = ctypes.windll.user32
u.SetProcessDPIAware()
rnd = random.Random(3)
LOG = {"when": time.strftime("%Y-%m-%d"), "events": []}
OUT = WORK = None                                              # set by film()


# ---- keyboard and mouse
class KI(ctypes.Structure):
    _fields_ = [("wVk", ctypes.c_ushort), ("wScan", ctypes.c_ushort), ("dwFlags", ctypes.c_ulong), ("time", ctypes.c_ulong), ("dwExtraInfo", ctypes.c_size_t)]


class IN(ctypes.Structure):
    class _U(ctypes.Union):
        _fields_ = [("ki", KI), ("pad", ctypes.c_byte * 32)]
    _anonymous_ = ("u",)
    _fields_ = [("type", ctypes.c_ulong), ("u", _U)]


def send(vk=0, scan=0, flags=0):
    i = IN(type=1)
    i.ki = KI(vk, scan, flags, 0, 0)
    u.SendInput(1, ctypes.byref(i), ctypes.sizeof(IN))


VK = {"ctrl": 0x11, "shift": 0x10, "alt": 0x12, "enter": 0x0D, "tab": 0x09, "home": 0x24, "end": 0x23, "up": 0x26, "down": 0x28, "esc": 0x1B, "back": 0x08, "del": 0x2E, "f7": 0x76, "f8": 0x77, "f9": 0x78, "f10": 0x79, "f12": 0x7B}


def key(combo, pause=.35):
    ks = [VK.get(k) or ord(k.upper()) for k in combo.split("+")]
    for k in ks:
        send(vk=k)
        time.sleep(.02)
    for k in reversed(ks):
        send(vk=k, flags=2)
        time.sleep(.02)
    time.sleep(pause)


def write(text, speed=1.0):
    """Types like a person, a little uneven."""
    for n, line in enumerate(text.split("\n")):
        if n:
            key("enter", .2)
        lead = len(line) - len(line.lstrip(" "))
        for j, c in enumerate(line):
            units = c.encode("utf-16-le")
            for a in range(0, len(units), 2):
                code = int.from_bytes(units[a:a + 2], "little")
                send(scan=code, flags=4)
                send(scan=code, flags=4 | 2)
            time.sleep(.01 if j < lead else rnd.uniform(.035, .085) / speed)


T0 = 0.0


def now():
    return round(time.time() - T0, 2)


def event(name, **k):
    LOG["events"].append(dict(t=now(), name=name, **k))
    print(now(), name, k, flush=True)


def shot(name):
    from PIL import ImageGrab
    im = ImageGrab.grab().convert("RGB")
    LOG["size"] = im.size
    im.resize((960, 540)).save(OUT / f"look_{name}.jpg", quality=70)


# ---- VS Code
def goto(line):
    key("ctrl+g", .3)
    write(str(line), 3)
    key("enter", .3)


def add_after(line, text):
    goto(line)
    key("end", .3)
    key("enter", .35)
    write(text)


def replace(line, text, count=1):
    goto(line)                                                 # the cursor stands in front of the spaces
    for _ in range(count - 1):
        key("shift+down", .08)
    key("shift+end", .5)
    write(text)


def click(x, y):
    u.SetCursorPos(x, y)
    time.sleep(.15)
    u.mouse_event(2, 0, 0, 0, 0)
    u.mouse_event(4, 0, 0, 0, 0)
    time.sleep(.25)
    u.SetCursorPos(1905, 700)


def editor():
    click(1000, 1000)
    key("f7", .5)


def terminal():
    click(1000, 1000)
    key("f8", .6)


def command(text, name=None, clear=True):
    """Types a command in the terminal and starts it."""
    terminal()
    if clear:
        write("cls\n", 3)
        time.sleep(.5)
    write(text)
    if name:
        event(f"{name}: run")
    key("enter")


def saved(file):
    editor()
    key("ctrl+s", .6)
    time.sleep(.4)
    return (WORK / file).read_text(encoding="utf-8").replace("\r\n", "\n")


def edit_to(file, target):
    """Types only what is different between the file and the target, from top to bottom, like a person who follows the video."""
    a, b, moved = saved(file).rstrip("\n").split("\n"), target.rstrip("\n").split("\n"), 0
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        new = "\n".join(b[j1:j2])
        if op == "insert" and i1 + moved == 0:
            goto(1)
            write(new + "\n")
        elif op == "insert":
            add_after(i1 + moved, new)
        elif op == "replace":
            replace(i1 + moved + 1, new, i2 - i1)
        elif op == "delete":
            goto(i1 + moved + 1)
            for _ in range(i2 - i1):
                key("shift+down", .08)
            key("back", .4)
        moved += (j2 - j1) - (i2 - i1)
        if op != "equal":
            time.sleep(.5)
    same(file, target)


def same(file, target):
    code, lines = saved(file), lambda t: [x.rstrip() for x in t.splitlines() if x.strip()]
    event("saved", code=code)
    if lines(code) != lines(target):                           # a key was lost: this take is of no use
        raise SystemExit(f"{file} is not what the student gets:\n{code}")


def window(title, timeout=40):
    """Waits for a window with exactly this title and brings it to the front."""
    begin = time.time()
    while time.time() - begin < timeout:
        h = u.FindWindowW(None, title)
        if h and u.IsWindowVisible(h):
            u.SetForegroundWindow(h)
            time.sleep(.4)
            return h
        time.sleep(.1)
    shot("problem")
    raise SystemExit(f"no window: {title}")


def gone(title, timeout=15):
    begin = time.time()
    while u.FindWindowW(None, title) and time.time() - begin < timeout:
        time.sleep(.1)


def vs_code_settings():
    cfg = Path(os.environ["APPDATA"]) / "Code/User"
    cfg.mkdir(parents=True, exist_ok=True)
    (cfg / "settings.json").write_text(json.dumps({
        "workbench.colorTheme": "Default Dark Modern", "editor.fontSize": 27, "editor.lineHeight": 1.5, "terminal.integrated.fontSize": 23, "terminal.integrated.lineHeight": 1.25, "terminal.integrated.gpuAcceleration": "off",
        "editor.minimap.enabled": False, "breadcrumbs.enabled": False, "workbench.startupEditor": "none", "security.workspace.trust.enabled": False, "update.mode": "none", "telemetry.telemetryLevel": "off", "workbench.tips.enabled": False,
        "html.autoClosingTags": False, "editor.autoSurround": "never", "html.autoCreateQuotes": False, "editor.linkedEditing": False, "editor.autoClosingBrackets": "never", "editor.autoClosingQuotes": "never", "editor.autoIndent": "none", "editor.quickSuggestions": {"other": "off", "comments": "off", "strings": "off"}, "editor.suggestOnTriggerCharacters": False, "editor.wordBasedSuggestions": "off",
        "editor.parameterHints.enabled": False, "extensions.ignoreRecommendations": True, "workbench.activityBar.location": "hidden", "workbench.statusBar.visible": False, "window.commandCenter": False, "workbench.layoutControl.enabled": False, "chat.commandCenter.enabled": False, "chat.disableAIFeatures": True,
        "workbench.secondarySideBar.defaultVisibility": "hidden", "editor.scrollBeyondLastLine": False, "editor.renderLineHighlight": "all", "editor.unicodeHighlight.ambiguousCharacters": False, "editor.unicodeHighlight.nonBasicASCII": False, "editor.stickyScroll.enabled": False, "window.menuBarVisibility": "compact",
        "terminal.integrated.stickyScroll.enabled": False, "terminal.integrated.shellIntegration.enabled": False, "terminal.integrated.enableMultiLinePasteWarning": "never", "terminal.integrated.defaultProfile.windows": "Command Prompt", "terminal.integrated.env.windows": {"PYTHONUTF8": "1"}, "workbench.editor.showTabs": "single", "workbench.sideBar.location": "left", "git.enabled": False, "terminal.integrated.commandsToSkipShell": ["workbench.action.closeSidebar", "workbench.action.focusActiveEditorGroup", "workbench.action.terminal.focus", "workbench.action.toggleMaximizedPanel", "workbench.action.terminal.new"]}), encoding="utf-8")


    (cfg / "keybindings.json").write_text(json.dumps([{"key": "f7", "command": "workbench.action.focusActiveEditorGroup"}, {"key": "f8", "command": "workbench.action.terminal.focus"}, {"key": "f9", "command": "workbench.action.closeSidebar"}, {"key": "f10", "command": "workbench.action.toggleMaximizedPanel"}, {"key": "f12", "command": "workbench.action.terminal.new"}]), encoding="utf-8")


def close_strangers():
    """Messages of this rented computer about its own memory: nothing of ours."""
    subprocess.run(["taskkill", "/F", "/IM", "SystemPropertiesAdvanced.exe"], capture_output=True)
    subprocess.run(["taskkill", "/F", "/IM", "SystemPropertiesPerformance.exe"], capture_output=True)


def helpers_first():
    """The recording costs time that a student does not lose: the AI goes before the camera. Also says which program is busy. Start it in a thread."""
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "psutil"], check=True)
    import psutil
    seen, last = {}, time.time()
    while True:
        busy = []
        for p in psutil.process_iter(["name"]):
            try:
                n = (p.info["name"] or "").lower()
                if p.pid not in seen:
                    seen[p.pid] = p
                    p.cpu_percent()
                    if p.pid != os.getpid() and ("ollama" in n or "llama" in n):
                        p.nice(psutil.HIGH_PRIORITY_CLASS)
                busy.append((seen[p.pid].cpu_percent(), n))
            except psutil.Error:
                pass
        if time.time() - last > 15:
            print("   busy", now(), [f"{n} {c:.0f}" for c, n in sorted(busy, reverse=True) if "idle" not in n][:5], flush=True)
            last = time.time()
        time.sleep(1.5)


def film(video, kit, work, lesson, final_file):
    """Copies the kit, opens VS Code as large as the screen, films the lesson and saves film.mp4 and log.json."""
    global OUT, WORK, T0
    OUT, WORK = ROOT / "studio/film" / video, Path(work)
    OUT.mkdir(parents=True, exist_ok=True)
    LOG["events"].clear()
    for k in ("CI", "GITHUB_ACTIONS"):                         # in the film this is a computer at home: send.py asks for that
        os.environ.pop(k, None)
    subprocess.run(["taskkill", "/F", "/T", "/IM", "Code.exe"], capture_output=True)     # a take before this one
    time.sleep(3)
    shutil.rmtree(WORK, ignore_errors=True)
    shutil.copytree(ROOT / "projects" / kit, WORK, ignore=shutil.ignore_patterns("tests", "pytest.ini", "__pycache__"), dirs_exist_ok=True)
    vs_code_settings()
    subprocess.run(["tzutil", "/s", "India Standard Time"])
    subprocess.Popen([r"C:\Program Files\Microsoft VS Code\Code.exe", str(WORK)], env={**os.environ, "PATH": r"C:\Program Files\Microsoft VS Code\bin;" + os.environ["PATH"], "TZ": ""})
    time.sleep(20)
    close_strangers()
    kind = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)

    def big(h, _):
        b = ctypes.create_unicode_buffer(200)
        u.GetWindowTextW(ctypes.c_void_p(h), b, 200)
        if u.IsWindowVisible(ctypes.c_void_p(h)) and "Visual Studio Code" in b.value:
            u.ShowWindow(ctypes.c_void_p(h), 3)
            u.SetForegroundWindow(ctypes.c_void_p(h))
        return True
    u.EnumWindows(kind(big), 0)
    time.sleep(2)
    click(1000, 400)
    key("f9", 1)                                               # the file list away, more room for the code
    terminal()
    time.sleep(4)
    write("cls\n", 3)
    key("f9", 1)
    shot("0")
    movie = OUT / "film.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "warning", "-f", "dshow", "-rtbufsize", "200M", "-i", "audio=CABLE Output (VB-Audio Virtual Cable)", "-f", "gdigrab", "-framerate", "15", "-i", "desktop",
                           "-map", "1:v", "-map", "0:a", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "23", "-g", "30", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", str(movie)], stdin=subprocess.PIPE)
    time.sleep(4)
    T0 = time.time() + 1
    event("beep")
    sd.play(np.concatenate([np.zeros(48000), .4 * np.sin(2 * np.pi * 1000 * np.arange(9600) / 48000), np.zeros(4800)]).astype("float32"), 48000)     # sets picture, sound and this log to one clock
    sd.wait()
    time.sleep(1.5)
    try:
        lesson()
        event("the end")
    finally:
        ff.communicate(b"q", timeout=90)
        shot("last")
        LOG["final_code"] = (WORK / final_file).read_text(encoding="utf-8") if (WORK / final_file).exists() else ""
        (OUT / "log.json").write_text(json.dumps(LOG, ensure_ascii=False, indent=1), encoding="utf-8")
        print(LOG["final_code"])
    small = OUT / "small.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(movie), "-c:v", "libx264", "-preset", "medium", "-crf", "24", "-g", "30", "-pix_fmt", "yuv420p", "-c:a", "copy", str(small)], check=True)
    small.replace(movie)
