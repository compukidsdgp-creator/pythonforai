"""Films the lesson 'Build Jarvis with me' on a real Windows computer (film-windows.yml): an empty file in VS Code, every line typed, every run real, with the real sound.
The questions are the teacher's own voice, played into a virtual cable that is the microphone of this computer. What Whisper writes and what the AI answers is not prepared."""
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


VK = {"ctrl": 0x11, "shift": 0x10, "alt": 0x12, "enter": 0x0D, "tab": 0x09, "home": 0x24, "end": 0x23, "up": 0x26, "down": 0x28, "esc": 0x1B, "back": 0x08, "del": 0x2E, "f7": 0x76, "f8": 0x77, "f9": 0x78, "f10": 0x79}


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


TALK, SPOKEN = Path("C:/jarvis_talk.log"), [0]
states = lambda name: TALK.read_text(encoding="utf-8").count(f'"state": "{name}"') if TALK.exists() else 0


def wait_answer(name, timeout=150, quiet=1.6):
    """Waits until Jarvis says that he speaks (his own log, not the noise of the question), and then until it is silent."""
    begin = time.time()
    while states("speaking") <= SPOKEN[0] and time.time() - begin < timeout:
        time.sleep(.05)
    if states("speaking") <= SPOKEN[0]:
        raise SystemExit(f"no answer: {name}")
    begin = time.time() - .1
    while not loud(begin) and time.time() - begin < 5:
        time.sleep(.05)
    while not loud(begin) or time.time() - loud(begin)[-1] < quiet:
        if time.time() - begin > 60:
            break
        time.sleep(.1)
    SPOKEN[0] = states("speaking")
    for t, what in ((loud(begin) or [begin])[0], "starts to speak"), ((loud(begin) or [begin])[-1], "has spoken"):
        LOG["events"].append(dict(t=round(t - T0, 2), name=f"{name}: Jarvis {what}"))
    return True


def ask(name, text):
    k = clips.key("me", text)
    wav = Path(os.environ["TEMP"]) / f"{k}.wav"
    if not wav.exists():
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(ROOT / f"studio/voice/pfa_jarvis_ask/{k}.opus"), "-ar", "48000", "-ac", "2", str(wav)], check=True)
    a, sr = sf.read(wav, dtype="float32")
    SPOKEN[0] = states("speaking")                             # what he said before the question is not the answer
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
    click(1000, 1000)                                          # the window of Jarvis may have taken the keyboard
    key("f7", .5)


def terminal():
    click(1000, 1000)
    key("f8", .6)


def run(name):
    editor()
    key("ctrl+s", .5)
    time.sleep(.5)
    code = (WORK / "my_jarvis.py").read_text(encoding="utf-8")
    event(f"{name}: saved", code=code)
    want = {"1": 1, "2": 2, "3": 3, "3b": 3, "4": 4, "y": 5, "5": 6, "off": 6, "8": 7}[name]
    want = next((PRO / "build_it/steps").glob(f"step{want}_*.py")).read_text(encoding="utf-8")
    lines = lambda t: [x.rstrip() for x in t.splitlines() if x.strip()]
    if lines(code) != lines(want):                             # a key was lost: this take is of no use
        raise SystemExit(f"step {name} is not what the student gets:\n{code}")
    terminal()
    write("cls\n", 3)
    time.sleep(.5)
    write("python my_jarvis.py")
    event(f"{name}: run")
    key("enter")


