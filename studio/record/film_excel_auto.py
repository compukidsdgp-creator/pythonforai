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
    office.place("LibreOffice Calc", office.SPLIT, 1920 - office.SPLIT)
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


def lesson():
    office.place("Visual Studio Code", 0, office.SPLIT)
    command("code my_report.py", "1n")
    time.sleep(5)
    step("1", 6)
    step("2")
    command("type new_sales.csv >> sales.csv", "2b")
    time.sleep(2)
    see("2b: added", 2)
    command("python my_report.py", "2c")
    time.sleep(5)
    see("2c: error", 7)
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
    when = (now + dt.timedelta(minutes=2 if now.second < 20 else 3)).strftime("%H:%M")
    command(f"python every_morning.py {when}", "6")
    event("6: time", at=when)
    time.sleep(6)
    see("6: done", 3)
    key("win+d", 2)
    see("6: desktop")
    phone(200)
    see("6: arrives", 1)
    shot("6_arrives_2")
    time.sleep(6)
    win.click(1600, 640)                                       # the green file on the phone
    time.sleep(9)
    see("6: clicked", 5)
    put_away()
    office.close()
    key("win+d", 2)
    office.place("Visual Studio Code", 0, office.SPLIT)
    command("python every_morning.py off", "7")
    time.sleep(5)
    see("7: off", 2)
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
