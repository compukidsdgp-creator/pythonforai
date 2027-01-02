"""Films the lesson 'Build a rain alert with me' on a real Windows computer (film-windows.yml): the real forecast of this day. The second city is one where it rains today."""
import datetime as dt
import json
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import film_free_website as web  # noqa: E402
import win  # noqa: E402
from win import command, edit_to, editor, event, goto, key, same, saved, shot, u, window, write  # noqa: E402

KIT, FILE = "rain-alert/build_it", "my_rain.py"
STEP = {p.stem[4]: p.read_text(encoding="utf-8") for p in (win.ROOT / "projects" / KIT / "steps").glob("step*.py")}
CITIES = ["Singapore", "Jakarta", "Bogor", "Kuala Lumpur", "Medan", "Manila", "Colombo", "Kandy", "Nairobi", "Kigali", "Mauritius", "Suva", "Lisbon", "Dublin", "Bergen", "Glasgow", "Porto", "Belem", "Manaus", "Quito", "Bogota", "Seattle", "Vancouver", "London", "Brisbane", "Darwin", "Cairns", "Kisangani", "Antananarivo", "Padang", "Pontianak"]


def ask(url, **q):
    for n in range(8):
        try:
            with urllib.request.urlopen(url + "?" + urllib.parse.urlencode(q), timeout=6) as r:
                return json.load(r)
        except OSError:
            if n == 7:
                raise
            time.sleep(.5)


def rainy():
    """The first city with rain later today, at least two hours from now."""
    for c in CITIES:
        try:
            g = ask("https://geocoding-api.open-meteo.com/v1/search", name=c, count=1)["results"][0]
            d = ask("https://api.open-meteo.com/v1/forecast", latitude=g["latitude"], longitude=g["longitude"], current="temperature_2m", hourly="precipitation_probability", timezone="auto")
        except Exception as e:
            print(c, type(e).__name__, flush=True)
            continue
        now = d["current"]["time"]
        wet = [h[11:] for h, p in zip(d["hourly"]["time"], d["hourly"]["precipitation_probability"]) if h > now and h[:10] == now[:10] and (p or 0) >= 70]
        print(c, now, wet, flush=True)
        if len(wet) > 1 and dt.datetime.fromisoformat(now[:11] + wet[0]) - dt.datetime.fromisoformat(now) > dt.timedelta(hours=1, minutes=30):
            return c, wet, [[h[11:], p] for h, p in zip(d["hourly"]["time"], d["hourly"]["precipitation_probability"]) if h > now and h[:10] == now[:10] and (p or 0) >= 60]
    raise SystemExit("no city with rain")


RETRY = '''"""Only on this rented computer: its way to the weather service is often cut. Every question is asked again until the real answer comes."""
try:
    import time
    import requests
    _one = requests.Session.request
    def _again(self, method, url, **k):
        k["timeout"] = 5
        for n in range(12):
            try:
                return _one(self, method, url, **k)
            except requests.RequestException:
                if n == 11:
                    raise
                time.sleep(.3)
    requests.Session.request = _again
except ImportError:
    pass
'''


def see(name, wait, **k):
    event(name, **k)
    shot(name.replace(": ", "_").replace(" ", "_"))
    time.sleep(wait)


def phone(name, timeout):
    begin = time.time()
    while not u.FindWindowW(None, "Practice phone"):
        if time.time() - begin > timeout:
            shot("problem")
            raise SystemExit("the phone did not come")
        time.sleep(.05)
    time.sleep(1.2)
    see(f"{name}: phone", 7)


def put_away():
    subprocess.run(["taskkill", "/F", "/FI", "WINDOWTITLE eq Practice phone"], capture_output=True)
    time.sleep(1)


def working():
    """Is a program of Python, besides this one, at work?"""
    return subprocess.run(["tasklist", "/FI", "IMAGENAME eq python.exe"], capture_output=True, text=True).stdout.lower().count("python.exe") > 1


def run(name, wait=7):
    command("python my_rain.py", name)
    begin = time.time()
    time.sleep(2.5)
    while working() and time.time() - begin < 70:
        time.sleep(.4)
    time.sleep(1.2)
    see(f"{name}: seen", wait, clock=dt.datetime.now().strftime("%H:%M"))


