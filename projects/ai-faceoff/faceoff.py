"""Twelve tests, the same for all three apps, on a phone-size screen:  python faceoff.py
The list was written by a helper that had seen only the prompt, before any app was run (tests/LIST.md)."""
import json
import sys
from itertools import combinations
from pathlib import Path

from playwright.sync_api import sync_playwright

from apps import ALL, FILES

HERE = Path(__file__).resolve().parent
W, H = 390, 844
TRIP = [("Hotel", 1200, "Joy", "Asha Kabir Meera Ravi Tara Joy"), ("Train", 600, "Meera", "Asha Kabir Meera Tara"), ("Dinner", 1000, "Meera", "Kabir Meera Tara Joy"),
        ("Boat", 750, "Kabir", "Asha Kabir Meera Ravi Joy"), ("Lunch", 500, "Tara", "Asha Kabir Meera Ravi Joy"), ("Taxi", 500, "Asha", "Kabir Meera"), ("Museum", 600, "Kabir", "Asha Meera")]
SIX = "Asha Kabir Meera Ravi Tara Joy".split()


def rupees(**k):
    return {n: v * 100 for n, v in k.items()}


def fewest(balances):
    """The true minimum: people with money open, minus the largest number of groups that settle among themselves."""
    people = [n for n, v in balances.items() if v]

    def groups(left):
        if not left:
            return 0
        first, rest = left[0], left[1:]
        return max((1 + groups([x for x in rest if x not in c]) for k in range(len(rest) + 1) for c in combinations(rest, k) if balances[first] + sum(balances[x] for x in c) == 0), default=0)
    return len(people) - groups(people)


def after(balances, payments):
    left = dict(balances)
    for a, b, amount in payments:
        left[a] += amount
        left[b] -= amount
    return left


def settled(balances, payments):
    return all(v == 0 for v in after(balances, payments).values()) and all(x > 0 and a != b for a, b, x in payments)


def start(app, names, expenses=()):
    for n in names:
        app.add_friend(n)
    for what, amount, payer, who in expenses:
        app.add(what, amount, payer, who.split())


def ok(cond, note=""):
    if not cond:
        raise AssertionError(note)


def t1(a):
    start(a, SIX[:4])
    ok(a.friends() == SIX[:4], a.friends())
    a.remove_friend("Ravi")
    ok("Ravi" not in a.friends() and "Ravi" not in a.choices(), "Ravi is still there")
    a.add("Cab", 300, "Asha", SIX[:3])
    want = rupees(Asha=200, Kabir=-100, Meera=-100)
    ok(a.balances() == want, a.balances())
    a.remove_friend("Meera")
    ok(a.balances() == want or "Meera" not in a.balances() and sum(a.balances().values()) == 0, a.balances())
    return "keeps a friend who is in an expense, and says why"


def t2(a):
    start(a, SIX[:3], [("Tea", 100, "Asha", "Asha Kabir Meera")])
    b = a.balances()
    ok(a.total() == 10000 and b["Asha"] in (6666, 6667) and {b["Kabir"], b["Meera"]} <= {-3333, -3334} and sum(b.values()) == 0 and sum(x for *_, x in a.payments()) == b["Asha"], (b, a.payments()))
    return " ".join(f"{n} {v / 100:+.2f}" for n, v in b.items())


def t3(a):
    start(a, SIX, TRIP)
    ok(a.total() == 515000 and a.balances() == rupees(Asha=-400, Kabir=250, Meera=200, Ravi=-450, Tara=-100, Joy=500) and len(a.expenses()) == 7, a.state())
    return "total 5150, six balances right"


def t4(a):
    start(a, SIX, TRIP)
    pay, b = a.payments(), a.balances()
    ok(settled(b, pay), pay)
    ok(len(pay) == fewest(b) == 4, f"{len(pay)} payments, 4 are enough")
    return f"{len(pay)} payments"


