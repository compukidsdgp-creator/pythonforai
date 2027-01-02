"""Is your rain alert right?   python check_me.py
It starts your my_rain.py with an invented sky over an invented city, three times. No internet is used, and nothing is sent."""
import json
import random
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = ["Your program runs", "It knows the time of the city", "No rain, no message", "Rain this evening: one message with the right hour", "The rain of this morning and of tomorrow does not count", "59 is not enough, 60 is rain", "CHALLENGE: all rainy hours are in the message"]
# what stands in the place of the real files while the check runs
STAGE = r'''
import json, runpy, sys, types
from datetime import datetime, timedelta
SKY, OUT = json.load(open(sys.argv[2])), dict(sent=[], asked=[], names=[])
class Answer:
    status_code, ok = 200, True
    def __init__(self, d): self.d = d
    def json(self): return self.d
    def raise_for_status(self): pass
def get(url, params=None, **k):
    from urllib.parse import urlparse, parse_qsl
    at = urlparse(url)
    if at.netloc != "api.open-meteo.com" or at.path.rstrip("/") != "/v1/forecast":
        raise requests.ConnectionError(f"There is no weather at this address: {url}")
    q = {**dict(parse_qsl(at.query)), **dict(params or {})}
    OUT["asked"].append({a: str(b) for a, b in q.items()})
    zone = str(q.get("timezone", "GMT"))
    shift = 0 if zone.upper() in ("GMT", "UTC") else SKY["offset"]
    lists = lambda x: x if isinstance(x, (list, tuple)) else str(x).split(",")
    now = datetime.fromisoformat(SKY["now"]) + timedelta(seconds=shift)
    d = dict(utc_offset_seconds=shift, timezone=zone)
    if "current" in q:
        d["current"] = {"time": now.strftime("%Y-%m-%dT%H:%M"), "interval": 900, **{n: 29.5 for n in lists(q["current"])}}
    if "hourly" in q:
        day = now.replace(hour=0, minute=0)
        times = [day + timedelta(hours=h) for h in range(24 * int(q.get("forecast_days", 7)))]
        d["hourly"] = {"time": [t.strftime("%Y-%m-%dT%H:%M") for t in times],
                       **{n: [SKY["rain"].get((t - timedelta(seconds=shift)).strftime("%Y-%m-%dT%H"), 10) if n == "precipitation_probability" else 29.5 for t in times] for n in lists(q["hourly"])}}
    return Answer(d)
def send(text="", *a): OUT["sent"].append(str(text))
import requests
requests.get = get
requests.request = requests.Session.request = lambda *a, **k: get(a[-1] if isinstance(a[-1], str) and "//" in a[-1] else k.get("url", ""), k.get("params"))
requests.Session.get = lambda self, url, params=None, **k: get(url, params)
for name, parts in dict(places=dict(find=lambda n: OUT["names"].append(str(n)) or {"latitude": 1.5, "longitude": 2.5}), send=dict(send=send)).items():
    m = types.ModuleType(name); m.__dict__.update(parts); sys.modules[name] = m
try:
    runpy.run_path(sys.argv[1], run_name="__main__")
except SystemExit:
    pass                                                     # a program may end itself
json.dump(OUT, open(sys.argv[3], "w"))
'''


def sky(r, kind):
    """One day. The city is 5 to 9 hours ahead of London. Returns the sky and the hours that must be in the message."""
    offset = r.choice([5, 6, 7, 8, 9]) * 3600
    day = datetime(2027, r.randint(3, 9), r.randint(3, 25))
    now = day.replace(hour=r.randint(8, 10), minute=r.choice([0, 15, 30, 45]))                         # the time in the city
    hours = sorted(r.sample(range(15, 23), 3)) if kind == "rain" else [r.randint(16, 22)] if kind == "edge" else []
    rain = {day + timedelta(hours=h): r.randint(65, 95) for h in hours}
    if kind == "edge":
        rain = {day + timedelta(hours=hours[0]): 60, day + timedelta(hours=hours[0] - 2): 59}
    rain[day + timedelta(hours=r.randint(2, 6))] = 90                                                  # it rained in the early morning
    rain[day + timedelta(days=1, hours=r.randint(9, 20))] = 95                                         # and tomorrow it will
    utc = timedelta(seconds=offset)
    return dict(now=(now - utc).strftime("%Y-%m-%dT%H:%M"), offset=offset, rain={(t - utc).strftime("%Y-%m-%dT%H"): c for t, c in rain.items()}), [f"{h:02d}" for h in hours], now