def step(n):
    editor()
    event(f"{n}: typing")
    edit_to(FILE, STEP[n])
    event(f"{n}: typed")
    time.sleep(1.2)


def close(part):
    kind = win.ctypes.WINFUNCTYPE(win.ctypes.c_bool, win.ctypes.c_void_p, win.ctypes.c_void_p)

    def one(h, _):
        b = win.ctypes.create_unicode_buffer(300)
        u.GetWindowTextW(win.ctypes.c_void_p(h), b, 300)
        if part in b.value:
            u.PostMessageW(win.ctypes.c_void_p(h), 0x10, 0, 0)
        return True
    u.EnumWindows(kind(one), 0)


def window_of(part, timeout=30):
    """Waits for the browser and makes it as large as the screen."""
    begin = time.time()
    while not web.find(part):
        if time.time() - begin > timeout:
            shot("problem")
            raise SystemExit(f"no window: {part}")
        time.sleep(.5)
    time.sleep(3)
    web.place(part, 0, 1920)
    time.sleep(1)


def start_here():
    env = {k: v for k, v in win.os.environ.items() if k != "CI"}
    subprocess.Popen(["explorer", str(win.WORK)])
    time.sleep(5)
    see("0: folder", 3)
    subprocess.Popen(["cmd", "/c", "start", "Get ready", "cmd", "/c", "start_here.bat"], cwd=win.WORK, env=env)
    time.sleep(2)
    event("0: start")
    time.sleep(13)
    see("0: ready", 5)
    key("enter", 1.5)
    subprocess.run(["taskkill", "/F", "/FI", "WINDOWTITLE eq Get ready*"], capture_output=True)
    close("File Explorer")
    time.sleep(1.5)


def lesson():
    city, _, wet = rainy()
    event("city", city=city, wet=[h for h, _ in wet], chances=[p for _, p in wet])
    code = win.WORK / FILE
    there = lambda n: STEP[n].replace('"Kolkata"', f'"{city}"')
    start_here()
    # the finished alert: the opening of the video
    code.write_text(there("5"), encoding="utf-8")
    command("python my_rain.py", "a")
    phone("a", 70)
    put_away()
    code.unlink()
    time.sleep(1)
    command("code my_rain.py", "1n")
    time.sleep(5)
    editor()
    event("1: typing")
    write(STEP["1"].rstrip("\n"))
    same(FILE, STEP["1"])
    event("1: typed")
    run("1")
    step("2")
    run("2", 10)                                               # the time of London, and the clock of Windows below
    step("3")
    run("3")
    step("4")
    run("4")
    step("5")
    run("5")
    editor()
    event("5b: typing")
    edit_to(FILE, there("5"))
    event("5b: typed")
    command("python my_rain.py", "5b")
    phone("5b", 70)
    put_away()
    key("f10", 1)
    command("python check_me.py", "c")
    time.sleep(8)
    see("c: result", 9)
    r = subprocess.run([sys.executable, "check_me.py"], cwd=win.WORK, capture_output=True, text=True, encoding="utf-8")
    if "6 of 7" not in r.stdout:
        raise SystemExit("the work of this take is not right:\n" + r.stdout)
    key("f10", 1)
    # the clock on GitHub: the file of the kit, then our own public page with real runs
    step_back = STEP["5"]                                       # the own city again, before the file goes to GitHub
    editor()
    event("6a: typing")
    edit_to(FILE, step_back)
    event("6a: typed")
    time.sleep(1)
    command("code rain.yml", "6")
    time.sleep(5)
    see("6: file", 9)
    subprocess.Popen([web.EDGE, "--new-window", PAGE])
    window_of("Edge")
    web.zoom(2)
    time.sleep(6)
    see("6: page", 9)
    web.close()


PAGE = "https://github.com/compukidsdgp-creator/pythonforai/actions/workflows/rain-kit.yml"


if __name__ == "__main__":
    web.settings()
    win.os.environ.pop("GITHUB_ACTIONS", None)                 # in the film this is a computer at home
    import site as packages
    (Path(packages.getsitepackages()[-1]) / "sitecustomize.py").write_text(RETRY, encoding="utf-8")
    win.film("pfa_weather_alert", KIT, r"C:\rain", lesson, FILE)
