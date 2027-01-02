"""Films the lesson 'Jarvis gets hands' on a real Windows computer (film-windows.yml). The commands are the teacher's own voice, played into the virtual microphone.
What the ears write is not prepared, and every window was opened by the student's own do(...)."""
import ctypes
import ctypes.wintypes  # noqa: F401
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import sounddevice as sd
import soundfile as sf

sys.path[:0] = [str(Path(__file__).parent), str(Path(__file__).resolve().parents[1])]
import clips  # noqa: E402
import film_free_website as web  # noqa: E402
import win  # noqa: E402
from win import click, command, edit_to, editor, event, key, same, shot, terminal, u, write  # noqa: E402

KIT, FILE, JAR = "jarvis-control/build_it", "my_hands.py", "my_jarvis.py"
HOME = win.ROOT / "projects" / KIT
STEP = {p.stem[4]: p.read_text(encoding="utf-8") for p in (HOME / "steps").glob("step*.py")}
JOINED = (HOME / "steps/my_jarvis_with_hands.py").read_text(encoding="utf-8")
Q = {k: v["me"] for k, v in zip(("note", "not", "resume", "song", "calc", "bill", "paint", "mark", "time"), json.loads((win.ROOT / "studio/specs/pfa_jarvis_control_ask.json").read_text(encoding="utf-8"))["scenes"][0]["say"])}
HELLO = "नमस्ते जार्विस, क्या तुम मुझे सुन सकते हो?"
TALK, LEVEL = Path("C:/jarvis_talk.log"), []
NOISE = ("System Properties", "Performance Options", "Virtual Memory", "My Jarvis", "Program Manager", "Windows Input Experience")


def see(name, wait, **k):
    event(name, **k)
    shot(name.replace(": ", "_").replace(" ", "_"))
    time.sleep(wait)


# ---- the windows that do(...) opens
def windows():
    out, kind = {}, ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)

    def one(h, _):
        b = ctypes.create_unicode_buffer(300)
        u.GetWindowTextW(ctypes.c_void_p(h), b, 300)
        if u.IsWindowVisible(ctypes.c_void_p(h)) and b.value and not b.value.startswith(NOISE) and "Visual Studio Code" not in b.value:
            out[h] = b.value
        return True
    u.EnumWindows(kind(one), 0)
    return out


def new_window(before, name, timeout=25):
    begin = time.time()
    while time.time() - begin < timeout:
        new = {h: t for h, t in windows().items() if h not in before}
        if new:
            time.sleep(1.2)
            new = {h: t for h, t in windows().items() if h not in before}
            event(f"{name}: window", titles=list(new.values()))
            for h in new:
                h = ctypes.c_void_p(h)
                u.ShowWindow(h, 9)
                u.MoveWindow(h, 60, 60, 1030, 820, True)
                u.SetForegroundWindow(h)
            return new
        time.sleep(.05)
    shot("problem")
    raise SystemExit(f"{name}: no window was opened")


def put_away(before):
    for _ in range(2):
        for h in windows():
            if h not in before:
                u.PostMessageW(ctypes.c_void_p(h), 0x10, 0, 0)
        time.sleep(1.2)
    subprocess.run(["taskkill", "/F", "/IM", "msedge.exe"], capture_output=True)
    subprocess.run(["taskkill", "/F", "/IM", "wmplayer.exe"], capture_output=True)
    time.sleep(.6)


# ---- the talk
def monitor():
    s = sd.InputStream(samplerate=16000, channels=1, blocksize=1600, dtype="float32", callback=lambda d, *_: LEVEL.append((time.time(), float(np.sqrt(np.mean(d ** 2))))))
    s.start()
    return s


talk_log = lambda: [json.loads(x) for x in TALK.read_text(encoding="utf-8").splitlines()] if TALK.exists() else []
states = lambda name: sum(x.get("state") == name for x in talk_log())


def until(name, more_than, timeout=90):
    begin = time.time()
    while states(name) <= more_than:
        if time.time() - begin > timeout:
            shot("problem")
            raise SystemExit(f"Jarvis is not {name}")
        time.sleep(.05)


