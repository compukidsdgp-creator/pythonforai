"""Films the lesson 'A quotation that Python counts' on a real Windows computer (film-windows.yml): VS Code on the left, the ready page on the right, the free AI on this computer.
The wrong number of the AI (100 T-shirts) is not prepared: it is what gemma4:e2b reads in this message."""
import json
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import film_free_website as web  # noqa: E402
import win  # noqa: E402
from film_lead_form import browser, front, js, no_streamlit, reload, see, spot, until  # noqa: E402
from win import click, command, edit_to, editor, event, key, same, shot, terminal, u, write  # noqa: E402

KIT, FILE = "quotation-desk/build_it", "my_quote.py"
STEP = {p.stem[4]: p.read_text(encoding="utf-8") for p in (win.ROOT / "projects" / KIT / "steps").glob("step*.py")}
PAGE = "(document.querySelector('[data-testid=stMain]')||document.body).innerText"
ZOYA = "60 kurte chahiye school ke liye, 20 M aur 40 L"
ROHAN = "Need 100 T-shirts, 50 M, 50 L, before Friday"
DOWN = Path.home() / "Downloads"


def need(text, there=True):
    got = js(PAGE) or ""
    if (text in got) != there:
        shot("problem")
        raise SystemExit(f"another story: {text} {there}\n{got}")


def top(css, text=""):
    """Moves the page, so that this thing stands near the top."""
    js(f"[...document.querySelectorAll({json.dumps(css)})].filter(e=>e.innerText.includes({json.dumps(text)})).at(-1).scrollIntoView({{block:'start',behavior:'smooth'}});1")
    time.sleep(1.6)


def press(text, css="button"):
    at = spot(css, text)
    while True:                                                 # two equal places mean that the page stands still
        time.sleep(.4)
        if at == (now := spot(css, text)):
            break
        at = now
    u.SetCursorPos(at[0] + 60, at[1] + 30)
    time.sleep(.4)
    click(*at)


def read(name, person, message, total):
    front()
    event(f"{name}: fill", person=person, message=message)
    for css, text in (("input[type=text]", person), ("textarea", message)):
        click(*spot(css))
        key("ctrl+a", .2)
        write(text, 1.7)
        time.sleep(.3)
    key("tab", 1.2)
    event(f"{name}: read")
    press("Read the message")
    until(f"[...document.querySelectorAll('h2')].some(e=>e.innerText.includes({json.dumps(total)}))&&!document.querySelector('[data-testid=stStatusWidget]')", 150, total)
    event(f"{name}: answer")
    time.sleep(.5)
    top("[data-testid=stDataFrame]")
    see(f"{name}: seen", 6, text=js(PAGE))


def cell(row, text):
    """Writes into the column pieces of the table. The table is a picture, so the mouse goes to the place where the cell stands."""
    x, y, w = until("(()=>{const r=document.querySelector('[data-testid=stDataFrame]').getBoundingClientRect(),q=devicePixelRatio;return [(screenX+(outerWidth-innerWidth*q)/2)+r.x*q,(screenY+outerHeight-innerHeight*q-Math.max(0,(outerWidth-innerWidth*q)/2))+r.y*q,r.width*q]})()", what="the table")
    q = js("devicePixelRatio")
    at = round(x + w * .8), round(y + (35 * row + 17) * q)
    click(*at)
    time.sleep(.15)
    click(*at)
    time.sleep(.8)
    event(f"cell {row}", text=text)
    key("ctrl+a", .3)
    for c in text:
        write(c)
        time.sleep(.3)
    key("enter", 2)


def step(n):
    editor()
    event(f"{n}: typing")
    edit_to(FILE, STEP[n])
    event(f"{n}: typed")
    time.sleep(1)


def run(n, part):
    command("python my_quote.py", n)
    time.sleep(2)
    got = subprocess.run([sys.executable, FILE], cwd=win.WORK, capture_output=True, text=True).stdout
    if part not in got:
        raise SystemExit(f"{n}: another story: {got}")
    see(f"{n}: result", 7, got=got)


