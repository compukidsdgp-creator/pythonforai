"""Films the lesson 'A customer diary that forgets nobody' on a real Windows computer (film-windows.yml): VS Code on the left, the real page on the right, a real SQLite file."""
import os
import subprocess
import sys
import time
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import film_free_website as web  # noqa: E402
import film_lead_form as desk  # noqa: E402
import win  # noqa: E402
from film_lead_form import browser, front, js, phone, put_away, reload, see, spot, until  # noqa: E402
from win import click, command, edit_to, editor, event, key, same, shot, terminal, u, write  # noqa: E402

KIT, FILE = "mini-crm/build_it", "my_diary.py"
STEP = {p.stem[4]: p.read_text(encoding="utf-8") for p in (win.ROOT / "projects" / KIT / "steps").glob("step*.py")}
PAGE = "(document.querySelector('[data-testid=stMain]')||document.body).innerText"


def field(label, text):
    until(f"[...document.querySelectorAll('[data-testid=stTextInput],[data-testid=stDateInput]')].some(e=>e.innerText.includes({label!r}))", what=label)
    x, y = spot_label(label)
    click(x, y)
    key("ctrl+a", .2)
    write(text, 1.7)
    time.sleep(.3)


def spot_label(label):
    """The input field under this label. It gets a mark, so that spot() finds it."""
    js(f"(()=>{{document.querySelectorAll('.film-me').forEach(e=>e.classList.remove('film-me'));[...document.querySelectorAll('[data-testid=stTextInput],[data-testid=stDateInput]')].find(e=>e.innerText.includes({label!r})).querySelector('input').classList.add('film-me');return 1}})()")
    return spot("input.film-me")


def fill(name, person, what, step=None, day=None):
    front()
    event(f"{name}: fill", person=person, step=step, day=str(day))
    field("Name", person)
    field("What do", what)
    if step is not None:
        field("Next step", step)
    if day:
        click(*spot("[data-testid=stDateInput] [role=spinbutton]"))      # year, month and day are three little fields, the next one opens by itself
        time.sleep(.3)
        write(day.strftime("%Y%m%d"), .6)
        time.sleep(.5)
    key("tab", 1.2)
    x, y = spot("button p", "Save")
    while True:                                                 # the page may still move: two equal places mean it stands
        time.sleep(.5)
        if (x, y) == (n := spot("button p", "Save")):
            break
        x, y = n
    u.SetCursorPos(x + 90, y + 30)
    time.sleep(.3)
    event(f"{name}: save")
    click(x, y)
    time.sleep(2)
    if step is not None and not name.startswith("4"):
        event(f"{name}: scroll")
        today_list()
    see(f"{name}: saved", 3, text=js(PAGE))


def today_list():
    """Scrolls down, so that the list of today can be seen."""
    js("[...document.querySelectorAll('h2')].at(-1).scrollIntoView({block:'start',behavior:'smooth'});1")
    time.sleep(1.6)


def clear():
    """A fresh page: empty fields, the same database."""
    reload()


def step(n):
    editor()
    event(f"{n}: typing")
    edit_to(FILE, STEP[n])
    event(f"{n}: typed")
    time.sleep(1)


def need(text, there=True):
    got = js(PAGE) or ""
    if (text in got) != there:
        shot("problem")
        raise SystemExit(f"another story: {text} {there}\n{got}")


