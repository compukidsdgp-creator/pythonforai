"""Films the lesson 'Build Jarvis with me' on a real Windows computer (film-windows.yml): an empty file in VS Code, every line typed, every run real, with the real sound.
The questions are our narrator's recordings, played into a virtual cable that is the microphone of this computer. What Whisper writes and what the AI answers is not prepared."""
import ctypes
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
import soundfile as sf

ROOT = Path(__file__).resolve().parents[2]
PRO, OUT, WORK = ROOT / "projects/jarvis-hindi", ROOT / "studio/film/pfa_jarvis", Path("C:/jarvis")
sys.path.insert(0, str(ROOT / "studio"))
sys.stdout.reconfigure(encoding="utf-8")
import clips  # noqa: E402

OUT.mkdir(parents=True, exist_ok=True)
LOG = {"when": time.strftime("%Y-%m-%d"), "events": []}
u = ctypes.windll.user32
u.SetProcessDPIAware()
rnd = random.Random(3)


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


VK = {"ctrl": 0x11, "shift": 0x10, "alt": 0x12, "enter": 0x0D, "tab": 0x09, "home": 0x24, "end": 0x23, "up": 0x26, "down": 0x28, "esc": 0x1B, "back": 0x08, "del": 0x2E, "f7": 0x76, "f8": 0x77}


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
            key("enter", .12)
        lead = len(line) - len(line.lstrip(" "))
        for j, c in enumerate(line):
            units = c.encode("utf-16-le")
            for a in range(0, len(units), 2):
                code = int.from_bytes(units[a:a + 2], "little")
                send(scan=code, flags=4)
                send(scan=code, flags=4 | 2)
            time.sleep(.01 if j < lead else rnd.uniform(.035, .085) / speed)


T0 = 0.0
now = lambda: round(time.time() - T0, 2)


def event(name, **k):
    LOG["events"].append(dict(t=now(), name=name, **k))
    print(now(), name, k, flush=True)


# ---- sound
LEVEL = []


def monitor():
    s = sd.InputStream(samplerate=16000, channels=1, blocksize=1600, dtype="float32", callback=lambda d, *_: LEVEL.append((time.time(), float(np.sqrt(np.mean(d ** 2))))))
    s.start()
    return s


loud = lambda since: [t for t, v in LEVEL if t > since and v > .004]


def wait_answer(name, timeout=150, quiet=2.2):
    """Waits until something is spoken and then silent again."""
    begin = time.time()
    while not loud(begin) and time.time() - begin < timeout:
        time.sleep(.1)
    if not loud(begin):
        event("no answer", of=name)
        return False
    first = loud(begin)[0]
    while time.time() - loud(begin)[-1] < quiet:
        time.sleep(.1)
    LOG["events"].append(dict(t=round(first - T0, 2), name=f"{name}: Jarvis starts to speak"))
    LOG["events"].append(dict(t=round(loud(begin)[-1] - T0, 2), name=f"{name}: Jarvis has spoken"))
    return True


def ask(name, text):
    k = clips.key("rohit", text)
    wav = WORK / f"{k}.wav"
    if not wav.exists():
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(ROOT / f"studio/voice/pfa_jarvis/{k}.opus"), "-ar", "48000", "-ac", "2", str(wav)], check=True)
    a, sr = sf.read(wav, dtype="float32")
    event(f"{name}: question", text=text)
    sd.play(a / np.abs(a).max() * .7, sr)
    sd.wait()
    event(f"{name}: question ends")


# ---- VS Code
def goto(line):
    key("ctrl+g", .3)
    write(str(line), 3)
    key("enter", .3)


def add_after(line, text):
    goto(line)
    key("end", .1)
    key("enter", .1)
    write(text)


def replace(line, text, count=1):
    goto(line)
    key("home", .05)
    for _ in range(count - 1):
        key("shift+down", .08)
    key("shift+end", .5)
    write(text)


def editor():
    key("f7", .5)


def terminal():
    key("f8", .6)


def run(name):
    editor()
    key("ctrl+s", .5)
    time.sleep(.5)
    event(f"{name}: saved", code=(WORK / "my_jarvis.py").read_text(encoding="utf-8"))
    terminal()
    write("cls\n", 3)
    time.sleep(.5)
    write("python my_jarvis.py")
    event(f"{name}: run")
    key("enter")


