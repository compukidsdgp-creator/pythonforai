"""Is your night watch right?   python check_me.py
It lets your my_watch.py live through invented mornings with invented websites. No real website is opened, and nothing is sent."""
import json
import random
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = ["Your program runs", "All is fine: no message", "A wrong page is found, although it says 200", "One dead website does not stop the others", "A message for every new problem", "The next morning it does not say the same again", "CHALLENGE: it says when a website is fine again"]
# what stands in the place of requests and send.py while the check runs
STAGE = r'''
import json, runpy, sys, types
JOB = json.load(open(sys.argv[2], encoding="utf-8")); OUT = []
class RequestException(OSError): pass
class ConnectionError(RequestException): pass
class Timeout(RequestException): pass
class HTTPError(RequestException): pass
class Response:
    def __init__(self, code, text): self.status_code, self.text, self.ok, self.content, self.reason = code, text, code < 400, text.encode(), ""
    def raise_for_status(self):
        if not self.ok: raise HTTPError(str(self.status_code))
def get(url, **k):
    what, words = JOB[url]
    if what == "dead": raise ConnectionError("('Connection aborted.', RemoteDisconnected('Remote end closed connection without response'))")
    if what == "slow": raise Timeout("Read timed out.")
    return Response({"error": 500, "gone": 404}.get(what, 200), f"<h1>{words}</h1>" if what == "fine" else "<h1>This web address is for sale</h1>")
m = types.ModuleType("requests"); m.__dict__.update(get=get, RequestException=RequestException, ConnectionError=ConnectionError, Timeout=Timeout, HTTPError=HTTPError)
m.exceptions = types.ModuleType("requests.exceptions"); m.exceptions.__dict__.update({k: v for k, v in m.__dict__.items() if isinstance(v, type)})
s = types.ModuleType("send"); s.send = lambda text="", *a, **k: OUT.append(str(text))
sys.modules.update({"requests": m, "requests.exceptions": m.exceptions, "send": s})
runpy.run_path(sys.argv[1], run_name="__main__")
json.dump(OUT, open(sys.argv[3], "w", encoding="utf-8"))
'''
SITES = ["Bakery", "Library", "Clinic", "Museum", "Garden", "Cinema"]


def mornings(r):
    """Six mornings: {name: what happens there}"""
    a, b, c, d, *rest = names = r.sample(SITES, 6)
    fine = dict.fromkeys(names, "fine")
    return names, (a, b, c, d), [fine, {**fine, a: "sale"}, {**fine, a: "sale", b: r.choice(["dead", "slow"])}, {**fine, b: "dead", c: r.choice(["error", "gone"])}, fine, {**fine, a: "sale", b: "dead", c: "error"}]


def live(here, names, days):
    """What was sent on every morning, or the reason why it stopped: [(messages, why)]"""
    out = []
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "stage.py").write_text(STAGE, encoding="utf-8")
        url = {n: f"https://{n.lower()}.example/" for n in names}
        (tmp / "sites.csv").write_text("name,url,words\n" + "".join(f"{n},{url[n]},Welcome to the {n}\n" for n in names), encoding="utf-8")
        for day in days:
            (tmp / "job.json").write_text(json.dumps({url[n]: [day[n], f"Welcome to the {n}"] for n in names}), encoding="utf-8")
            (tmp / "out.json").unlink(missing_ok=True)
            try:
                p = subprocess.run([sys.executable, str(tmp / "stage.py"), str(here / "my_watch.py"), str(tmp / "job.json"), str(tmp / "out.json")], cwd=tmp, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30)
            except subprocess.TimeoutExpired:
                out.append((None, "The program does not stop by itself"))
                continue
            if (tmp / "out.json").exists():
                out.append((json.loads((tmp / "out.json").read_text(encoding="utf-8")), ""))
            else:
                last, line = (p.stderr.strip().splitlines() or ["The program stopped before its end"])[-1], re.findall(r'my_watch\.py", line (\d+)', p.stderr)
                out.append((None, last[:110] + (f"  (line {line[-1]})" if line else "")))
    return out


def results(here=HERE, seed=None):
    """[(what, right?, hint)]"""
    here, r = Path(here), random.Random(seed)
    if not (here / "my_watch.py").exists():
        return [(n, False, "The file my_watch.py is not in this folder" if i == 0 else "First repair the line above") for i, n in enumerate(NAMES)]
    names, (a, b, c, d), days = mornings(r)
    got = live(here, names, days)
    if got[0][1]:
        return [(n, False, got[0][1] if i == 0 else "First repair the line above") for i, n in enumerate(NAMES)]
    says = lambda day, name: sum(name in m for m in got[day][0] or [])
    crash = got[2][1] or got[3][1]
    wrong = not got[1][1] and says(1, a) == 1 and len(got[1][0]) == 1
    new = not crash and wrong and says(2, b) == 1 and says(3, c) == 1 and not any(says(x, n) for x in range(4) for n in rest(names, (a, b, c)))
    quiet = new and says(2, a) == says(3, b) == 0 and says(5, a) == says(5, b) == says(5, c) == 1
    back = new and quiet and says(3, a) == says(4, b) == says(4, c) == 1 and len(got[4][0]) == 2
    any_message = any(m for m, _ in got)
    broke = next((w for _, w in got[1:] if w), "")
    silent = any(w in broke for w in ("Connection", "Timeout", "timed out"))     # a website did not answer, and the program did not catch it
    none = broke if broke and not silent else "No message came at all. bad = [] stands above the loop, bad.append(...) inside it, send(...) in the last loop"
    first = got[1][0] or []
    unnamed = first and not any(n in m for m in first for n in names)
    return [(NAMES[0], True, ""), (NAMES[1], got[0][0] == [] and any_message, none if not any_message else "if not fine: only then bad.append(...)"),
            (NAMES[2], wrong, none if not any_message else broke if got[1][1] else 'The message does not say the name. Is the f there?   f"Problem: {name}"' if unnamed else "A message came only later. Look at the last loop: if name not in before" if not first and says(2, a) + says(3, a) + says(4, a) else 'fine = page.ok and site["words"] in page.text'),
            (NAMES[3], not crash, (f"{crash}. Put try and except requests.RequestException around the request" if silent else crash) if crash else ""),
            (NAMES[4], new, ("First repair the line above" if crash or not wrong else 'for name in bad: if name not in before: send(...)') if any_message else none),
            (NAMES[5], quiet, "before is read at the top, and memory.write_text(...) is the last line, with every problem of today" if new else "First repair the line above"),
            (NAMES[6], back, "Look at before: which of these names are not in bad any more?")]


def rest(names, used):
    return [n for n in names if n not in used]


def main(here=HERE):
    print("\n  Checking my_watch.py: six mornings, six invented websites\n")
    done = []
    for what, ok, hint in results(here):
        done.append(bool(ok))
        print(f"  [{'x' if ok else ' '}] {what}" + ("" if ok else f"\n      HINT: {hint}"))
    print(f"\n  {sum(done)} of 7." + (" Your night watch is right." if all(done[:6]) else " Repair the first empty box.") + (" And the challenge, too!" if all(done) else "") + "\n")
    return 0 if all(done[:6]) else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(*sys.argv[1:2]))