def lesson():
    code, db = win.WORK / FILE, win.WORK / "diary.db"
    today = date.today()
    env = {k: v for k, v in os.environ.items() if k != "CI"}
    subprocess.Popen(["explorer", str(win.WORK)])
    time.sleep(5)
    see("0: folder", 3)
    subprocess.Popen(["cmd", "/c", "start", "Get ready", "cmd", "/c", "start_here.bat"], cwd=win.WORK, env=env)
    time.sleep(2)
    event("0: start")
    time.sleep(13)
    see("0: ready", 5)
    subprocess.run(["taskkill", "/F", "/FI", "WINDOWTITLE eq Get ready*"], capture_output=True)
    subprocess.run(["powershell", "-NoProfile", "-Command", "(New-Object -ComObject Shell.Application).Windows() | ForEach-Object { $_.Quit() }"], capture_output=True)
    time.sleep(1.5)
    # 1 the page, and a customer who is gone after a reload
    command("code " + FILE, "1n")
    time.sleep(4)
    editor()
    event("1: typing")
    write(STEP["1"].rstrip("\n"))
    same(FILE, STEP["1"])
    event("1: typed")
    command("streamlit run my_diary.py", "1")
    time.sleep(6)
    browser()
    terminal()                                                 # a second terminal: the first one runs the page
    key("f12", 4)
    write("cls\n", 3)
    fill("1", "Ravi", "3 cotton sarees")
    need("Ravi")
    event("1: reload")
    reload()
    see("1: gone", 4, text=js(PAGE))
    need("3 cotton", False)
    # 2 the database
    step("2")
    reload()
    fill("2", "Ravi", "3 cotton sarees")
    event("2: reload")
    reload()
    see("2: still", 4, text=js(PAGE))
    need("3 cotton")
    # 3 the next step and the day
    step("3")
    command("python practice.py", "3p")
    time.sleep(2)
    reload()
    fill("3", "Asha", "3 school uniforms", "ask the size", today)
    need("Asha")
    clear()
    # the order that falls through
    fill("3b", "Neha", "sherwani, 14,500", "")
    see("3b: seen", 6, text=js(PAGE))
    need("Neha", False)
    # 4 the rule, and who was lost comes back
    step("4")
    reload()
    event("4: scroll")
    today_list()
    see("4: back", 6, text=js(PAGE))
    need("Neha")
    js("document.querySelector('h1').scrollIntoView({block:'center',behavior:'smooth'});1")
    time.sleep(1.6)
    fill("4", "Farhan", "a black kurta", "")
    see("4: refused", 5, text=js(PAGE))
    need("What is the next step")
    clear()
    # 5 one click: in two days again
    step("5")
    reload()
    today_list()
    see("5: buttons", 3)
    bx, by = until("(()=>{const a=[...document.querySelectorAll('[data-testid=stMarkdownContainer] p')],i=a.findIndex(e=>e.innerText.startsWith('Neha')),b=a.slice(i).find(e=>e.innerText.startsWith('Again'));if(!b)return null;b.scrollIntoView({block:'center'});const r=b.getBoundingClientRect(),q=devicePixelRatio;return [(screenX+(outerWidth-innerWidth*q)/2)+(r.x+r.width/2)*q,(screenY+outerHeight-innerHeight*q-Math.max(0,(outerWidth-innerWidth*q)/2))+(r.y+r.height/2)*q]})()", what="the button of Neha")
    u.SetCursorPos(round(bx) + 60, round(by) + 30)
    time.sleep(1)
    event("5: press")
    click(round(bx), round(by))
    time.sleep(2)
    see("5: moved", 5, text=js(PAGE))
    need("Neha", False)
    # 6 the morning message
    command("python morning.py", "6")
    phone("6", 1, 7)
    put_away()
    web.close()
    key("f10", 1)
    command("python check_me.py", "c")
    time.sleep(22)
    see("c: result", 9)
    key("f10", 1)
    r = subprocess.run([sys.executable, "check_me.py"], cwd=win.WORK, capture_output=True, text=True, encoding="utf-8")
    if "6 of 7" not in r.stdout:
        raise SystemExit("the work of this take is not right:\n" + r.stdout)
    import sqlite3
    event("database", rows=[list(x) for x in sqlite3.connect(db).execute("SELECT * FROM orders ORDER BY day")], today=str(today), soon=str(today + timedelta(2)))


if __name__ == "__main__":
    import ctypes.wintypes  # noqa: F401
    web.settings()
    os.environ.update(STREAMLIT_SERVER_HEADLESS="true", STREAMLIT_BROWSER_GATHER_USAGE_STATS="false", STREAMLIT_CLIENT_TOOLBAR_MODE="viewer")
    win.film("pfa_mini_crm", KIT, r"C:\diary", lesson, FILE)