def setup():
    shutil.rmtree(WORK, ignore_errors=True)
    (WORK / "my_jarvis.py").unlink(missing_ok=True)
    shutil.copytree(PRO / "build_it", WORK, ignore=shutil.ignore_patterns("steps", "tests", "pytest.ini", "__pycache__"), dirs_exist_ok=True)
    shutil.copytree(ROOT / "hindi-ears", WORK / "models/hindi-ears", dirs_exist_ok=True)
    keep = Path("C:/jarvis_voice")                             # a second take does not download the voice again
    if keep.exists():
        shutil.copytree(keep, WORK / "models", dirs_exist_ok=True)
    env = {**os.environ, "PYTHONUTF8": "1"}
    r = subprocess.run([sys.executable, "-c", "import mouth, ears, numpy as np; list(ears._model.transcribe(np.zeros(16000, 'float32'), language='hi')[0]); print('models ready')"], cwd=WORK, env=env, capture_output=True, text=True, encoding="utf-8")
    print(r.stdout[-500:], r.stderr[-1500:])
    r.check_returncode()
    keep.mkdir(exist_ok=True)
    for x in WORK.glob("models/*-v1.0.*"):
        shutil.copy(x, keep / x.name)
    subprocess.run(["ollama", "run", "gemma4:e2b", "नमस्ते"], capture_output=True, timeout=400)
    print("ollama warm")
    cfg = Path(os.environ["APPDATA"]) / "Code/User"
    cfg.mkdir(parents=True, exist_ok=True)
    (cfg / "settings.json").write_text(json.dumps({
        "workbench.colorTheme": "Default Dark Modern", "editor.fontSize": 27, "editor.lineHeight": 1.5, "terminal.integrated.fontSize": 23, "terminal.integrated.lineHeight": 1.25, "terminal.integrated.gpuAcceleration": "off",
        "editor.minimap.enabled": False, "breadcrumbs.enabled": False, "workbench.startupEditor": "none", "security.workspace.trust.enabled": False, "update.mode": "none", "telemetry.telemetryLevel": "off", "workbench.tips.enabled": False,
        "editor.autoClosingBrackets": "never", "editor.autoClosingQuotes": "never", "editor.autoIndent": "none", "editor.quickSuggestions": {"other": "off", "comments": "off", "strings": "off"}, "editor.suggestOnTriggerCharacters": False, "editor.wordBasedSuggestions": "off",
        "editor.parameterHints.enabled": False, "extensions.ignoreRecommendations": True, "workbench.activityBar.location": "hidden", "workbench.statusBar.visible": False, "window.commandCenter": False, "workbench.layoutControl.enabled": False, "chat.commandCenter.enabled": False, "chat.disableAIFeatures": True,
        "workbench.secondarySideBar.defaultVisibility": "hidden", "editor.scrollBeyondLastLine": False, "editor.renderLineHighlight": "all", "editor.unicodeHighlight.ambiguousCharacters": False, "editor.unicodeHighlight.nonBasicASCII": False, "editor.stickyScroll.enabled": False, "window.menuBarVisibility": "compact",
        "terminal.integrated.stickyScroll.enabled": False, "terminal.integrated.shellIntegration.enabled": False, "terminal.integrated.enableMultiLinePasteWarning": "never", "terminal.integrated.defaultProfile.windows": "Command Prompt", "terminal.integrated.env.windows": {"PYTHONUTF8": "1", "HF_HUB_DISABLE_SYMLINKS_WARNING": "1", "HF_HUB_OFFLINE": "1", "JARVIS_LOG": "C:/jarvis_talk.log"}, "workbench.editor.showTabs": "single", "workbench.sideBar.location": "left", "git.enabled": False, "terminal.integrated.commandsToSkipShell": ["workbench.action.closeSidebar", "workbench.action.focusActiveEditorGroup", "workbench.action.terminal.focus", "workbench.action.toggleMaximizedPanel"]}), encoding="utf-8")


    (cfg / "keybindings.json").write_text(json.dumps([{"key": "f7", "command": "workbench.action.focusActiveEditorGroup"}, {"key": "f8", "command": "workbench.action.terminal.focus"}, {"key": "f9", "command": "workbench.action.closeSidebar"}, {"key": "f10", "command": "workbench.action.toggleMaximizedPanel"}]), encoding="utf-8")


def close_strangers():
    """Messages of this rented computer about its own memory: nothing of ours."""
    subprocess.run(["taskkill", "/F", "/IM", "SystemPropertiesAdvanced.exe"], capture_output=True)
    subprocess.run(["taskkill", "/F", "/IM", "SystemPropertiesPerformance.exe"], capture_output=True)