def setup():
    shutil.rmtree(WORK, ignore_errors=True)
    shutil.copytree(PRO / "build_it", WORK, ignore=shutil.ignore_patterns("steps", "__pycache__"))
    env = {**os.environ, "PYTHONUTF8": "1"}
    r = subprocess.run([sys.executable, "-c", "import mouth, ears, numpy as np; list(ears._model.transcribe(np.zeros(16000, 'float32'), language='hi')[0]); print('models ready')"], cwd=WORK, env=env, capture_output=True, text=True, encoding="utf-8")
    print(r.stdout[-500:], r.stderr[-1500:])
    r.check_returncode()
    subprocess.run(["ollama", "run", "gemma3:4b", "नमस्ते"], capture_output=True, timeout=400)
    print("ollama warm")
    cfg = Path(os.environ["APPDATA"]) / "Code/User"
    cfg.mkdir(parents=True, exist_ok=True)
    (cfg / "settings.json").write_text(json.dumps({
        "workbench.colorTheme": "Default Dark Modern", "editor.fontSize": 27, "editor.lineHeight": 1.5, "terminal.integrated.fontSize": 23, "terminal.integrated.lineHeight": 1.25, "terminal.integrated.gpuAcceleration": "off",
        "editor.minimap.enabled": False, "breadcrumbs.enabled": False, "workbench.startupEditor": "none", "security.workspace.trust.enabled": False, "update.mode": "none", "telemetry.telemetryLevel": "off", "workbench.tips.enabled": False,
        "editor.autoClosingBrackets": "never", "editor.autoClosingQuotes": "never", "editor.autoIndent": "none", "editor.quickSuggestions": {"other": "off", "comments": "off", "strings": "off"}, "editor.suggestOnTriggerCharacters": False, "editor.wordBasedSuggestions": "off",
        "editor.parameterHints.enabled": False, "extensions.ignoreRecommendations": True, "workbench.activityBar.location": "hidden", "workbench.statusBar.visible": False, "window.commandCenter": False, "workbench.layoutControl.enabled": False, "chat.commandCenter.enabled": False, "chat.disableAIFeatures": True,
        "workbench.secondarySideBar.defaultVisibility": "hidden", "editor.scrollBeyondLastLine": False, "editor.renderLineHighlight": "all", "editor.unicodeHighlight.ambiguousCharacters": False, "editor.unicodeHighlight.nonBasicASCII": False, "editor.stickyScroll.enabled": False, "window.menuBarVisibility": "compact",
        "terminal.integrated.stickyScroll.enabled": False, "terminal.integrated.shellIntegration.enabled": False, "terminal.integrated.enableMultiLinePasteWarning": "never", "terminal.integrated.defaultProfile.windows": "Command Prompt", "terminal.integrated.env.windows": {"PYTHONUTF8": "1", "HF_HUB_DISABLE_SYMLINKS_WARNING": "1", "HF_HUB_OFFLINE": "1"}, "workbench.editor.showTabs": "single", "workbench.sideBar.location": "left", "git.enabled": False}), encoding="utf-8")


    (cfg / "keybindings.json").write_text(json.dumps([{"key": "f7", "command": "workbench.action.focusActiveEditorGroup"}, {"key": "f8", "command": "workbench.action.terminal.focus"}]), encoding="utf-8")


def close_strangers():
    """Messages of this rented computer about its own memory: nothing of ours."""
    subprocess.run(["taskkill", "/F", "/IM", "SystemPropertiesAdvanced.exe"], capture_output=True)
    subprocess.run(["taskkill", "/F", "/IM", "SystemPropertiesPerformance.exe"], capture_output=True)


def shot(name):
    from PIL import ImageGrab
    im = ImageGrab.grab().convert("RGB")
    LOG["size"] = im.size
    im.resize((960, 540)).save(OUT / f"look_{name}.jpg", quality=70)


TIME_Q, MOON_Q, NOTE_Q = "जार्विस, अभी समय क्या हुआ है?", "जार्विस, चाँद क्यों चमकता है?", "जार्विस, नोट करो कि कल फ़ीस जमा करनी है।"


