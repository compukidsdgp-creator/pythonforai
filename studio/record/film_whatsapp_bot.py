"""Films the lesson 'A bot that knows when to be silent' on a real Windows computer (film-windows.yml): VS Code, our own practice chat, and a real AI model on that computer."""
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import film_free_website as web  # noqa: E402,F401
import win  # noqa: E402
from film_lead_form import messages, put_away, see  # noqa: E402
from win import click, command, edit_to, editor, event, key, same, shot, terminal, u, window, write  # noqa: E402

KIT, FILE = "whatsapp-desk/build_it", "my_bot.py"
STEP = {p.stem[4]: p.read_text(encoding="utf-8") for p in (win.ROOT / "projects" / KIT / "steps").glob("step*.py")}
LOG = Path("C:/chat.log")
lines = lambda: LOG.read_text(encoding="utf-8").splitlines() if LOG.exists() else []


def chat(name, who=""):
    command(f"python practice_chat.py {who}".strip(), name)
    window("Practice chat", 40)
    time.sleep(1.5)


def ask(name, text, part, wait=4, phone=False):
    """One message of the customer. The answer must be the story of the video."""
    n = len(lines())
    window("Practice chat")
    event(f"{name}: types", text=text)
    write(text, 1.5)
    time.sleep(.4)
    event(f"{name}: asks")
    key("enter", .1)
    begin = time.time()
    while len(lines()) <= n:
        if time.time() - begin > 90:
            shot("problem")
            raise SystemExit(f"{name}: no answer")
        time.sleep(.05)
    seconds, kind, got = lines()[-1].split("|", 2)
    event(f"{name}: answer", seconds=float(seconds), got=got)
    if phone:
        h = window("Practice phone", 20)
        u.MoveWindow(win.ctypes.c_void_p(h), 560, 500, 620, 540, True)
    see(f"{name}: seen", wait, messages=messages())
    if part not in got:
        shot("problem")
        raise SystemExit(f"{name}: another story: {got}")


def stop():
    h = win.ctypes.c_void_p(u.FindWindowW(None, "Practice chat"))
    r = win.ctypes.wintypes.RECT()
    u.GetWindowRect(h, win.ctypes.byref(r))
    click(r.right - 30, r.top + 16)
    event("chat closed")
    time.sleep(1.2)
    terminal()


def step(n):
    editor()
    event(f"{n}: typing")
    edit_to(FILE, STEP[n])
    event(f"{n}: typed")
    time.sleep(1)


def lesson():
    code = win.WORK / FILE
    subprocess.Popen(["explorer", str(win.WORK)])
    time.sleep(5)
    see("0: folder", 3)
    subprocess.Popen(["cmd", "/c", "start", "Get ready", "cmd", "/c", "start_here.bat"], cwd=win.WORK, env={k: v for k, v in os.environ.items() if k != "CI"})
    time.sleep(2)
    event("0: start")
    time.sleep(14)
    see("0: ready", 5)
    subprocess.run(["taskkill", "/F", "/FI", "WINDOWTITLE eq Get ready*"], capture_output=True)
    subprocess.run(["powershell", "-NoProfile", "-Command", "(New-Object -ComObject Shell.Application).Windows() | ForEach-Object { $_.Quit() }"], capture_output=True)
    time.sleep(1.5)
    # the finished bot: the opening of the video
    code.write_text(STEP["5"], encoding="utf-8")
    chat("a")
    ask("a1", "Sunday ko khula hai?", "We are open", 4)
    ask("a2", "Kal wala kurta fata hua nikla", "I am sorry", 6, phone=True)
    put_away()
    stop()
    code.unlink()
    # 1 one answer for everything
    command("code " + FILE, "1n")
    time.sleep(4)
    editor()
    event("1: typing")
    write(STEP["1"].rstrip("\n"))
    same(FILE, STEP["1"])
    event("1: typed")
    chat("1")
    ask("1a", "Hello", "Namaste", 4)
    stop()
    # 2 words
    step("2")
    chat("2")
    ask("2a", "delivery hai?", "We deliver", 4)
    ask("2b", "Sunday ko khula hai?", "A person", 6)            # the answer is there, but not one word is the same
    stop()
    # 3 the AI picks
    step("3")
    chat("3")
    ask("3a", "Sunday ko khula hai?", "We are open", 5)
    ask("3b", "Kal wala kurta fata hua nikla", "", 7)           # what does it say to a complaint?
    stop()
    # 4 a person for complaints
    step("4")
    chat("4", "Ravi")
    ask("4a", "Kal wala kurta fata hua nikla", "I am sorry", 7, phone=True)
    put_away()
    stop()
    # 5 stop
    step("5")
    chat("5", "Meera")
    ask("5a", "stop", "no more messages", 3)
    ask("5b", "Sunday ko khula hai?", "None", 6)
    stop()
    key("f10", 1)
    command("python check_me.py", "c")
    time.sleep(4)
    see("c: result", 9)
    key("f10", 1)
    r = subprocess.run([sys.executable, "check_me.py"], cwd=win.WORK, capture_output=True, text=True, encoding="utf-8")
    if "6 of 7" not in r.stdout:
        raise SystemExit("the work of this take is not right:\n" + r.stdout)
    command("code whatsapp.py", "6")
    time.sleep(4)
    see("6: file", 8)


if __name__ == "__main__":
    import ctypes.wintypes  # noqa: F401
    LOG.unlink(missing_ok=True)
    os.environ["CHAT_LOG"] = str(LOG)
    print(subprocess.run([sys.executable, "ai.py"], cwd=win.ROOT / "projects" / KIT, capture_output=True, text=True))        # the first answer of a model takes longer
    threading.Thread(target=win.helpers_first, daemon=True).start()
    win.film("pfa_whatsapp_bot", KIT, r"C:\bot", lesson, FILE)
