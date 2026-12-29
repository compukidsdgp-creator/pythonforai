"""Browser test for every lesson (or the ones named): players, animation against real Python, run box, all challenges, both languages, phone to desktop.

python3 learn/test_all.py [slug ...]      PYODIDE_DIR=folder uses a local copy of Python instead of the internet"""
import difflib, hashlib, http.server, json, os, re, subprocess, sys, tempfile, threading
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT, PYO, TMP = Path(__file__).resolve().parents[1], Path(os.environ.get("PYODIDE_DIR", "/none")), Path(tempfile.mkdtemp()); sys.path.insert(0, str(ROOT / "learn"))
import tracer
subprocess.run([sys.executable, ROOT / "learn/build_learn.py", "--preview", TMP], check=True, stdout=subprocess.DEVNULL)
class H(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".mjs": "text/javascript", ".wasm": "application/wasm"}
    def end_headers(s): s.send_header("Access-Control-Allow-Origin", "*"); super().end_headers()
    def log_message(s, *a): pass
    def translate_path(s, p): n = p.split("?")[0].split("/")[-1]; return str((PYO if "/pyo/" in p else TMP) / n)
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); U = f"http://127.0.0.1:{srv.server_port}/"
ALL = {f.parent.name: json.loads(f.read_text(encoding="utf-8")) for f in sorted((ROOT / "learn/lessons").glob("*/lesson.json"))}
if PYO.exists():
    for f in TMP.glob("*-lesson.html"): f.write_text(re.sub(r"https://cdn\.jsdelivr\.net/npm/pyodide@[\d.]+/", U + "pyo/", f.read_text()))
BAD = []
def ck(slug, name, ok, info=""):
    if not ok: BAD.append(f"{slug}: {name}"); print("BAD", slug, name, info, flush=True)


def alike(slug):
    """A lesson must have its own examples: no program or challenge that is nearly the same as one in another lesson."""
    parts = lambda L: [("program " + p["id"], tracer.plain(p["code"])) for p in L["programs"]] + [("challenge " + t["id"], tracer.plain(t["solution"])) for t in L["tasks"]]
    for n, a in parts(ALL[slug]):
        for other in ALL:
            if other != slug:
                for m, b in parts(ALL[other]):
                    if min(len(a), len(b)) > 45 and difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() > .92: ck(slug, f"{n} is almost the same as {other} {m}", False)


def stage(slug, g):
    """The animation must print exactly what Python prints, with the first values and with others."""
    for i in range(g.evaluate("WS.n")):
        g.evaluate("i => WS.tab(i)", i)
        for turn in range(3):
            if turn:
                for x in g.locator("#flds [data-f]").all():
                    if x.evaluate("e => e.tagName") == "SELECT": n = x.locator("option").count(); x.select_option(index=turn % n)
                    else: x.fill(["7", "-3"][turn - 1] if x.get_attribute("type") == "number" else ["Tara", "9 to 5"][turn - 1])
            code, out, inp, bad = (g.evaluate(f"WS.{k}()") for k in ("code", "out", "inputs", "bad")); real, err = tracer.run(code, inp)
            ck(slug, f"animation tab {i + 1}, values {turn + 1}", out == real and bool(err) == bad, f"{code!r} shows {out!r}, Python {real!r} {err}")
            for q, a in g.evaluate("WS.asked ? WS.asked() : []"): ck(slug, f"road tab {i + 1}, values {turn + 1}", str(bool(eval(q, {}))) == a, f"{q} is not {a}")      # the road: every answer on a sign is Python's answer
        n = 0
        while g.is_enabled("#mnext") and n < 60: g.click("#mnext"); n += 1
        ck(slug, f"animation tab {i + 1} ends", 0 < n < 60)


def lesson(slug, b):
    L, F = ALL[slug], f"{U}{slug}-lesson.html"; er = []; alike(slug)
    g = b.new_page(viewport=dict(width=1280, height=900)); g.on("pageerror", lambda e: er.append(str(e))); g.goto(F); g.add_style_tag(content="html{scroll-behavior:auto!important}"); g.wait_for_timeout(300)
    W = lambda: g.wait_for_function("!document.querySelector('#go').disabled", timeout=120000)
    if L["watch"]["kind"] != "ring": stage(slug, g)
    for p in L["programs"]:
        g.click(f"#pt-{p['id']}"); a = f"#p-{p['id']} "; n = int(g.get_attribute(a + "input[type=range]", "max")); g.click(a + ".nx"); [g.keyboard.press("ArrowRight") for _ in range(n - 1)]
        ck(slug, f"program {p['id']}", g.inner_text(a + ".po pre").rstrip() == tracer.run(p["code"], p.get("inputs", []))[0].rstrip())
    g.click("#go"); W(); real, err = tracer.run(L["play"], [x for x in L["play_input"].split("\n") if x]); ck(slug, "run box", not err and g.inner_text("#res").strip() == real.strip(), g.inner_text("#res"))
    for k in L["tasks"]:
        a = f"#a-{k['id']} "; g.click(f"#at-{k['id']}"); g.click(a + ".ck"); W(); ck(slug, f"{k['id']} unsolved", "Not yet" in g.inner_text(a + ".fbx"), g.inner_text(a + ".fbx"))
        g.click(a + ".hb"); g.fill(a + ".ts", k["solution"]); g.click(a + ".sh"); W(); ck(slug, f"{k['id']} steps", g.locator(a + ".mine .pl").count() == 1); g.click(a + ".ck"); W(); ck(slug, f"{k['id']} solved", "Correct" in g.inner_text(a + ".fbx"), g.inner_text(a + ".fbx"))
    ck(slug, "finish card", g.is_visible("#fin")); ck(slug, "page errors", not er, er)
    pics = Path(os.environ.get("PICS", TMP)); pics.mkdir(exist_ok=True)
    for w, h in ((1280, 900), (820, 1100), (390, 844), (320, 640)):
        m = b.new_page(viewport=dict(width=w, height=h)); m.on("pageerror", lambda e: er.append(str(e))); m.goto(F); m.add_style_tag(content="html{scroll-behavior:auto!important}")
        for lang in ("en", "hi"):
            for i in range(3 if L["watch"]["kind"] != "ring" else 1): m.click("#mnext") if m.is_enabled("#mnext") else 0
            m.evaluate("document.querySelector('#mach').scrollIntoView()"); m.wait_for_timeout(700); m.screenshot(path=pics / f"{slug}-{w}-{lang}.png")
            ck(slug, f"width {w} {lang}", m.evaluate("document.documentElement.scrollWidth") <= w, m.evaluate("document.documentElement.scrollWidth")); m.click("#lng"); m.click("#mreset")
        m.close()
    ck(slug, "page errors on small screens", not er, er); g.close(); print("done", slug, flush=True)


with sync_playwright() as p:
    b = p.chromium.launch()
    for s in sys.argv[1:] or ALL: lesson(s, b)
F = ROOT / "learn/tested.json"; seen = json.loads(F.read_text()) if F.exists() else {}                 # only a tested version can be approved or published
for s in sys.argv[1:] or ALL:
    if any(x.startswith(s + ":") for x in BAD): seen.pop(s, None)
    else: seen[s] = hashlib.sha256((ROOT / f"learn/lessons/{s}/lesson.json").read_bytes()).hexdigest()[:16]
F.write_text(json.dumps(seen, indent=1, sort_keys=True) + "\n")
print(f"{len(sys.argv[1:] or ALL)} lessons tested, {len(BAD)} problems"); sys.exit(1 if BAD else 0)
