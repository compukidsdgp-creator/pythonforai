"""Films the lesson 'An Excel report that comes by itself every morning' on a real Windows computer (film-windows.yml): my_report.py typed from the first line, the report in LibreOffice, the practice phone, and the Windows Task Scheduler that starts it without a hand on the keyboard."""
import datetime as dt
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import film_excel_dash as office  # noqa: E402
import win  # noqa: E402
from win import VK, command, edit_to, editor, event, key, same, shot, u, write  # noqa: E402

KIT, FILE = "morning-excel-report/build_it", "my_report.py"
STEP = {p.stem[4]: p.read_text(encoding="utf-8") for p in (win.ROOT / "projects" / KIT / "steps").glob("step*.py")}
VK.update(d=0x44, win=0x5B)
WIDE = 1130                                                    # the longest line of the program fits


def see(name, wait=0):
    event(name)
    shot(name.replace(": ", "_").replace(" ", "_"))
    time.sleep(wait)


def phone(timeout):
    begin = time.time()
    while time.time() - begin < timeout:
        h = u.FindWindowW(None, "Practice phone")
        if h and u.IsWindowVisible(h):
            return h
        time.sleep(.05)
    shot("problem")
    raise SystemExit("the phone did not come")


def put_away():
    h = u.FindWindowW(None, "Practice phone")
    if h:
        u.PostMessageW(h, 0x10, 0, 0)
        time.sleep(1)


def report(name):
    event(f"{name}: open")
    subprocess.Popen([office.OFFICE, "--norestore", "--calc", str(win.WORK / "report.xlsx")])
    for _ in range(80):
        time.sleep(.5)
        if office.find("report.xlsx"):
            break
    else:
        shot("problem")
        raise SystemExit("no sheet")
    office.place("LibreOffice Calc", 0, 1920)
    time.sleep(1.5)
    office.sheet()
    see(f"{name}: sheet", 7)


def step(n, wait=5, want=""):
    editor()
    event(f"{n}: typing")
    edit_to(FILE, STEP[n]) if (win.WORK / FILE).exists() and n != "1" else write(STEP[n].rstrip("\n"))
    same(FILE, STEP[n])
    event(f"{n}: typed")
    time.sleep(1.2)
    command("python my_report.py", n)
    time.sleep(wait)
    see(f"{n}: seen", 4)


def shells():
    """How many PowerShell windows work at the moment."""
    return subprocess.run(["tasklist", "/FI", "IMAGENAME eq powershell.exe"], capture_output=True, text=True).stdout.lower().count("powershell.exe")


def answered(before):
    """Wait until Windows has answered every_morning.py. On this computer it can need half a minute."""
    time.sleep(4)
    end = time.time() + 90
    while shells() > before and time.time() < end:
        time.sleep(.5)
    time.sleep(2)


def start_here():
    """The folder in the Explorer, and a double click on start_here.bat."""
    env = {k: v for k, v in win.os.environ.items() if k != "CI"}          # the window waits at the end, as at home
    subprocess.Popen(["explorer", str(win.WORK)])
    time.sleep(5)
    office.place("report", 300, 1300)
    see("0: folder", 3)
    subprocess.Popen(["cmd", "/c", "start", "Get ready", "cmd", "/c", "start_here.bat"], cwd=win.WORK, env=env)
    time.sleep(2)
    event("0: start")
    time.sleep(18)
    see("0: ready", 5)
    key("enter", 1.5)
    subprocess.run(["taskkill", "/F", "/FI", "WINDOWTITLE eq Get ready*"], capture_output=True)
    for h in office.find("File Explorer"):
        u.PostMessageW(h, 0x10, 0, 0)
    time.sleep(1.5)


def lesson():
    start_here()
    office.place("Visual Studio Code", 0, WIDE)
    command("code my_report.py", "1n")
    time.sleep(5)
    step("1", 6)
    step("2")
    command("python add_sales.py", "2b")
    time.sleep(3)
    see("2b: added", 2)
    key("f10", 1)                                              # the whole window for the red lines
    command("python my_report.py", "2c")
    time.sleep(5)
    see("2c: error", 7)
    key("f10", 1)
    step("3")
    step("4", 6)
    report("4")
    office.close()
    editor()
    event("5: typing")
    edit_to(FILE, STEP["5"])
    event("5: typed")
    time.sleep(1.2)
    command("python my_report.py", "5")
    phone(30)
    see("5: phone", 1)
    shot("5_phone_2")
    time.sleep(7)
    put_away()
    # the plan: two minutes from now, and no hand on the keyboard
    now = dt.datetime.now()
    when = (now + dt.timedelta(minutes=4)).strftime("%H:%M")
    before = shells()
    command(f"python every_morning.py {when}", "6")
    event("6: time", at=when)
    answered(before)
    see("6: done", 5)
    key("win+d", 2)
    see("6: desktop")
    phone(330)
    see("6: arrives", 1)
    shot("6_arrives_2")
    time.sleep(6)
    win.click(1600, 530)                                       # the green file on the phone
    time.sleep(9)
    see("6: clicked", 5)
    put_away()
    office.close()
    key("win+d", 2)
    office.place("Visual Studio Code", 0, WIDE)
    before = shells()
    command("python every_morning.py off", "7")
    answered(before)
    see("7: off", 3)
    key("f10", 1)
    command("python check_me.py", "c")
    time.sleep(7)
    see("c: result", 9)
    r = subprocess.run([sys.executable, "check_me.py"], cwd=win.WORK, capture_output=True, text=True, encoding="utf-8")
    if "6 of 7" not in r.stdout:
        raise SystemExit("the work of this take is not right:\n" + r.stdout)


if __name__ == "__main__":
    office.settings()
    win.WORK = Path("C:/report")
    win.WORK.mkdir(exist_ok=True)
    win.OUT = win.ROOT / "studio/film/pfa_excel_auto"
    win.OUT.mkdir(parents=True, exist_ok=True)
    subprocess.run([sys.executable, "-c", "from openpyxl import Workbook; Workbook().save(r'C:/report/report.xlsx')"], check=True)
    subprocess.Popen([office.OFFICE, "--norestore", "--calc", "C:/report/report.xlsx"])      # the first start makes the settings; the bar at the side is closed once
    time.sleep(25)
    key("ctrl+f5", 2)
    key("alt+f4", 4)
    shot("first")
    office.close()
    win.film("pfa_excel_auto", KIT, "C:/report", lesson, FILE)