def run(here, one):
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "stage.py").write_text(STAGE, encoding="utf-8")
        (tmp / "sky.json").write_text(json.dumps(one))
        try:
            p = subprocess.run([sys.executable, str(tmp / "stage.py"), str(here / "my_rain.py"), str(tmp / "sky.json"), str(tmp / "out.json")], cwd=tmp, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
        except subprocess.TimeoutExpired:
            return None, "", "The program does not stop by itself"
        if (tmp / "out.json").exists():
            return json.loads((tmp / "out.json").read_text()), p.stdout, ""
        lines = p.stderr.strip().splitlines() or ["The program stopped before its end"]
        number = re.findall(r'my_rain\.py", line (\d+)', p.stderr)
        return None, p.stdout, lines[-1] + (f"  (line {number[-1]})" if number else "")


def hours_in(text):
    """15:00, 3 PM, 3 p.m., 15 o'clock and 15 h are the same hour."""
    text = re.sub(r"([ap])\.\s?m\.?", r"\1m", text, flags=re.I)
    found = {f"{int(h):02d}" for h in re.findall(r"\b([01]?\d|2[0-3]):\d\d(?!\s*[ap]m)", text, re.I)} | {f"{int(h):02d}" for h in re.findall(r"\b(\d{1,2})\s*(?:h\b|o.clock|बजे)", text)}
    for h, _, half in re.findall(r"\b(\d{1,2})(:\d\d)?\s*([ap]m)", text, re.I):
        found.add(f"{int(h) % 12 + (12 if half.lower() == 'pm' else 0):02d}")
    return found


def results(here=HERE, seed=None):
    """[(what, right?, hint)]"""
    here, r = Path(here), random.Random(seed)
    if not (here / "my_rain.py").exists():
        return [(n, False, "The file my_rain.py is not in this folder" if i == 0 else "First repair the line above") for i, n in enumerate(NAMES)]
    got = {}
    for kind in ("rain", "dry", "edge"):
        one, want, now = sky(r, kind)
        out, text, why = run(here, one)
        if why:
            return [(n, False, why if i == 0 else "First repair the line above") for i, n in enumerate(NAMES)]
        got[kind] = (out["sent"], want, now, text, out["asked"])
    sent, want, now, text, asked = got["rain"]
    zone = any(a.get("timezone", "GMT").lower() in ("auto", "asia/kolkata", "asia/calcutta") for a in asked)
    place = all(a.get("latitude") == "1.5" and a.get("longitude") == "2.5" for a in asked)

    def hours(message, want, now):
        """The hours of the message, without the time of now and without the beginning in "14:00 to 15:00"."""
        return hours_in(message) - {f"{now.hour:02d}"} - {f"{int(h) - 1:02d}" for h in want if f"{int(h) - 1:02d}" not in want}
    one = len(sent) == 1
    told = hours(sent[0], want, now) if one else set()
    later = one and bool(told) and told <= set(want)
    return [(NAMES[0], place, "latitude and longitude come from find(city). Do not change them"), (NAMES[1], zone, 'question["timezone"] = "auto", before the line with requests.get'),
            (NAMES[2], bool(sent) and not got["dry"][0], "if wet: send(...). Only then" if got["dry"][0] else "No message came at all, also not for rain"),
            (NAMES[3], one and want[0] in told, 'send(f"... {wet[0]}"): the first rainy hour. And send stands outside of the loop'),
            (NAMES[4], later, "if hour > now and hour.startswith(today) and chance >= 60:"),
            (NAMES[5], len(got["edge"][0]) == 1 and hours(got["edge"][0][0], *got["edge"][1:3]) == set(got["edge"][1]), "chance >= 60, not > 60"),
            (NAMES[6], later and told == set(want), '", ".join(wet) makes one text from the whole list')]


def main(here=HERE):
    print("\n  Checking my_rain.py with an invented sky\n")
    done = []
    for what, ok, hint in results(here):
        done.append(bool(ok))
        print(f"  [{'x' if ok else ' '}] {what}" + ("" if ok else f"\n      HINT: {hint}"))
    print(f"\n  {sum(done)} of 7." + (" Your rain alert is right." if all(done[:6]) else " Repair the first empty box.") + (" And the challenge, too!" if all(done) else "") + "\n")
    return 0 if all(done[:6]) else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(*sys.argv[1:2]))