def browser(on=True):
    """The first start of a browser asks many questions: they are answered here, before the film. Later: closes it again."""
    if on:
        for k in (r"Microsoft\Edge", r"Google\Chrome"):
            for n, v in (("HideFirstRunExperience", 1), ("HideRestoreDialogEnabled", 1), ("DefaultBrowserSettingEnabled", 0)):
                subprocess.run(["reg", "add", "HKLM\\SOFTWARE\\Policies\\" + k, "/v", n, "/t", "REG_DWORD", "/d", str(v), "/f"], capture_output=True)
        import webbrowser
        for _ in range(2):                                     # at the second start Edge adds a page of its own
            webbrowser.open("https://www.youtube.com")
            time.sleep(12)
            subprocess.run(["taskkill", "/IM", "msedge.exe"], capture_output=True)
            time.sleep(3)
    for b in ("msedge.exe", "chrome.exe", "firefox.exe"):
        subprocess.run(["taskkill", "/IM", b], capture_output=True)
    time.sleep(2.5)
    subprocess.run(["taskkill", "/F", "/T", "/IM", "msedge.exe"], capture_output=True)


POWER = ["powershell", "-NoProfile", "-Command"]


def cut_the_internet():
    """Really switches the network card off. A helper program switches it on again after 3 minutes, whatever happens here."""
    subprocess.Popen(POWER + ["$a=(Get-NetAdapter | Where-Object Status -eq 'Up').Name; Disable-NetAdapter -Name $a -Confirm:$false; Start-Sleep 180; Enable-NetAdapter -Name $a -Confirm:$false"], creationflags=0x08000000)


def internet(want, timeout=300):
    begin = time.time()
    while time.time() - begin < timeout:
        if (subprocess.run(["curl", "-s", "-I", "-m", "6", "https://www.google.com"], capture_output=True).returncode == 0) == want:
            return
        time.sleep(1)
    raise SystemExit(f"internet is not {want}")


def shot(name):
    from PIL import ImageGrab
    im = ImageGrab.grab().convert("RGB")
    LOG["size"] = im.size
    im.resize((960, 540)).save(OUT / f"look_{name}.jpg", quality=70)


HELLO, TIME_Q, TIME_2, MOON, EXAM, PYTHON, YOUTUBE = [x["me"] for x in json.loads((ROOT / "studio/specs/pfa_jarvis_ask.json").read_text(encoding="utf-8"))["scenes"][0]["say"]]
def heard():
    """What Whisper wrote last, as it stands in the window of Jarvis."""
    lines = [json.loads(x) for x in TALK.read_text(encoding="utf-8").splitlines()]
    return [x["text"] for x in lines if x.get("who") == "You"][-1]


def listening(after, timeout=90):
    """Waits until the ears are open and the room is measured."""
    begin = time.time()
    while time.time() - begin < timeout:
        if states("listening") > after:
            time.sleep(1.6)
            return
        time.sleep(.1)
    raise SystemExit("not listening")


opened = lambda: states("listening")


def talk(name, question):
    ask(name, question)
    wait_answer(name)
    lines = [json.loads(x) for x in TALK.read_text(encoding="utf-8").splitlines()]
    said = [x for x in lines if "who" in x][-2:]
    event(f"{name}: talk", said=said)
    shot(name)


def file_line(start):
    key("ctrl+s", .6)
    lines = (WORK / "my_jarvis.py").read_text(encoding="utf-8").split("\n")
    return next(n for n, x in enumerate(lines, 1) if x.startswith(start))