def say(text):
    k = clips.key("me", text)
    f = next(win.ROOT.glob(f"studio/voice/pfa_jarvis*_ask/{k}.opus"))
    wav = Path(os.environ["TEMP"]) / f"{k}.wav"
    if not wav.exists():
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(f), "-ar", "48000", "-ac", "2", str(wav)], check=True)
    a, sr = sf.read(wav, dtype="float32")
    sd.play(a / np.abs(a).max() * .7, sr)
    sd.wait()


def ask(name, q, answer, opens=True, wait=3, keep=False):
    """One command. The answer and what was opened must be the story of the video."""
    before, spoke, heard_n = windows(), states("speaking"), states("listening")
    event(f"{name}: question", text=Q.get(q, q))
    say(Q.get(q, q))
    event(f"{name}: question ends")
    new = new_window(before, name) if opens else None
    until("speaking", spoke, 60)
    event(f"{name}: answers")
    until("listening", heard_n, 60)
    event(f"{name}: answered", said=[x for x in talk_log() if "who" in x][-2:])
    see(f"{name}: seen", wait)
    got = [x["text"] for x in talk_log() if x.get("who") == "Jarvis"][-1]
    if answer not in got or (not opens and [h for h in windows() if h not in before]):
        shot("problem")
        raise SystemExit(f"{name}: another story: {got} {windows()}")
    if opens and not keep:
        put_away(before)
    return before


def jarvis(name):
    n = states("listening")
    command("python my_jarvis.py", name)
    until("listening", n, 120)
    time.sleep(1.6)
    event(f"{name}: listens")


def stop():
    """The window of Jarvis is closed with its own cross."""
    h = ctypes.c_void_p(u.FindWindowW(None, "My Jarvis"))
    r = ctypes.wintypes.RECT()
    u.GetWindowRect(h, ctypes.byref(r))
    u.SetCursorPos(r.right - 60, r.top + 40)
    time.sleep(.3)
    click(r.right - 30, r.top + 16)
    event("jarvis closed")
    time.sleep(1.5)
    terminal()


def step(n, file=FILE, target=None):
    editor()
    event(f"{n}: typing")
    edit_to(file, target or STEP[n[0]])
    event(f"{n}: typed")
    time.sleep(1.2)


def open_file(file, name):
    command("code " + file, name)
    time.sleep(3.5)


def start_here():
    env = {k: v for k, v in os.environ.items() if k not in ("CI",)}
    before = windows()                                         # never close what was there before: one of them is the rented computer's own window
    subprocess.Popen(["explorer", str(win.WORK)])
    time.sleep(5)
    see("0: folder", 3)
    n, s = states("listening"), states("speaking")
    subprocess.Popen(["cmd", "/c", "start", "Get ready", "cmd", "/c", "start_here.bat"], cwd=win.WORK, env=env)
    time.sleep(2)
    event("0: start")
    until("listening", n, 200)
    time.sleep(1.6)
    event("0: hears")
    say(HELLO)
    until("speaking", s + 1, 60)
    time.sleep(3)
    see("0: ready", 5)
    subprocess.run(["taskkill", "/F", "/FI", "WINDOWTITLE eq Get ready*"], capture_output=True)
    subprocess.run(["taskkill", "/F", "/T", "/FI", "WINDOWTITLE eq My Jarvis"], capture_output=True)
    put_away(before)
    time.sleep(2)


