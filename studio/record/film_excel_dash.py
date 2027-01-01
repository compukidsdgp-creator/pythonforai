"""Films the lesson 'Excel sales dashboard, made by Python' on a real Windows computer (film-windows.yml): an empty my_dashboard.py, every line typed, VS Code on the left, LibreOffice with the real .xlsx on the right.
Microsoft Excel needs a licence and a login, so it is not on this computer. The video says that it is LibreOffice."""
import ctypes
import os
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import win  # noqa: E402
from win import VK, command, edit_to, editor, event, key, same, shot, u, write  # noqa: E402

KIT, FILE = "excel-sales-dashboard/build_it", "my_dashboard.py"
STEP = {p.stem[4]: p.read_text(encoding="utf-8") for p in (win.ROOT / "projects" / KIT / "steps").glob("step*.py")}
OFFICE = r"C:\Program Files\LibreOffice\program\soffice.exe"
SPLIT = 1040                                                  # VS Code from 0 to here, the sheet from here to 1920
VK.update(pgup=0x21, pgdn=0x22, right=0x27, f5=0x74, f4=0x73)


def find(words):
    out, kind = [], ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)

    def one(h, _):
        b = ctypes.create_unicode_buffer(300)
        u.GetWindowTextW(ctypes.c_void_p(h), b, 300)
        if u.IsWindowVisible(ctypes.c_void_p(h)) and words in b.value:
            out.append(h)
            words or print(h, repr(b.value))
        return True
    u.EnumWindows(kind(one), 0)
    return out


def place(words, x, w):
    for h in find(words):
        h = ctypes.c_void_p(h)
        u.ShowWindow(h, 9)
        time.sleep(.3)
        u.MoveWindow(h, x - 7, 0, w + 14, 1047, True)
        time.sleep(.5)


def sheet():
    """The keyboard goes to the sheet."""
    for h in find("LibreOffice Calc")[:1]:
        send_to = ctypes.c_void_p(h)
        u.mouse_event(0, 0, 0, 0, 0)
        u.SetForegroundWindow(send_to)
    u.SetCursorPos(1905, 1000)
    time.sleep(.5)


def zoom(n):
    """Ctrl and the wheel of the mouse: the sheet gets larger."""
    u.SetCursorPos(1700, 700)
    time.sleep(.2)
    win.send(vk=0x11)
    for _ in range(abs(n)):
        u.mouse_event(0x0800, 0, 0, 120 if n > 0 else 0xFFFFFF88, 0)                # 88 = minus 120
        time.sleep(.12)
    win.send(vk=0x11, flags=2)
    time.sleep(.3)
    u.SetCursorPos(1905, 1000)
    time.sleep(.3)


def close():
    """Closes the file without a question."""
    subprocess.run(["taskkill", "/F", "/T", "/IM", "soffice.bin"], capture_output=True)
    subprocess.run(["taskkill", "/F", "/T", "/IM", "soffice.exe"], capture_output=True)
    for lock in win.WORK.glob(".~lock*"):
        lock.unlink(missing_ok=True)
    time.sleep(.8)


def open_file(name, sales=False, larger=0):
    """What a double click on dashboard.xlsx does."""
    event(f"{name}: open")
    subprocess.Popen([OFFICE, "--norestore", "--calc", str(win.WORK / "dashboard.xlsx")])
    for _ in range(80):
        time.sleep(.5)
        if find("dashboard.xlsx"):
            break
    else:
        find("")
        shot("problem")
        raise SystemExit("no sheet")
    place("LibreOffice Calc", SPLIT, 1920 - SPLIT)
    time.sleep(1.5)
    sheet()
    if sales:
        key("ctrl+pgdn", .8)
    zoom(larger)
    event(f"{name}: seen")
    shot(name)


def step(n, name=None):
    editor()
    event(f"{name or n}: typing")
    edit_to(FILE, STEP[n])
    event(f"{name or n}: typed")
    time.sleep(1)


def run(name, sales=False, wait=3, larger=0):
    """Close the old file, start the program, open the new file."""
    close()
    old = (win.WORK / "dashboard.xlsx").stat().st_mtime if (win.WORK / "dashboard.xlsx").exists() else 0
    command("python my_dashboard.py", name)
    time.sleep(wait)
    f = win.WORK / "dashboard.xlsx"
    if not f.exists() or f.stat().st_mtime == old:
        shot("problem")
        raise SystemExit("no new dashboard.xlsx")
    open_file(name, sales, larger)