def lesson():
    # 1 it speaks
    terminal()
    write("code my_jarvis.py")
    event("1: new file")
    key("enter")
    time.sleep(5)
    shot("0b")
    editor()
    event("1: typing")
    write('import mouth\n\nmouth.say("नमस्ते, मैं जार्विस हूँ।")')
    run("1")
    wait_answer("1", 60)
    shot("1")
    # 2 it hears
    editor()
    event("2: typing")
    add_after(1, "import ears")
    replace(4, 'text = ears.listen()\nprint("You:", text)\nmouth.say("आपने कहा, " + text)')
    run("2")
    time.sleep(22)
    ask("2", MOON_Q)
    wait_answer("2")
    shot("2")
    # 3 it knows the time, and fails
    editor()
    event("3: typing")
    add_after(2, "from datetime import datetime")
    replace(7, 'if "समय" in text:\n    now = datetime.now()\n    answer = f"अभी {now.hour} बजकर {now.minute} मिनट हुए हैं।"\nelse:\n    answer = "यह मुझे नहीं आता।"\n\nprint("Jarvis:", answer)\nmouth.say(answer)')
    key("up", .1)
    run("3")
    time.sleep(22)
    ask("3", TIME_Q)
    wait_answer("3")
    shot("3")
    # 4 the repair
    editor()
    event("4: typing")
    add_after(4, 'TIME = ["समय", "समें", "टाइम", "ताइम"]\n')
    replace(9, "if any(word in text for word in TIME):")
    run("4")
    time.sleep(22)
    ask("4", TIME_Q)
    wait_answer("4")
    shot("4")
    # 5 it thinks, and never stops listening
    editor()
    event("5: typing")
    add_after(2, "import ollama")
    add_after(6, 'RULE = "दो छोटे वाक्यों में, आसान हिंदी में जवाब दो: "')
    shot("5a")
    text = (WORK / "my_jarvis.py")
    key("ctrl+s", .5)
    lines = text.read_text(encoding="utf-8").split("\n")
    print(lines)
    a = next(n for n, x in enumerate(lines, 1) if x.startswith("text = ")) 
    e = next(n for n, x in enumerate(lines, 1) if "नहीं आता" in x)
    replace(e, '    reply = ollama.chat("gemma3:4b", [{"role": "user", "content": RULE + text}])\n    answer = reply["message"]["content"]')
    goto(a)
    key("home", .05)
    event("5: loop")
    write("while True:\n")
    goto(a + 1)
    key("shift+ctrl+end", .8)
    key("tab", .8)
    run("5")
    time.sleep(22)
    ask("5", MOON_Q)
    wait_answer("5")
    shot("5")
    time.sleep(2)
    ask("6", TIME_Q)
    wait_answer("6")
    shot("6")
    key("ctrl+c", 1.5)
    event("the end")


setup()
code = r"C:\Program Files\Microsoft VS Code\Code.exe"
subprocess.run(["tzutil", "/s", "India Standard Time"])
subprocess.Popen([code, str(WORK)], env={**os.environ, "PATH": r"C:\Program Files\Microsoft VS Code\bin;" + os.environ["PATH"], "TZ": ""})
time.sleep(20)
close_strangers()
kind = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)


def big(h, _):
    b = ctypes.create_unicode_buffer(200)
    u.GetWindowTextW(ctypes.c_void_p(h), b, 200)
    if u.IsWindowVisible(ctypes.c_void_p(h)) and "Visual Studio Code" in b.value:
        u.ShowWindow(ctypes.c_void_p(h), 3)                    # as large as the screen
        u.SetForegroundWindow(ctypes.c_void_p(h))
    return True


u.EnumWindows(kind(big), 0)
time.sleep(2)
u.SetCursorPos(1900, 1040)
key("ctrl+b", 1)                                               # the file list away, more room for the code
terminal()
time.sleep(4)
write("cls\n", 3)
shot("0")
mon = monitor()
film = OUT / "film.mp4"
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "warning", "-f", "dshow", "-rtbufsize", "200M", "-i", "audio=CABLE Output (VB-Audio Virtual Cable)", "-f", "gdigrab", "-framerate", "15", "-i", "desktop",
                       "-map", "1:v", "-map", "0:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "25", "-g", "30", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", str(film)], stdin=subprocess.PIPE)
time.sleep(4)
T0 = time.time()
event("beep")
sd.play(.4 * np.sin(2 * np.pi * 1000 * np.arange(4800) / 48000).astype("float32"), 48000)     # sets picture, sound and this log to one clock
sd.wait()
time.sleep(1.5)
try:
    lesson()
finally:
    ff.communicate(b"q", timeout=60)
    shot("last")
    LOG["final_code"] = (WORK / "my_jarvis.py").read_text(encoding="utf-8") if (WORK / "my_jarvis.py").exists() else ""
    (OUT / "log.json").write_text(json.dumps(LOG, ensure_ascii=False, indent=1), encoding="utf-8")
    print(LOG["final_code"])
