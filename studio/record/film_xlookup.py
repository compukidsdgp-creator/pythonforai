"""Films the lesson 'VLOOKUP, INDEX-MATCH, XLOOKUP and your own lookup doctor' on a real Windows computer (film-windows.yml).
First the sheet over the whole screen (LibreOffice, it says so in the video), then VS Code."""
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import film_excel_dash as office  # noqa: E402
import win  # noqa: E402
from win import VK, command, edit_to, editor, event, key, same, shot, write  # noqa: E402

KIT, FILE = "lookup-doctor/build_it", "my_doctor.py"
STEPS = win.ROOT / "projects" / KIT / "steps"
FIND, WARN = [(STEPS / n).read_text(encoding="utf-8") for n in ("step6a_find.py", "step6b_warn.py")]
WRONG, RIGHT = "=VLOOKUP(A2,Prices!A:E,5)", "=VLOOKUP(A2,Prices!A:E,5,FALSE)"
INDEX, XLOOK = "=INDEX(Prices!E:E,MATCH(A2,Prices!A:A,0))", '=XLOOKUP(A2,Prices!A:A,Prices!E:E,"Not found")'
VK.update(plus=0x6B, space=0x20, z=0x5A)
ZOOM = 12


def see(name, wait=0):
    event(name)
    shot(name.replace(": ", "_").replace(" ", "_"))
    time.sleep(wait)


def open_shop(name):
    event(f"{name}: open")
    subprocess.Popen([office.OFFICE, "--norestore", "--calc", str(win.WORK / "shop.xlsx")])
    for _ in range(80):
        time.sleep(.5)
        if office.find("shop.xlsx"):
            break
    else:
        office.find("")
        shot("problem")
        raise SystemExit("no sheet")
    office.place("LibreOffice Calc", 0, 1920)
    time.sleep(1.5)
    office.sheet()
    office.zoom(ZOOM)
    see(f"{name}: seen")


def cell(right, down):
    key("ctrl+home", .4)
    for _ in range(right):
        key("right", .18)
    for _ in range(down):
        key("down", .18)


def formula(name, right, text, fill=True):
    """Types a formula in row 2, looks at the result, fills it down to row 6."""
    cell(right, 1)
    event(f"{name}: typing")
    write(text, .8)
    see(f"{name}: typed", 2.5)
    key("enter", .6)
    key("up", .5)
    see(f"{name}: result", 4)
    if fill:
        for _ in range(4):
            key("shift+down", .25)
        event(f"{name}: marked")
        time.sleep(.8)
        key("ctrl+d", .6)
        see(f"{name}: filled", 1.5)
        cell(right, 7)
        see(f"{name}: bill", 4)


def new_column(name):
    """A new column between Item and Pack, as an office does it."""
    key("ctrl+pgdn", 1)
    cell(2, 0)
    see(f"{name}: prices", 2)
    key("ctrl+space", .9)
    event(f"{name}: column")
    key("ctrl+plus", 1)
    key("ctrl+home", .2)
    key("right", .2)
    key("right", .3)
    write("Shelf", .7)
    key("enter", .6)
    see(f"{name}: new", 3)
    key("ctrl+pgup", .6)
    cell(2, 7)
    see(f"{name}: bills", 6)


def lesson():
    # the finished file: one new column, and one of three bills is wrong
    subprocess.run([sys.executable, "-c", """from openpyxl import load_workbook
b = load_workbook('shop.xlsx'); s = b['Bill']
for r in range(2, 7):
    s[f'C{r}'], s[f'D{r}'], s[f'E{r}'] = f'=VLOOKUP(A{r},Prices!A:E,5,FALSE)', f'=INDEX(Prices!E:E,MATCH(A{r},Prices!A:A,0))', f'=_xlfn.XLOOKUP(A{r},Prices!A:A,Prices!E:E,"Not found")'
b.save('shop.xlsx')"""], cwd=win.WORK, check=True)
    open_shop("a")
    time.sleep(3)
    cell(2, 7)
    see("a: bills", 3)
    new_column("a")
    office.close()
    subprocess.run([sys.executable, "make_files.py"], cwd=win.WORK, check=True)
    # 1 VLOOKUP without FALSE, tea costs 480
    open_shop("1")
    time.sleep(3)
    key("ctrl+pgdn", 1)
    see("1: prices", 4)
    key("ctrl+pgup", 1)
    formula("1", 2, WRONG, fill=False)
    key("ctrl+pgdn", 1)
    cell(4, 12)
    see("1: tea", 4)
    cell(4, 2)
    see("1: rice", 4)
    key("ctrl+pgup", .8)
    # 2 FALSE, 3 INDEX-MATCH, 4 XLOOKUP
    formula("2", 2, RIGHT)
    formula("3", 3, INDEX)
    formula("4", 4, XLOOK)
    # a code that does not exist
    cell(0, 5)
    event("4: unknown")
    write("K199", .7)
    key("enter", .8)
    see("4: not found", 5)
    key("ctrl+z", 1)
    see("4: back", 1.5)
    # 5 the new column
    new_column("5")
    cell(2, 1)
    see("5: old formula", 4)
    cell(4, 1)
    see("5: new formula", 4)
    key("ctrl+home", .3)
    key("ctrl+s", 3)
    see("5: saved", 1)
    office.close()
    # 6 the doctor
    command("code my_doctor.py", "6n")
    time.sleep(5)
    editor()
    event("6: typing")
    write(FIND.rstrip("\n"))
    same(FILE, FIND)
    event("6: typed")
    time.sleep(1.5)
    command("python my_doctor.py", "6")
    time.sleep(3)
    see("6: seen", 6)
    editor()
    event("7: typing")
    edit_to(FILE, WARN)
    event("7: typed")
    time.sleep(1.5)
    key("f10", 1)
    command("python my_doctor.py", "7")
    time.sleep(3)
    see("7: seen", 7)
    command("python check_me.py", "c")
    time.sleep(4)
    see("c: result", 9)
    sys.path.insert(0, str(win.WORK))
    import check_me
    got = [ok for _, ok, _ in check_me.results(win.WORK)]
    if got != [True] * 6 + [False]:
        raise SystemExit(f"the work of this take is not right: {check_me.results(win.WORK)}")


if __name__ == "__main__":
    office.settings()
    win.WORK = Path("C:/lookup")
    win.WORK.mkdir(exist_ok=True)
    win.OUT = win.ROOT / "studio/film/pfa_xlookup"
    win.OUT.mkdir(parents=True, exist_ok=True)
    subprocess.run([sys.executable, "-c", "from openpyxl import Workbook; Workbook().save(r'C:/lookup/shop.xlsx')"], check=True)
    open_shop("first")                                         # the first start makes the settings; the bar at the side is closed once
    key("ctrl+f5", 2)
    key("alt+f4", 4)
    shot("first_2")
    office.close()
    win.film("pfa_xlookup", KIT, "C:/lookup", lesson, FILE)