def lesson():
    code = win.WORK / FILE
    place("Visual Studio Code", 0, SPLIT)
    # the finished dashboard: one sale is changed, and everything moves
    code.write_text(STEP["7"], encoding="utf-8")
    subprocess.run([sys.executable, FILE], cwd=win.WORK, check=True)
    open_file("a")
    time.sleep(4)
    key("ctrl+pgdn", 1)
    zoom(4)
    key("ctrl+home", .5)
    for k in ("right", "right", "right"):
        key(k, .25)
    event("a: cell")
    shot("a_cell")
    time.sleep(2.5)
    write("2400", .5)
    time.sleep(.8)
    key("enter", .8)
    event("a: changed")
    shot("a_changed")
    time.sleep(2.5)
    zoom(-6)
    key("ctrl+pgup", .3)
    event("a: moved")
    time.sleep(1)
    shot("a_moved")
    time.sleep(5)
    close()
    code.unlink()
    (win.WORK / "dashboard.xlsx").unlink()
    # 1 raw rows
    command("code my_dashboard.py", "1n")
    time.sleep(5)
    editor()
    event("1: typing")
    write(STEP["1"].rstrip("\n"))
    same(FILE, STEP["1"])
    event("1: typed")
    time.sleep(1.5)
    run("1", larger=6)
    time.sleep(6)
    # 2 revenue, 3 regions, 4 totals with the mistake
    step("2")
    run("2", larger=6)
    key("ctrl+home", .4)
    for _ in range(5):
        key("right", .2)
    key("down", .4)
    event("2: formula")
    shot("2_formula")
    time.sleep(5)
    step("3")
    run("3", larger=9)
    key("down", .2)
    key("ctrl+home", .3)
    for _ in range(4):
        key("down", .2)
    key("right", .4)
    event("3: formula")
    shot("3_formula")
    time.sleep(5)
    step("4")
    run("4", larger=6)
    time.sleep(5)
    key("ctrl+pgdn", 1)
    event("4: text")
    shot("4_text")
    time.sleep(6)
    # 5 the repair
    step("5")
    run("5", larger=6)
    time.sleep(4)
    key("ctrl+pgdn", 1)
    event("5: numbers")
    shot("5_numbers")
    time.sleep(5)
    # 6 the chart, 7 the look
    step("6")
    run("6")
    time.sleep(5)
    step("7")
    run("7")
    time.sleep(8)
    # the file is still open: the usual red message
    command("python my_dashboard.py", "e")
    time.sleep(3)
    event("e: seen")
    shot("e")
    time.sleep(5)
    close()
    # the checker
    key("f10", 1)
    command("python check_me.py", "c")
    time.sleep(4)
    event("c: result")
    shot("c")
    time.sleep(9)


def settings():
    """LibreOffice without tips and questions, with the formulas of Excel."""
    user = Path(os.environ["APPDATA"]) / "LibreOffice/4/user"
    user.mkdir(parents=True, exist_ok=True)
    item = lambda path, name, value: f'<item oor:path="/org.openoffice.{path}"><prop oor:name="{name}" oor:op="fuse"><value>{value}</value></prop></item>'
    (user / "registrymodifications.xcu").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<oor:items xmlns:oor="http://openoffice.org/2001/registry" xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">' +
        item("Office.Common/Misc", "ShowTipOfTheDay", "false") + item("Office.Common/Misc", "FirstRun", "false") + item("Setup/Product", "ooSetupLastVersion", "99.9") + item("Setup/Product", "WhatsNew", "false") + item("Setup/Product", "WhatsNewDialog", "false") +
        item("Office.Calc/Formula/Syntax", "Grammar", "1") + item("Office.Common/Misc", "ShowDonation", "false") + item("Office.Common/Save/Document", "WarnAlienFormat", "false") + item("Office.Recovery/RecoveryInfo", "Enabled", "false") + item("Office.Recovery/AutoSave", "Enabled", "false") + "</oor:items>", encoding="utf-8")


if __name__ == "__main__":
    settings()
    win.WORK = Path("C:/dashboard")
    win.WORK.mkdir(exist_ok=True)
    (win.ROOT / "studio/film/pfa_excel_dash").mkdir(parents=True, exist_ok=True)
    win.OUT = win.ROOT / "studio/film/pfa_excel_dash"
    subprocess.run([sys.executable, "-c", "from openpyxl import Workbook; Workbook().save(r'C:/dashboard/dashboard.xlsx')"], check=True)
    open_file("first")                                          # the first start makes the settings; the bar at the side is closed once
    key("ctrl+f5", 2)
    shot("first_2")
    key("alt+f4", 4)
    shot("first_3")
    close()
    win.film("pfa_excel_dash", KIT, "C:/dashboard", lesson, FILE)