def ollama(on):
    if not on:
        for p in ("ollama.exe", "ollama app.exe", "llama-server.exe", "ollama_llama_server.exe"):
            subprocess.run(["taskkill", "/F", "/T", "/IM", p], capture_output=True)
        return time.sleep(2)
    subprocess.Popen([shutil.which("ollama"), "serve"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=0x08000000)
    time.sleep(5)


def helpers_first():
    """The recording costs time that a student does not lose. So Jarvis and his AI go before the camera. Also says which program is busy."""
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
                    if p.pid != os.getpid() and ("ollama" in n or "llama" in n or n == "python.exe"):
                        p.nice(psutil.ABOVE_NORMAL_PRIORITY_CLASS)
                busy.append((seen[p.pid].cpu_percent(), n))
            except psutil.Error:
                pass
        if time.time() - last > 15:
            print("   busy", now(), [f"{n} {c:.0f}" for c, n in sorted(busy, reverse=True) if "idle" not in n][:5], flush=True)
            last = time.time()
        time.sleep(1.5)


def lesson():
    # 0 the setup: the doctor finds a real problem (Ollama is not running), then all is well
    terminal()
    write("start_here.bat")
    event("0: start")
    key("enter")
    time.sleep(22)
    event("0: stop")
    shot("0a")
    time.sleep(3)
    key("enter")
    time.sleep(1)
    ollama(True)
    write("cls\n", 3)
    write("python get_ready.py")
    n = opened()
    event("0: ready")
    key("enter")
    listening(n)
    ask("0", HELLO)
    wait_answer("0")
    event("0: done", said=heard())
    time.sleep(2)
    shot("0c")
    time.sleep(3)
    write("cls\n", 3)
    # 1 it speaks
    write("code my_jarvis.py")
    event("1: new file")
    key("enter")
    time.sleep(5)
    editor()
    event("1: typing")
    write('import mouth\n\nmouth.say("नमस्ते, मैं जार्विस हूँ।")')
    run("1")
    wait_answer("1", 60)
    shot("1")
    time.sleep(4)
    # 2 it hears
    editor()
    event("2: typing")
    add_after(1, "import ears\nimport face")
    replace(5, 'text = ears.listen()\nface.show("You", text)\nmouth.say("आपने कहा, " + text)')
    n = opened()
    run("2")
    listening(n)
    talk("2", HELLO)
    time.sleep(4)
    # 3 it knows the time. Then somebody asks with another word
    editor()
    event("3: typing")
    add_after(3, "from datetime import datetime")
    replace(8, '\nif "समय" in text:\n    now = datetime.now()\n    answer = f"अभी {now.hour} बजकर {now.minute} मिनट हुए हैं।"\nelse:\n    answer = "यह मुझे नहीं आता।"\n\nface.show("Jarvis", answer)\nmouth.say(answer)')
    n = opened()
    run("3")
    listening(n)
    talk("3", TIME_Q)
    time.sleep(4)
    n = opened()
    run("3b")
    listening(n)
    talk("3b", TIME_2)
    time.sleep(4)
    # 4 the repair: a list of words
    editor()
    event("4: typing")
    add_after(5, 'TIME = ["समय", "टाइम"]\n')
    replace(file_line('if "समय"'), "if any(word in text for word in TIME):")
    n = opened()
    run("4")
    listening(n)
    talk("4", TIME_2)
    time.sleep(4)
    # 5 it does something: YouTube opens
    editor()
    event("y: typing")
    add_after(3, "import webbrowser")
    add_after(file_line("TIME = "), 'OPEN = ["यूट्यूब", "यूटयूब", "youtube"]')
    add_after(file_line('    answer = f"'), 'elif any(word in text for word in OPEN):\n    webbrowser.open("https://www.youtube.com")\n    answer = "यूट्यूब खोल रहा हूँ।"')
    n = opened()
    run("y")
    listening(n)
    talk("y", YOUTUBE)
    time.sleep(3)
    shot("y")
    event("y: page")
    time.sleep(2)
    browser(False)
    # 6 it thinks, and never stops listening
    editor()
    event("5: typing")
    add_after(3, "import ollama")
    add_after(file_line("OPEN = "), 'RULE = "तुम्हारा नाम जार्विस है। आसान हिंदी में, दो छोटे वाक्यों में जवाब दो।"')
    replace(file_line('    answer = "यह'), '    talk = [{"role": "system", "content": RULE}, {"role": "user", "content": text}]\n    reply = ollama.chat("gemma4:e2b", talk, think=False)\n    answer = reply["message"]["content"]')
    a = file_line("text = ")
    goto(a)
    event("5: loop")
    write("while True:\n")
    goto(a + 1)
    key("shift+ctrl+end", .8)
    key("tab", .8)
    goto(a)
    n = opened()
    run("5")
    listening(n)
    n = opened()
    talk("5", MOON)
    listening(n)
    n = opened()
    talk("7", TIME_2)
    listening(n)
    click(1875, 395)                                           # the student closes the window of Jarvis
    time.sleep(1.5)
    event("7: stopped")
    time.sleep(3)
    # the internet goes off, for real, and Jarvis starts and answers without it
    terminal()
    key("f10", 1)                                              # the terminal as large as the window
    write("cls\n", 3)
    write("curl -I google.com")
    event("off: online")
    key("enter")
    time.sleep(4)
    shot("off1")
    cut_the_internet()
    event("off: cut")
    internet(False)
    time.sleep(1)
    write("cls\n", 3)
    write("curl -I google.com")
    event("off: offline")
    key("enter")
    time.sleep(5)
    shot("off2")
    n = opened()
    write("python my_jarvis.py")
    event("off: run")
    key("enter")
    listening(n)
    n = opened()
    talk("6", EXAM)
    listening(n)
    event("off: still offline", online=subprocess.run(["curl", "-s", "-I", "-m", "4", "https://www.google.com"], capture_output=True).returncode == 0)
    if LOG["events"][-1]["online"]:
        raise SystemExit("the internet was back too early")
    click(1875, 395)
    time.sleep(1.5)
    event("off: end")
    terminal()
    key("f10", 1)
    # 7 your own: another voice and another rule
    editor()
    event("8: typing")
    n = file_line("RULE = ")
    replace(n, 'RULE = "तुम जार्विस हो, मेरे पाइथन टीचर। आसान हिंदी में एक मिसाल देकर समझाओ, कुल तीन छोटे वाक्य।"')
    add_after(n, 'mouth.VOICE = "hf_alpha"')
    n = opened()
    run("8")
    listening(n)
    n = opened()
    talk("8", PYTHON)
    listening(n)
    click(1875, 395)
    time.sleep(1.5)
    event("8: stopped")
    time.sleep(3)
    # the proof
    terminal()
    key("f10", 1)
    write("cls\n", 3)
    write("python check_me.py")
    event("c: run")
    key("enter")
    time.sleep(6)
    event("c: result")
    shot("c")
    time.sleep(3)
    event("the end")


subprocess.run(["taskkill", "/F", "/T", "/IM", "Code.exe"], capture_output=True)     # a take before this one
time.sleep(3)
TALK.unlink(missing_ok=True)
ollama(False)
ollama(True)
internet(True)
setup()
browser()
ollama(False)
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
click(1000, 400)
key("f9", 1)                                                   # the file list away, more room for the code
terminal()
time.sleep(4)
write("cls\n", 3)
key("f9", 1)
shot("0")
mon = monitor()
import threading  # noqa: E402
threading.Thread(target=helpers_first, daemon=True).start()
time.sleep(8)
film = OUT / "film.mp4"
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "warning", "-f", "dshow", "-rtbufsize", "200M", "-i", "audio=CABLE Output (VB-Audio Virtual Cable)", "-f", "gdigrab", "-framerate", "15", "-i", "desktop",
                       "-map", "1:v", "-map", "0:a", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "23", "-g", "30", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", str(film)], stdin=subprocess.PIPE)
time.sleep(4)
T0 = time.time() + 1
event("beep")
sd.play(np.concatenate([np.zeros(48000), .4 * np.sin(2 * np.pi * 1000 * np.arange(9600) / 48000), np.zeros(4800)]).astype("float32"), 48000)     # sets picture, sound and this log to one clock
sd.wait()
time.sleep(1.5)
try:
    lesson()
finally:
    ff.communicate(b"q", timeout=90)
    shot("last")
    LOG["final_code"] = (WORK / "my_jarvis.py").read_text(encoding="utf-8") if (WORK / "my_jarvis.py").exists() else ""
    (OUT / "log.json").write_text(json.dumps(LOG, ensure_ascii=False, indent=1), encoding="utf-8")
    print(LOG["final_code"])

small = OUT / "small.mp4"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(film), "-c:v", "libx264", "-preset", "medium", "-crf", "24", "-g", "30", "-pix_fmt", "yuv420p", "-c:a", "copy", str(small)], check=True)
small.replace(film)
internet(True)                                                 # the film has to be saved