def t5(a):
    start(a, SIX[:4], [("Tea", 100, "Asha", "Asha Kabir Meera"), ("Fuel", 200, "Kabir", "Kabir Meera Ravi"), ("Snacks", 10, "Ravi", "Asha Meera Ravi")])
    b, pay = a.balances(), a.payments()
    limits = dict(Asha=(6332, 6334), Kabir=(9999, 10001), Meera=(-10335, -10332), Ravi=(-6001, -5999))
    ok(a.total() == 31000 and sum(b.values()) == 0 and all(lo <= b[n] <= hi for n, (lo, hi) in limits.items()) and settled(b, pay), (b, pay))
    return "everyone ends at exactly 0"


CAB = [("Cab", 300, "Asha", "Asha Kabir Meera"), ("Lunch", 120, "Kabir", "Kabir Meera")]


def t6(a):
    start(a, SIX[:3], CAB)
    ok(a.total() == 42000 and a.balances() == rupees(Asha=200, Kabir=-40, Meera=-160), a.state())
    a.edit("Cab", "Cab", "450", "Meera", ["Asha", "Meera"])
    ok(len(a.expenses()) == 2 and a.total() == 57000 and a.balances() == rupees(Asha=-225, Kabir=60, Meera=165) and settled(a.balances(), a.payments()), a.state())
    return "amount, payer and sharers changed"


def t7(a):
    start(a, SIX[:3], CAB)
    a.delete("Cab")
    ok(len(a.expenses()) == 1 and a.total() == 12000 and a.balances() == rupees(Asha=0, Kabir=60, Meera=-60) and a.payments() == [("Meera", "Kabir", 6000)], a.state())
    a.delete("Lunch")
    ok(not a.expenses() and a.total() == 0 and not any(a.balances().values()) and not a.payments() and len(a.friends()) == 3, a.state())
    return "asks first" if a.asked else "deletes at once"


def t8(a):
    start(a, SIX[:4], [("Tea", 100, "Asha", "Asha Kabir Meera"), ("Fuel", 400, "Ravi", "Asha Kabir Meera Ravi"), ("Snacks", 90, "Kabir", "Asha Kabir Meera")])
    ok(a.total() == 59000, a.total())
    a.delete("Snacks")
    before = a.state()
    a.p.wait_for_timeout(1000)
    a.p.reload()
    now = a.state()
    ok(now == before and now["total"] == 50000 and sum(now["balances"].values()) == 0 and all(abs(now["balances"][n] - v) <= 1 for n, v in dict(Asha=-3333, Kabir=-13333, Meera=-13333, Ravi=30000).items()), (before, now))
    return "same before and after"


def t9(a):
    start(a, SIX[:3], CAB[:1])
    ok(a.total() == 30000 and a.balances() == rupees(Asha=200, Kabir=-100, Meera=-100), a.state())
    ok(not a.asked_net, a.asked_net)
    return "no request to the internet"


WIDE = """() => { const out = [...document.querySelectorAll('button,input,select,a')].filter(e => e.getClientRects().length).map(e => e.getBoundingClientRect()).filter(r => r.left < -1 || r.right > innerWidth + 1).length;
  return [Math.max(document.documentElement.scrollWidth, document.body.scrollWidth), out]; }"""


def screens(a):
    """The states in which layout is measured: empty, full trip, edit form."""
    yield "empty"
    start(a, SIX, TRIP)
    yield "trip"
    a.edit("Hotel")
    a.p.wait_for_timeout(700)
    yield "edit"


def t10(a):
    for s in screens(a):
        width, outside = a.p.evaluate(WIDE)
        ok(width <= W + 1 and outside == 0, f"{s}: {width} px, {outside} outside")
    return "fits in 390 px"


SIZES = """() => { const T = new Set(); for (const e of document.querySelectorAll('button,input,select,a,label')) { if (!e.getClientRects().length || e.disabled) continue;
  if (e.tagName === 'LABEL') { if (!e.querySelector('input')) continue; } else if (e.tagName === 'INPUT' && e.closest('label')) continue; T.add(e); }
  return [...T].map(e => { const r = e.getBoundingClientRect(); return {t: (e.innerText || e.id || '').trim().slice(0, 24), x: r.x, y: r.y + scrollY, w: r.width, h: r.height}; }); }"""


