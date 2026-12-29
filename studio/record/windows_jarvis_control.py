"""Records Jarvis' hands on a real Windows computer (record-windows.yml): the desktop before and after every command.
The commands are typed. Every window on the pictures was opened by hands.py. The files are our own samples."""
import ctypes
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PRO, OUT = ROOT / "projects/jarvis-control", ROOT / "studio/screens/pfa_jarvis_control"
sys.path.insert(0, str(PRO))
sys.stdout.reconfigure(encoding="utf-8")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")                 # GitHub's computer has no speaker
import hands  # noqa: E402
import sample_files  # noqa: E402
from PIL import ImageGrab  # noqa: E402

shutil.rmtree(OUT, ignore_errors=True)
OUT.mkdir(parents=True)
u = ctypes.windll.user32
u.SetProcessDPIAware()
kind = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)


def windows():
    out = {}

    def one(h, _):
        if u.IsWindowVisible(ctypes.c_void_p(h)):
            b = ctypes.create_unicode_buffer(200)
            u.GetWindowTextW(ctypes.c_void_p(h), b, 200)
            if b.value:
                out[h] = b.value
        return True
    u.EnumWindows(kind(one), 0)
    return out


def shot(name):
    for _ in range(4):                                            # messages of this rented computer about its own memory, nothing of ours
        extra = {h for h, w in windows().items() if w in ("System Properties", "Performance Options", "Virtual Memory")}
        if not extra:
            break
        for h in extra:
            pid = ctypes.c_ulong()
            u.GetWindowThreadProcessId(ctypes.c_void_p(h), ctypes.byref(pid))
            subprocess.run(["taskkill", "/F", "/PID", str(pid.value)], capture_output=True)
        time.sleep(1.5)
    im = ImageGrab.grab().convert("RGB")
    im.save(OUT / f"{name}.jpg", quality=88)
    LOG["size"] = im.size
    print("shot", name, im.size, flush=True)


ps = lambda c: subprocess.run(["powershell", "-NoProfile", "-Command", c], capture_output=True, text=True)
LOG = {"when": time.strftime("%Y-%m-%d"), "steps": []}
print(ps("Set-DisplayResolution -Width 1920 -Height 1080 -Force").stderr[-300:])
LOG["samples"] = sample_files.make()
ps("(New-Object -ComObject Shell.Application).MinimizeAll()")
time.sleep(3)
u.SetCursorPos(1900, 700)
shot("desktop")
hands.APPS["क्रोम"] = (["cmd", "/c", "start", "chrome", "--no-first-run", "--no-default-browser-check", "--window-size=1500,900", "https://docs.python.org/3/"], [], [])      # the line of the lesson 'add your own app'
JOBS = [("calc", "कैलकुलेटर खोलो"), ("notepad", "नोटपैड खोलो"), ("paint", "पेंट खोलो"), ("list", "शॉपिंग लिस्ट खोलो"), ("resume", "मेरा रिज़्यूमे खोलो"), ("admit", "एडमिट कार्ड खोलो"),
        ("timetable", "टाइम टेबल दिखाओ"), ("folder", "डाउनलोड फ़ोल्डर खोलो"), ("documents", "डॉक्यूमेंट फ़ोल्डर खोलो"), ("music", "म्यूज़िक फ़ोल्डर खोलो"), ("song", "बारिश वाला गाना चलाओ"), ("stop", "गाना बंद करो"), ("delete", "पुरानी फ़ाइलें डिलीट करो"), ("chrome", "क्रोम खोलो")]
for name, said in JOBS:
    before, t = windows(), time.time()
    try:
        answer = hands.do(said)
    except Exception as e:
        answer = f"ERROR {type(e).__name__}: {e}"
    ms = round((time.time() - t) * 1000)
    playing = bool(hands.player.mixer and hands.player.mixer.music.get_busy())
    time.sleep(25 if name == "chrome" else 9 if name in ("resume", "admit", "calc") else 6)
    new = {h: w for h, w in windows().items() if h not in before}
    LOG["steps"].append(dict(name=name, said=said, answer=answer, ms=ms, new=list(new.values()), playing=playing))
    print(json.dumps(LOG["steps"][-1], ensure_ascii=False), flush=True)
    shot(name)
    for h in new:
        u.PostMessageW(ctypes.c_void_p(h), 0x10, 0, 0)            # close it again, politely
    time.sleep(2)
(OUT / "log.json").write_text(json.dumps(LOG, ensure_ascii=False, indent=1), encoding="utf-8")