def lesson():
    hands, talk = win.WORK / FILE, win.WORK / JAR
    small = talk.read_text(encoding="utf-8")
    monitor()
    start_here()
    # the finished hands: the opening of the video
    hands.write_text(STEP["6"], encoding="utf-8")
    talk.write_text(JOINED, encoding="utf-8")
    key("f10", 1)
    jarvis("a")
    ask("a1", "resume", "मिल गया", wait=4)
    ask("a2", "song", "मिल गया", wait=5)
    ask("a3", "calc", "कैलकुलेटर खोल", wait=4)
    stop()
    key("f10", 1)
    hands.unlink()
    talk.write_text(small, encoding="utf-8")
    time.sleep(1)
    # 1 one app, 2 the list and do(...)
    open_file(FILE, "1n")
    editor()
    event("1: typing")
    write(STEP["1"].rstrip("\n"))
    same(FILE, STEP["1"])
    event("1: typed")
    for n, title in (("1", "Notepad"), ("2", "Paint")):
        if n == "2":
            step("2")
        before = windows()
        command("python my_hands.py", n)
        new_window(before, n)
        see(f"{n}: seen", 5)
        put_away(before)
    # 3 the voice: the test line goes, and Jarvis gets two new lines
    step("3")
    open_file(JAR, "3j")
    step("3j", JAR, JOINED)
    jarvis("3")
    ask("3a", "note", "नोटपैड खोल", wait=4)
    ask("3b", "not", "नोटपैड खोल", wait=6)                     # he was told not to
    stop()
    # 4 he learns to listen to 'not'
    open_file(FILE, "4n")
    step("4")
    jarvis("4")
    ask("4a", "not", "नहीं खोलता", opens=False, wait=5)
    ask("4b", "note", "नोटपैड खोल", wait=4)               # and without the "not" he still opens it. (Paint: the ears write पैंट, trousers)
    stop()
    # 5 files, and the English name
    step("5")
    jarvis("5")
    ask("5a", "resume", "नहीं आता", opens=False, wait=7)
    stop()
    # 6 compare the sounds
    step("6")
    jarvis("6")
    ask("6a", "resume", "मिल गया", wait=5)
    ask("6b", "song", "मिल गया", wait=6)
    ask("6c", "bill", "मिल गया", wait=5)
    ask("6d", "time", "बजकर", opens=False, wait=4)             # what he could do before, he still can
    ask("6e", "mark", "नहीं आता", opens=False, wait=4)         # the challenge
    stop()
    key("f10", 1)
    command("python check_me.py", "c")
    time.sleep(5)
    see("c: result", 9)
    key("f10", 1)
    r = subprocess.run([sys.executable, "check_me.py"], cwd=win.WORK, capture_output=True, text=True, encoding="utf-8")
    if "6 of 7" not in r.stdout:
        raise SystemExit("the work of this take is not right:\n" + r.stdout)


def models():
    """Ears and voice are downloaded before the film. The student waits once for them."""
    if (win.ROOT / "hindi-ears").exists():
        shutil.copytree(win.ROOT / "hindi-ears", HOME / "models/hindi-ears", dirs_exist_ok=True)
    r = subprocess.run([sys.executable, "-c", "import mouth, ears, numpy as np; list(ears._model.transcribe(np.zeros(16000, 'float32'), language='hi')[0]); print('models ready')"], cwd=HOME, capture_output=True, text=True, encoding="utf-8")
    print(r.stdout[-300:], r.stderr[-1500:])
    r.check_returncode()


def player():
    """The music player of Windows without its first questions, and which program opens what."""
    for k, n in ((r"HKLM\SOFTWARE\Policies\Microsoft\WindowsMediaPlayer", "GroupPrivacyAcceptance"), (r"HKCU\Software\Microsoft\MediaPlayer\Preferences", "AcceptedPrivacyStatement"), (r"HKCU\Software\Microsoft\MediaPlayer\Preferences", "FirstRun")):
        subprocess.run(["reg", "add", k, "/v", n, "/t", "REG_DWORD", "/d", "0" if n == "FirstRun" else "1", "/f"], capture_output=True)
    for ext in (".wav", ".pdf"):
        print(ext, subprocess.run(f"assoc {ext}", shell=True, capture_output=True, text=True).stdout.strip(), flush=True)


if __name__ == "__main__":
    os.environ.update(JARVIS_LOG=str(TALK), PYTHONUTF8="1", HF_HUB_OFFLINE="1")
    os.environ.pop("CI", None)
    web.settings()
    models()
    player()
    TALK.unlink(missing_ok=True)
    win.film("pfa_jarvis_control", KIT, r"C:\hands", lesson, FILE)