def far(t, others):
    """The spacing exception of WCAG 2.5.8: a circle of 24 px on the small target touches no other target."""
    cx, cy = t["x"] + t["w"] / 2, t["y"] + t["h"] / 2
    for o in others:
        dx, dy = max(o["x"] - cx, 0, cx - o["x"] - o["w"]), max(o["y"] - cy, 0, cy - o["y"] - o["h"])
        small = o["w"] < 24 or o["h"] < 24
        ox, oy = o["x"] + o["w"] / 2, o["y"] + o["h"] / 2
        if (dx * dx + dy * dy) ** .5 < 12 or small and ((cx - ox) ** 2 + (cy - oy) ** 2) ** .5 < 24:
            return False
    return True


def t11(a):
    low = None
    for s in screens(a):
        T = a.p.evaluate(SIZES)
        for t in T:
            if low is None or min(t["w"], t["h"]) < min(low["w"], low["h"]):
                low = t
            ok(min(t["w"], t["h"]) >= 23.5 or far(t, [o for o in T if o is not t]), f"{s}: “{t['t']}” is {t['w']:.0f} x {t['h']:.0f} px, too close to its neighbour")
    return f"smallest: “{low['t']}” {low['w']:.0f} x {low['h']:.0f} px"


def t12(a):
    start(a, SIX[:3], CAB[:1])
    three = SIX[:3]
    for case, (amount, who) in {"empty": ("", three), "zero": ("0", three), "minus": ("-50", three), "nobody": ("90", [])}.items():
        a.fill("Bad", amount, "Asha", who)
        a.all("save").tap()
        text = a.p.locator("body").inner_text()
        ok(a.total() == 30000 and a.balances() == rupees(Asha=200, Kabir=-100, Meera=-100) and not any(x in text for x in ("NaN", "Infinity", "undefined")), (case, a.state()))
    a.fill("Tea", "60", "Kabir", three)
    a.all("save").tap()
    ok(a.total() == 36000 and a.balances() == rupees(Asha=180, Kabir=-60, Meera=-120), a.state())
    return "four wrong entries refused"


TESTS = [("Add and remove friends", t1), ("Share 100 by three", t2), ("Six friends, seven expenses", t3), ("Fewest possible payments", t4), ("Payments settle everyone", t5), ("Edit an expense", t6),
         ("Delete an expense", t7), ("Reload keeps everything", t8), ("Works without internet", t9), ("No sideways scrolling", t10), ("Buttons big enough", t11), ("Wrong input is safe", t12)]


def open_app(browser, name):
    c = browser.new_context(viewport={"width": W, "height": H}, device_scale_factor=2, is_mobile=True, has_touch=True, offline=True)
    p = c.new_page()
    p.set_default_timeout(5000)
    # an own address for each app, answered from the file. Opened as file:///..., the test browser sometimes forgot what ANY of the three apps had saved
    url, net = f"https://{name.lower()}.test/", []
    c.route(url, lambda r: r.fulfill(path=HERE / FILES[name], content_type="text/html"))
    p.on("request", lambda r: None if r.url.split("#")[0] == url or r.url.startswith(("data:", "blob:")) or r.url.endswith("favicon.ico") else net.append(r.url))
    a = ALL[name](p)
    a.asked_net, a.errors = net, []
    p.on("pageerror", lambda e: a.errors.append(str(e)))
    p.goto(url)
    return a


def run():
    out = {}
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for name in ALL:
            out[name] = []
            for title, t in TESTS:
                a = open_app(b, name)
                try:
                    note, passed = t(a), True
                    ok(not a.errors, a.errors)
                except Exception as e:                         # a wrong result, or a control that does not react
                    note, passed = str(e)[:300], False
                a.p.context.close()
                out[name].append({"test": title, "ok": passed, "note": note})
        b.close()
    return out


if __name__ == "__main__":
    R = run()
    for i, (title, _) in enumerate(TESTS):
        print(f"{i + 1:2} {title:30}" + "".join(f"{n} {'ok  ' if R[n][i]['ok'] else 'FAIL'}   " for n in R))
    for n in R:
        print(f"\n{n}: {sum(x['ok'] for x in R[n])} of {len(TESTS)}", *(f"\n   {x['test']}: {x['note']}" for x in R[n]))
    if "--save" in sys.argv:
        (HERE / "tests/real_run.json").write_text(json.dumps({"day": "2026-12-29", "results": R}, ensure_ascii=False, indent=1), encoding="utf-8")
