"""Films the lesson 'Build your first AI agent with me' on a real Windows computer (film-windows.yml): an empty file, every line typed, the real AI model (Ollama), the real Wikipedia, the real browser."""
import re
import site
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import win  # noqa: E402
from win import command, edit_to, editor, event, key, same, shot, terminal, write  # noqa: E402

KIT, FILE = "research-agent/build_it", "my_agent.py"
STEP = {p.stem[4]: p.read_text(encoding="utf-8") for p in (win.ROOT / "projects" / KIT / "steps").glob("step*.py")}
SAID = Path("C:/said.txt")                                   # a copy of what the student's program prints, so that the film knows when it is ready. Nothing of it is seen
ASK = 'question = "Why do we yawn?"'
OWN = 'question = input("Your question: ")'


def listen():
    d = Path(site.getsitepackages()[-1])
    (d / "said.py").write_text(f"""import os, sys
if os.path.basename(os.getcwd()) == "agent" and sys.stdout:
    class Copy:
        def __init__(self, a): self.a, self.b = a, open({str(SAID)!r}, "a", encoding="utf-8")
        def write(self, t): self.b.write(t); self.b.flush(); return self.a.write(t)
        def fileno(self): raise OSError("so that input() writes its question here, too")
        def __getattr__(self, n): return getattr(self.a, n)
    sys.stdout = Copy(sys.stdout)
""", encoding="utf-8")
    (d / "said.pth").write_text("import said\n")


def said():
    return SAID.read_text(encoding="utf-8") if SAID.exists() else ""


def run(name, until=None, limit=400, text="python my_agent.py"):
    SAID.write_text("", encoding="utf-8")
    command(text, name)
    wait(name, until, limit)


def wait(name, until=None, limit=400):
    begin, last, seen = time.time(), 0, 0
    while time.time() - begin < limit:
        t = said()
        for line in t.splitlines()[seen:]:
            if t.endswith("\n") or line != t.splitlines()[-1]:
                event(f"{name}: line", text=line[:200])
                seen += 1
        if until and until in t:
            break
        if not until and t.endswith("\n") and not any("my_agent" in x for x in alive()):
            break
        time.sleep(.25)
    else:
        shot("problem")
        raise SystemExit(f"{name}: no end")
    if "Traceback" in t:
        raise SystemExit(t)
    event(f"{name}: done")
    time.sleep(1.5)
    shot(name)
    win.LOG.setdefault("said", {})[name] = said()


def alive():
    r = subprocess.run(["powershell", "-NoProfile", "-Command", "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | % CommandLine"], capture_output=True, text=True).stdout
    return r.splitlines()


def proof(name, number, look=9):
    """Types the number. The browser opens, the sentence is marked."""
    terminal()
    write(str(number))
    time.sleep(.5)
    event(f"{name}: number")
    key("enter")
    time.sleep(7)
    event(f"{name}: page")
    shot(f"{name}_page")
    time.sleep(look)
    event(f"{name}: page end")
    close()


def close():
    subprocess.run(["taskkill", "/IM", "msedge.exe"], capture_output=True)
    time.sleep(1.5)
    subprocess.run(["taskkill", "/F", "/T", "/IM", "msedge.exe"], capture_output=True)
    time.sleep(1)


def number(word):
    """The number behind the sentence of the report with this word."""
    for line in said().splitlines():
        m = re.search(r"\[(\d+)\]", line)
        if m and word in line.lower() and line.startswith("OK"):
            return m[1]
    raise SystemExit(f"no sentence with {word}:\n{said()}")


def step(n, name=None, target=None):
    editor()
    event(f"{name or n}: typing")
    edit_to(FILE, target or STEP[n])
    event(f"{name or n}: typed")
    time.sleep(1.5)


END = "Open proof number: "


def lesson():
    code = win.WORK / FILE
    # the finished agent: the opening of the video
    code.write_text(STEP["6"].replace(ASK, OWN), encoding="utf-8")
    run("a", "Your question: ", 60)
    write("Why do we yawn?\n")
    event("a: asked")
    wait("a", END)
    time.sleep(3)
    first = number("carbon dioxide")
    other = next((m for m in re.findall(r"^OK .*\[(\d+)\]", said(), re.M) if m != first), "1")
    proof("a", other)
    code.unlink()
    time.sleep(1.5)
    # the setup
    command(".\\start_here.bat", "0")
    time.sleep(22)
    event("0: ready")
    shot("0")
    time.sleep(3)
    key("enter")
    time.sleep(1)
    # 1 only the AI
    command("code my_agent.py", "1n")
    time.sleep(5)
    editor()
    event("1: typing")
    write(STEP["1"].rstrip("\n"))
    same(FILE, STEP["1"])
    event("1: typed")
    run("1")
    time.sleep(7)
    # 2 it chooses, 3 Python does it, 4 the loop that forgets, 5 the memory
    for n in "2345":
        step(n)
        run(n)
        time.sleep(7)
    # 6 the report and the red pen
    step("6")
    run("6", END)
    time.sleep(6)
    n = number("carbon dioxide")
    proof("6", n, 14)
    time.sleep(2)
    # a lie of our own: does the red pen find it?
    lie = STEP["6"].replace("for ok, sentence", 'text += " Students never yawn in class [1]."\nfor ok, sentence')
    step("6", "7", lie)
    run("7", END)
    time.sleep(6)
    terminal()
    write("1\n")
    time.sleep(6)
    close()
    step("6", "7b", STEP["6"])
    # the proof of the student
    terminal()
    key("f10", 1)
    command("python check_me.py", "c")
    time.sleep(4)
    event("c: result")
    shot("c")
    time.sleep(9)
    terminal()
    key("f10", 1)
    # any question
    step("6", "8", STEP["6"].replace(ASK, OWN))
    run("8", "Your question: ", 60)
    write("How does a QR code still work when it is damaged?\n")
    event("8: asked")
    wait("8", END)
    time.sleep(4)
    proof("8", number("damaged"), 9)


if __name__ == "__main__":
    import winreg
    listen()
    for k in (r"Microsoft\Edge", r"Google\Chrome"):
        with winreg.CreateKey(winreg.HKEY_LOCAL_MACHINE, "SOFTWARE\\Policies\\" + k) as h:
            for n, v in (("HideFirstRunExperience", 1), ("HideRestoreDialogEnabled", 1), ("DefaultBrowserSettingEnabled", 0)):
                winreg.SetValueEx(h, n, 0, winreg.REG_DWORD, v)
    import webbrowser
    for _ in range(2):
        webbrowser.open("https://en.wikipedia.org/wiki/Python_(programming_language)")
        time.sleep(12)
        close()
    win.film("pfa_research_agent", KIT, "C:/agent", lesson, FILE)
