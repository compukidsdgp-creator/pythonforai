"""Skill to Job in a real browser: six people answer, every report must make sense. Pictures with PICS=folder."""
import datetime
import functools
import http.server
import json
import os
import threading
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

WEB = Path(__file__).resolve().parents[2] / "website"
ADS = ""          # filled below
PEOPLE = {
    "commerce_kolkata": dict(edu="grad", exp="0", skills=dict(excel=2, accounts=2, gst=1), langs=["l_en", "l_hi", "l_bn"], acts=["shop"], ints=["finance"], places=[], time="10"),
    "college_python": dict(edu="college", exp="0", skills=dict(python=2, sql=1, git=1), langs=["l_en", "l_hi"], acts=["project"], ints=["data", "software"], places=["Bengaluru"], time="20"),
    "class12_speaker": dict(edu="c12", exp="0", skills=dict(customer=1), langs=["l_hi"], acts=["debate", "volunteer"], ints=["retail", "support"], places=[], time="5"),
    "tester_2years": dict(edu="grad", exp="3", skills=dict(testing=3, java=2, sql=2, linux=2), langs=["l_en", "l_ta"], acts=[], ints=[], places=[], time="5"),
    "senior_sales": dict(edu="grad", exp="9", skills=dict(sales=3, customer=3, excel=2), langs=["l_en", "l_hi"], acts=["captain"], ints=["sales"], places=["Mumbai"], time="5"),
    "school_child": dict(edu="school", exp="0", skills=dict(design=1), langs=["l_hi"], acts=["art"], ints=["design"], places=[], time="5"),
}


@pytest.fixture(scope="module")
def base():
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(WEB)))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{s.server_port}"
    s.shutdown()


@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        b = p.chromium.launch(); yield b; b.close()


def advert_list():
    """Made-up adverts in the form of tools/jobs/adzuna.py: no real advert is kept in this repository."""
    o = json.loads((WEB / "assets/jobs/openings.json").read_text(encoding="utf-8")); S, K, C = o["sectors"], o["skills"], o["cities"]
    now = datetime.datetime.now(datetime.timezone.utc); day = now.date().isoformat()
    mk = lambda i, t, s, c, k, l=0: [t, f"Example Company {i}", [C.index(x) for x in c], f"https://www.adzuna.in/details/{i}", day, l, None, S.index(s), [K.index(x) for x in k]]
    rows = [mk(1, "Accounts Trainee", "finance", ["Kolkata"], ["excel", "accounts"]), mk(2, "Fresher Python Developer", "software", ["Bengaluru"], ["python", "sql"]), mk(3, "Data Analyst Intern", "data", [], ["excel", "sql"]), mk(4, "Customer Care Fresher", "support", ["Kolkata"], ["customer", "communication"]), mk(5, "Store Trainee", "retail", ["Patna"], ["sales"]), mk(6, "Graphic Design Intern", "design", ["Pune"], ["design"])]
    rows.append(["<img src=x onerror=alert(1)>", "Example Company 7", [], "https://www.adzuna.in/details/7", day, 0, None, S.index("finance"), [K.index("excel")]])
    return json.dumps(dict(source="Adzuna", checked=now.isoformat(), cities=C, sectors=S, skills=K, rows=rows))


ADS = advert_list()


def new(browser, base, w=390, h=844, **k):
    c = browser.new_context(viewport=dict(width=w, height=h), **k); g = c.new_page(); g.bad = []; g.sent = []
    g.on("pageerror", lambda e: g.bad.append(str(e))); g.on("request", lambda r: g.sent.append((r.method, r.url)))
    g.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) else r.fulfill(body=ADS, content_type="application/json") if "jobs-data" in r.request.url else r.fulfill(path=str(WEB / "assets/jobs" / r.request.url.split("/")[-1])) if "raw.githubusercontent" in r.request.url and not r.request.url.endswith("x") else r.abort())
    g.goto(base + "/skill-to-job.html"); g.wait_for_selector("#go"); return g


def shot(g, n):
    if os.environ.get("PICS"): Path(os.environ["PICS"]).mkdir(exist_ok=True); g.screenshot(path=f"{os.environ['PICS']}/{n}.png", full_page=True)