def lesson():
    code, book = win.WORK / FILE, win.WORK / "orders.db"
    env = {k: v for k, v in os.environ.items() if k != "CI"}
    subprocess.Popen(["explorer", str(win.WORK)])
    time.sleep(5)
    see("0: folder", 3)
    subprocess.Popen(["cmd", "/c", "start", "Get ready", "cmd", "/c", "start_here.bat"], cwd=win.WORK, env=env)
    time.sleep(2)
    event("0: start")
    time.sleep(20)
    see("0: ready", 5)
    subprocess.run(["taskkill", "/F", "/FI", "WINDOWTITLE eq Get ready*"], capture_output=True)
    subprocess.run(["powershell", "-NoProfile", "-Command", "(New-Object -ComObject Shell.Application).Windows() | ForEach-Object { $_.Quit() }"], capture_output=True)
    time.sleep(1.5)
    # the finished desk: the opening of the video
    code.write_text(STEP["4"], encoding="utf-8")
    command("streamlit run page.py", "a")
    time.sleep(7)
    browser()
    read("a", "Zoya", ZOYA, "25,200")
    top("h2", "Total")
    event("a: yes")
    press("The customer said yes")
    until("[...document.querySelectorAll('h3')].some(e=>e.innerText=='Orders')", 30, "the order")
    top("h3", "Orders")
    see("a: order", 5, text=js(PAGE))
    web.close()
    no_streamlit()
    for f in (code, book):
        f.unlink(missing_ok=True)
    # 1 the price
    command("code " + FILE, "1n")
    time.sleep(4)
    editor()
    event("1: typing")
    write(STEP["1"].rstrip("\n"))
    same(FILE, STEP["1"])
    event("1: typed")
    run("1", "420")
    # 2 all lines
    step("2")
    run("2", "27000")
    # 3 the same product together
    step("3")
    run("3", "25200")
    # 4 the page, and the AI reads
    editor()
    event("4p: typing")
    edit_to(FILE, STEP["3"][:STEP["3"].index("\n\nprint(")].rstrip() + "\n")
    event("4p: typed")
    command("streamlit run page.py", "4")
    time.sleep(7)
    browser()
    read("4", "Zoya", ZOYA, "25,200")
    need("is not in", False)
    front()
    key("ctrl+home", 1)
    js("document.querySelector('h1').scrollIntoView({block:'center'});1")
    time.sleep(1)
    read("4x", "Rohan", ROHAN, "30,000")                        # 100 and 50: the AI took the total for a size
    time.sleep(3)
    # 5 Python compares
    step("4")
    reload()
    read("5", "Rohan", ROHAN, "30,000")
    need("50 is not in the table")
    cell(1, "50")
    until("[...document.querySelectorAll('h2')].some(e=>e.innerText.includes('20,000'))", 30, "the right total")
    time.sleep(1)
    need("is not in", False)
    see("5: right", 5, text=js(PAGE))
    # 6 the paper and the order
    top("h2", "Total")
    old = set(DOWN.glob("*.pdf"))
    event("6: pdf")
    press("PDF for the customer")
    begin = time.time()
    while not (new := set(DOWN.glob("*.pdf")) - old):
        if time.time() - begin > 30:
            shot("problem")
            raise SystemExit("no PDF came")
        time.sleep(.1)
    see("6: saved", 3)
    event("6: yes")
    press("The customer said yes")
    until("[...document.querySelectorAll('h3')].some(e=>e.innerText=='Orders')", 30, "the order")
    top("h3", "Orders")
    see("6: order", 4, text=js(PAGE))
    press("new")
    time.sleep(2)
    need("in work")
    see("6: in work", 4)
    web.close()
    os.startfile(new.pop())
    time.sleep(6)
    web.place("quotation", 560, 1100)
    see("6: paper", 9)
    subprocess.run(["taskkill", "/F", "/IM", "msedge.exe"], capture_output=True)
    time.sleep(1)
    terminal()
    key("f12", 4)                                              # the first terminal still runs the page
    key("f10", 1)
    command("python check_me.py", "c")
    time.sleep(4)
    see("c: result", 9)
    key("f10", 1)
    r = subprocess.run([sys.executable, "check_me.py"], cwd=win.WORK, capture_output=True, text=True, encoding="utf-8")
    if "6 of 7" not in r.stdout:
        raise SystemExit("the work of this take is not right:\n" + r.stdout)


if __name__ == "__main__":
    import ctypes.wintypes  # noqa: F401
    web.settings()
    os.environ.update(STREAMLIT_SERVER_HEADLESS="true", STREAMLIT_BROWSER_GATHER_USAGE_STATS="false", STREAMLIT_CLIENT_TOOLBAR_MODE="viewer")
    print(subprocess.run([sys.executable, "ai.py"], cwd=win.ROOT / "projects" / KIT, capture_output=True, text=True))        # the first answer of a model takes longer
    threading.Thread(target=win.helpers_first, daemon=True).start()
    win.film("pfa_quotation", KIT, r"C:\quote", lesson, FILE)
