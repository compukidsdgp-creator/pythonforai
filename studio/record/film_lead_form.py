"""Films the lesson 'An enquiry desk for a shop' on a real Windows computer (film-windows.yml): VS Code on the left, the real page on the right, the free AI on this computer.
The waiting time of the customer is measured in the page itself, from the click to the answer."""
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import film_free_website as web  # noqa: E402
import win  # noqa: E402
from win import click, command, edit_to, editor, event, key, same, shot, terminal, u, window, write  # noqa: E402

KIT, FORM, BOARD = "lead-desk/build_it", "my_form.py", "my_board.py"
STEP = {p.stem[4]: p.read_text(encoding="utf-8") for p in (win.ROOT / "projects" / KIT / "steps").glob("step*.py")}
X, PORT = 1200, 9222                                            # the page stands right of this line
BEHEN = "Behen ki shaadi hai, 10 March se pehle 8 lehenga chahiye"


def see(name, wait, **k):
    event(name, **k)
    shot(name.replace(": ", "_").replace(" ", "_"))
    time.sleep(wait)


# ---- the browser: we look where a field is, and then the mouse and the keyboard do the work
def js(code):
    import websocket
    tabs = [t for t in json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json", timeout=10)) if t["type"] == "page" and "127.0.0.1:85" in t["url"] or t["type"] == "page" and "localhost:85" in t["url"]]
    ws = websocket.create_connection(tabs[0]["webSocketDebuggerUrl"], suppress_origin=True, timeout=20)
    ws.send(json.dumps({"id": 1, "method": "Runtime.evaluate", "params": {"expression": code, "returnByValue": True}}))
    while (r := json.loads(ws.recv())).get("id") != 1:
        pass
    ws.close()
    return r["result"]["result"].get("value")


def until(code, timeout=60, what=""):
    begin = time.time()
    while time.time() - begin < timeout:
        try:
            if (v := js(code)):
                return v
        except Exception as e:
            last = e
        time.sleep(.05)
    shot("problem")
    raise SystemExit(f"never true: {what or code}")


def spot(css, text=""):
    """The middle of a thing of the page, on the screen."""
    x, y = until(f"(()=>{{const e=[...document.querySelectorAll({json.dumps(css)})].find(e=>e.innerText.includes({json.dumps(text)})||!{json.dumps(text)});if(!e)return null;e.scrollIntoView({{block:'nearest'}});const r=e.getBoundingClientRect(),q=devicePixelRatio,b=(outerWidth-innerWidth*q/q)/2;return [(screenX+(outerWidth*1-innerWidth*q)/2)+(r.x+r.width/2)*q,(screenY+outerHeight-innerHeight*q-Math.max(0,(outerWidth-innerWidth*q)/2))+(r.y+r.height/2)*q]}})()", what=css + text)
    return round(x), round(y)


def front():
    """The browser in front of the editor."""
    for h in web.find("Edge"):
        h = win.ctypes.c_void_p(h)
        u.keybd_event(0x12, 0, 0, 0)                            # Windows allows it only after a key
        u.SetForegroundWindow(h)
        u.keybd_event(0x12, 0, 2, 0)
        u.BringWindowToTop(h)
    time.sleep(.6)


def browser(port=8501):
    subprocess.Popen([web.EDGE, f"--remote-debugging-port={PORT}", "--remote-allow-origins=*", r"--user-data-dir=C:\edge_film", "--no-first-run", "--disable-features=SpellcheckService,msSpellcheck", "--new-window", f"http://localhost:{port}"])
    until("document.querySelector('h1')&&1", 90, "the page")
    time.sleep(1)
    web.place("Edge", X, 1920 - X)
    time.sleep(1)
    web.page()
    key("ctrl+0", .5)
    web.zoom(3)
    time.sleep(1.5)
    event(f"page {port}", rect=js("[screenX,screenY,outerWidth,outerHeight,innerWidth,innerHeight,devicePixelRatio]"))
    shot(f"page_{port}")


def reload():
    """The file was saved: R runs the page again."""
    front()
    click(1900, 560)
    key("f5", 1)
    until("document.querySelector('h1')&&1", 40)
    time.sleep(2)


def fill(name, person, need):
    """Writes the enquiry, presses Send, and measures how long the customer waits."""
    front()
    event(f"{name}: fill", person=person, need=need)
    for css, text in (("input[type=text]", person), ("textarea", need)):
        x, y = spot(css)
        click(x, y)
        key("ctrl+a", .2)
        write(text, 1.7)
        time.sleep(.4)
    key("tab", 1.2)
    x, y = spot("button p", "Send")
    u.SetCursorPos(x + 90, y + 30)
    time.sleep(.3)
    js("window.__t=null;window.__c=null;document.addEventListener('pointerdown',()=>{window.__c=performance.now();const i=setInterval(()=>{const e=[...document.querySelectorAll('[data-testid=stAlert]')].find(e=>e.innerText.includes(" + json.dumps(person) + ")&&!e.closest('[data-stale=true]'));if(e){window.__t=performance.now();clearInterval(i)}},10)},{once:true,capture:true});1")
    event(f"{name}: send")
    click(x, y)
    until("window.__t", 120, "the answer")
    seconds = round(js("(window.__t-window.__c)/1000"), 2)
    event(f"{name}: answer", seconds=seconds)
    shot(f"{name}_answer")
    return seconds


def messages():
    boxes = sorted(Path(tempfile.gettempdir()).glob("tmp*/inbox.txt"), key=lambda p: p.stat().st_mtime)
    return [json.loads(x)[1] for x in boxes[-1].read_text(encoding="utf-8").splitlines()] if boxes else []


def what_hangs():
    """Where does the page stand still?"""
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "py-spy"])
    import psutil
    for p in psutil.process_iter(["name", "cmdline"]):
        line = " ".join(p.info["cmdline"] or [])
        if "streamlit" in line or "practice_phone" in line:
            print(p.pid, line, subprocess.run(["py-spy", "dump", "--pid", str(p.pid)], capture_output=True, text=True).stdout[-3500:], flush=True)
    print(subprocess.run(["ollama", "ps"], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout, [str(x) for x in Path(tempfile.gettempdir()).glob("tmp*/inbox.txt")], tempfile.gettempdir(), flush=True)


def phone(name, count, wait=4):
    begin = time.time()
    while len(messages()) < count:
        if time.time() - begin > 150:
            shot("problem")
            what_hangs()
            raise SystemExit("no message came")
        time.sleep(.05)
    event(f"{name}: sent")
    h = window("Practice phone")
    u.MoveWindow(win.ctypes.c_void_p(h), 560, 500, 620, 540, True)
    time.sleep(.8)
    see(f"{name}: phone", wait, messages=messages())


def put_away():
    subprocess.run(["taskkill", "/F", "/FI", "WINDOWTITLE eq Practice phone"], capture_output=True)
    for b in Path(tempfile.gettempdir()).glob("tmp*/inbox.txt"):
        b.unlink(missing_ok=True)
    time.sleep(1)


def no_streamlit():
    subprocess.run(["taskkill", "/F", "/IM", "streamlit.exe"], capture_output=True)
    terminal()
    key("ctrl+c", 1)


def step(n, file):
    editor()
    event(f"{n}: typing")
    edit_to(file, STEP[n])
    event(f"{n}: typed")
    time.sleep(1)


def new_file(name, n):
    command("code " + name, f"{n}n")
    time.sleep(4)
    editor()
    event(f"{n}: typing")
    write(STEP[n].rstrip("\n"))
    same(name, STEP[n])
    event(f"{n}: typed")


def lesson():
    form, board, rows = win.WORK / FORM, win.WORK / BOARD, win.WORK / "enquiries.csv"
    env = {k: v for k, v in os.environ.items() if k != "CI"}
    subprocess.Popen(["explorer", str(win.WORK)])
    time.sleep(5)
    see("0: folder", 3)
    subprocess.Popen(["cmd", "/c", "start", "Get ready", "cmd", "/c", "start_here.bat"], cwd=win.WORK, env=env)
    time.sleep(2)
    event("0: start")
    time.sleep(16)
    see("0: ready", 5)
    subprocess.run(["taskkill", "/F", "/FI", "WINDOWTITLE eq Get ready*"], capture_output=True)
    subprocess.run(["powershell", "-NoProfile", "-Command", "(New-Object -ComObject Shell.Application).Windows() | ForEach-Object { $_.Quit() }"], capture_output=True)
    time.sleep(1.5)
    # the finished desk: the opening of the video
    form.write_text(STEP["4"], encoding="utf-8")
    board.write_text(STEP["6"], encoding="utf-8")
    command("streamlit run my_form.py", "a")
    time.sleep(6)
    browser()
    fill("a", "Pooja", BEHEN)
    phone("a", 1, 5)
    put_away()
    web.close()
    no_streamlit()
    for f in (form, board, rows):
        f.unlink(missing_ok=True)
    time.sleep(1)
    # 1 the form
    new_file(FORM, "1")
    command("streamlit run my_form.py", "1")
    time.sleep(6)
    browser()
    fill("1", "Ravi", "Cotton saree ka price kya hai?")
    see("1: seen", 5)
    # 2 save
    step("2", FORM)
    reload()
    fill("2", "Meera", "Need 40 T-shirts with print for our college fest next Friday")
    time.sleep(1)
    terminal()
    key("f12", 4)                                              # a second terminal: the first one runs the page
    command("code enquiries.csv", "2c")
    time.sleep(4)
    see("2: file", 6)
    command("code my_form.py", "3o")
    time.sleep(3)
    # 3 the AI first: the customer waits
    step("3", FORM)
    reload()
    slow = fill("3", "Asha", "3 school uniforms, size 30, before Monday")
    phone("3", 1, 6)
    put_away()
    # 4 answer first
    step("4", FORM)
    reload()
    fast = fill("4", "Imran", "Papa ke liye 2 shirt, size 42. Kal shop aa raha hoon")
    phone("4", 1, 5)
    put_away()
    if fast * 3 > slow:
        raise SystemExit(f"the order makes no difference here: {slow} and {fast}")
    # the AI is wrong
    fill("5x", "Kabir", "Wrong number sorry")
    phone("5x", 1, 6)
    put_away()
    web.close()
    # 5 the board
    command("python practice.py", "5p")
    time.sleep(2)
    see("5: practice", 2)
    new_file(BOARD, "5")
    command("streamlit run my_board.py", "5")
    time.sleep(6)
    browser(8502)
    event("5: sorting")
    until("!document.querySelector('[data-testid=stStatusWidget]')&&[...document.querySelectorAll('h2')].length==3", 200, "the board")
    time.sleep(1)
    see("5: board", 8, text=js("(document.querySelector('[data-testid=stMain]')||document.body).innerText"))
    # 6 you decide
    step("6", BOARD)
    reload()
    until("document.querySelectorAll('button p').length>1", 60)
    see("6: buttons", 3)
    x, y = spot("[data-testid=stMarkdownContainer] p", "Wrong number")
    u.SetCursorPos(x, y)
    bx, by = until("(()=>{const a=[...document.querySelectorAll('[data-testid=stMarkdownContainer] p')],i=a.findIndex(e=>e.innerText.includes('Wrong number')),b=a.slice(i).find(e=>e.innerText=='Not a buyer');const r=b.getBoundingClientRect(),q=devicePixelRatio;return [(screenX+(outerWidth-innerWidth*q)/2)+(r.x+r.width/2)*q,(screenY+outerHeight-innerHeight*q-Math.max(0,(outerWidth-innerWidth*q)/2))+(r.y+r.height/2)*q]})()", what="the button of Kabir")
    time.sleep(1.5)
    event("6: press")
    click(round(bx), round(by))
    time.sleep(2.5)
    js("[...document.querySelectorAll('h2')].at(-1).scrollIntoView({block:'start',behavior:'smooth'});1")
    time.sleep(1.5)
    see("6: moved", 6, text=js("(document.querySelector('[data-testid=stMain]')||document.body).innerText"))
    web.close()
    terminal()
    key("ctrl+c", 1.5)
    key("f10", 1)
    command("python check_me.py", "c")
    time.sleep(22)
    see("c: result", 9)
    key("f10", 1)
    r = subprocess.run([sys.executable, "check_me.py"], cwd=win.WORK, capture_output=True, text=True, encoding="utf-8")
    if "6 of 7" not in r.stdout:
        raise SystemExit("the work of this take is not right:\n" + r.stdout)
    event("sorted", memory=json.loads((win.WORK / "sorted.json").read_text(encoding="utf-8")), rows=rows.read_text(encoding="utf-8"))


if __name__ == "__main__":
    import ctypes.wintypes  # noqa: F401
    web.settings()
    os.environ.update(STREAMLIT_SERVER_HEADLESS="true", STREAMLIT_BROWSER_GATHER_USAGE_STATS="false", STREAMLIT_CLIENT_TOOLBAR_MODE="viewer")
    subprocess.run(["ollama", "run", "gemma4:e2b", "hello"], capture_output=True, timeout=600)        # the first answer of a model takes longer
    t = time.time()
    print(subprocess.run([sys.executable, "-c", "import ai,time; [print(ai.sort(x), round(time.time()-T,1)) for T in [time.time()] for x in ('one saree today', 'price of a shirt')]; ai.MEMORY.unlink()"], cwd=win.ROOT / "projects" / KIT, capture_output=True, text=True), round(time.time() - t, 1))
    print(subprocess.run(["ollama", "ps"], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout)
    import threading
    threading.Thread(target=win.helpers_first, daemon=True).start()
    win.film("pfa_lead_form", KIT, r"C:\desk", lesson, FORM)