def pick(g, k, n):
    """Tap the skill, open its group first if it is closed, then choose the level."""
    g.evaluate("k => { const b = document.querySelector(`[data-add=\"${k}\"]`), d = b && b.closest('details'); if (d) d.open = true; }", k)
    if g.locator(f'[data-add="{k}"]').count(): g.click(f'[data-add="{k}"]')
    g.check(f'[data-sk="{k}"] input[value="{n}"]', force=True)


def answer(g, p, n=""):
    g.click("#go")
    for key in ("edu", "exp", "skills", "langs", "acts", "ints", "places", "time"):
        if p["edu"] == "school" and key in ("exp", "places"): continue
        v = p[key]
        if key == "skills": [pick(g, k, x) for k, x in v.items()]
        else: [g.click(f'.chip[data-k="{k}"]') for k in ([v] if isinstance(v, str) else v)]
        if n: shot(g, f"{n}_{key}")
        g.click("#nx")


@pytest.mark.parametrize("who", PEOPLE)
def test_report(browser, base, who):
    p = PEOPLE[who]; g = new(browser, base, *((1280, 900) if who in ("college_python", "senior_sales") else (390, 844)), reduced_motion="reduce")
    answer(g, p, who if who == "college_python" else ""); g.wait_for_selector("#cv"); assert g.is_visible("#sk") and not g.is_visible("#skip"); shot(g, "map_" + who); g.click("#sk"); g.wait_for_selector("#rep"); shot(g, "short_" + who); g.evaluate("document.getElementById('rep').classList.add('full'); document.querySelectorAll('.jobs').forEach(e => e.classList.add('all'))")
    shot(g, "report_" + who)
    r = g.evaluate("(()=>{const r=analyse(A);return {top:r.top.map(q=>q.s),score:r.top.map(q=>q.score),jobs:r.jobs.map(q=>[q.j.t,q.j.co,q.j.l,q.j.y,q.j.c,q.j.s,Math.round(q.score),q.have,q.miss]),next:r.next,open:r.open.length}})()")
    print(who, json.dumps(r, ensure_ascii=False)[:2600])
    assert not g.bad and g.evaluate("document.documentElement.scrollWidth <= innerWidth")
    text = g.inner_text("#rep")
    assert "undefined" not in text and "NaN" not in text and "null" not in text
    if p["ints"]: assert p["ints"][0] in r["top"]
    if p["exp"] == "0": assert all(j[2] <= 1 or j[3] <= 1 for j in r["jobs"])
    if p["places"]: assert all(not j[4] or set(j[4]) & set(p["places"]) for j in r["jobs"])
    ads = g.locator(".adz").count(); assert (ads > 0) == (p["exp"] in "01" and p["edu"] != "school"), ads
    if ads: b = g.locator(".adz").first.bounding_box(); assert b["width"] >= 116 and b["height"] >= 23 and "More for beginners" in text
    assert g.evaluate("D.jobs.every(j => !j.u.includes('adzuna'))") and "Example Company" not in str(r["jobs"])
    if p["edu"] == "school": assert g.locator(".job").count() == 0 and "Apply" not in text
    assert all(u.startswith(("http://127", "https://raw.g", "https://www.googletagmanager")) and m in ("GET", "HEAD") for m, u in g.sent), g.sent


def test_hindi_light_and_animation(browser, base):
    g = new(browser, base, 1280, 900); shot(g, "home_dark"); g.click("#lng"); g.click("#th"); shot(g, "home_hi_light")
    answer(g, PEOPLE["college_python"]); was = 0; heard = set()
    for t in (60, 1800, 4200, 7000, 9800):
        g.wait_for_timeout(t - was); was = t; shot(g, f"run_{t}"); heard.add(g.inner_text("#cap"))
        assert g.is_visible("#sk") is False or t > 7000
    ink = "(() => { const c = document.querySelector('#cv'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 3; i < d.length; i += 4) n += d[i] > 40; return n / d.length * 4; })()"
    g.click("#rp"); g.click("#pp"); assert g.evaluate(ink) > .01, "the map is never empty, also not at the start"
    g.select_option("#sp", "2"); g.click("#pp"); g.wait_for_selector("#sk:visible", timeout=15000); g.click("#sk"); g.wait_for_selector("#rep"); shot(g, "report_hi_light"); assert not g.bad and len(heard) >= 4


def test_phone_start_and_change(browser, base):
    g = new(browser, base); shot(g, "home_phone"); p = PEOPLE["class12_speaker"]; answer(g, p, "phone"); g.click("#skip"); g.wait_for_selector("#rep"); assert "never left this device" in g.inner_text(".toast")
    assert g.locator(".job:visible").count() <= 10 and not g.is_visible("#pl"); g.click('.tabs a[href="#pl"]'); assert g.is_visible("#pl") and g.is_visible("#safe")
    g.check('#plan [data-p="a"]'); assert "1 of" in g.inner_text(".pg"); g.reload(); g.wait_for_selector("#lr"); g.click("#lr"); g.click('.tabs a[href="#pl"]'); assert g.is_checked('#plan [data-p="a"]')
    g.click("#ch"); assert g.locator('.chip[aria-pressed="true"]').count() == 1; g.click('[data-go="2"]'); assert g.is_checked('[data-sk="customer"] input[value="1"]'); g.click("#fin"); g.click("#skip"); g.click('.tabs a[href="#pl"]')
    g.click("#sc"); g.wait_for_selector("#cd img"); shot(g, "card"); g.click("#rm"); assert g.is_visible("#go") and not g.locator("#lr").count() and g.evaluate("sessionStorage.length + (localStorage.getItem('pfa-stj-plan') ? 1 : 0)") == 0 and not g.bad


def test_own_and_known_words(browser, base):
    g = new(browser, base); g.click("#go"); g.click('[data-k="grad"]'); g.click("#nx"); g.click('[data-k="0"]'); g.click("#nx"); assert g.is_disabled("#nx")
    for w in ("Tally", "<b>Zari</b>", "Beauty", "communication"): g.fill("#nw", w); g.press("#nw", "Enter")
    assert "activities" in g.inner_text("#am") and g.evaluate("JSON.stringify([A.skills, A.own])") == '[{"accounts":1},{"<b>Zari</b>":1,"Beauty":1}]' and g.locator("legend b").count() == 0
    g.click('[data-sk="accounts"] input[value="0"]', force=True); assert g.is_disabled("#nx") and g.evaluate("ownIn({t:'Beauty Advisor'}, A).length") == 1


def test_keyboard_only(browser, base):
    g = new(browser, base, 1280, 900, reduced_motion="reduce"); g.focus("#go"); g.keyboard.press("Enter"); g.focus('[data-k="college"]'); g.keyboard.press("Space"); g.focus("#nx"); g.keyboard.press("Enter"); g.focus('[data-k="0"]'); g.keyboard.press("Enter"); g.focus("#nx"); g.keyboard.press("Enter")
    g.focus('[data-add="excel"]'); g.keyboard.press("Enter"); assert g.evaluate("document.activeElement.name") == "s-excel"; g.keyboard.press("ArrowRight"); g.keyboard.press("ArrowRight"); assert g.evaluate("A.skills.excel") == 3 and not g.bad


def test_lessons_only_when_online(browser, base):
    g = new(browser, base, 1280, 900, reduced_motion="reduce"); p = dict(PEOPLE["commerce_kolkata"], ints=["data"], skills=dict(excel=2)); answer(g, p); g.click("#sk"); assert not g.locator('a[href^="learn/"]').count()
    g.evaluate("LES = [{slug: 'for-loops', name: 'For loops'}, {slug: 'variables', name: 'Variables'}]; report(analyse(A))"); assert g.locator('#pl a[href="learn/for-loops.html"], #next a[href^="learn/"]').count() >= 1 and "Start the free animated lesson" in g.inner_text("#next")


def test_no_data_says_so(browser, base):
    c = browser.new_context(); g = c.new_page(); g.route("**/*.json", lambda r: r.abort()); g.goto(base + "/skill-to-job.html"); g.wait_for_selector("h2"); assert "could not be loaded" in g.inner_text("main")
