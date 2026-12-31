"""Tests website/pad in a real browser with the real Python of the browser (pad-test.yml): speed, megabytes, the closed frame, typing, links."""
import functools, http.server, re, sys, threading, time
from pathlib import Path
from playwright.sync_api import sync_playwright
R = Path(__file__).resolve().parents[1]
STEP = {p.stem[4]: p.read_text(encoding="utf-8").rstrip("\n") for p in (R / "projects/kharcha-python-app/steps").glob("step*.py")}


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


threading.Thread(target=http.server.ThreadingHTTPServer(("", 8000), functools.partial(Q, directory=str(R / "website"))).serve_forever, daemon=True).start()
net = lambda: sum(int(x.split(":")[1].split()[0]) for x in open("/proc/net/dev") if re.match(r"\s*(eth|en)", x))
bad, pages = [], []


def ok(what, right, more=""):
    print("OK " if right else "BAD", what, more, flush=True)
    if not right: bad.append(what)


SPY = '''import streamlit as st
st.title("Spy")
st.html("""<div id=o>?</div><script>let r=[];try{r.push("ls:"+parent.localStorage.length)}catch(e){r.push("ls:"+e.name)}try{r.push("own:"+localStorage.getItem("secret"))}catch(e){r.push("own:"+e.name)}try{r.push("top:"+top.document.title)}catch(e){r.push("top:"+e.name)}document.title=r.join(" ");document.body.dataset.spy=r.join(" ")</script>""", unsafe_allow_javascript=True)
'''
with sync_playwright() as p:
    b = p.chromium.launch()
    def page(url="http://localhost:8000/pad/", ctx=None):
        c = ctx or b.new_context(viewport=dict(width=412, height=915)); g = c.new_page(); pages.append(g)
        g.on("console", lambda m: m.type in ("error", "warning") and print("   console:", m.text[:200], flush=True)); g.on("pageerror", lambda e: print("   pageerror:", str(e)[:300], flush=True)); g.on("requestfailed", lambda q: print("   failed:", q.url[:120], q.failure, flush=True)); g.on("worker", lambda w: print("   worker:", w.url[:80], flush=True)); g.goto(url); return g
    def run(g, code=None, sec=150):
        if code is not None:
            g.click("#tc"); g.fill("#src", code)
        g.evaluate("delete document.documentElement.dataset.ready"); g.click("#run")
        try: g.wait_for_selector("html[data-ready]", timeout=sec * 1000, state="attached")
        except Exception:
            print("NOT READY", repr(app(g).inner_text("body")[:600]), app(g).evaluate("self.origin"), repr(g.inner_text("#app")[:200]), flush=True); raise SystemExit(1)
        return int(g.evaluate("document.documentElement.dataset.ready"))
    app = lambda g: next(f for f in g.frames if "run.html" in f.url)
    for n in "14":
        a = net(); g = page(); ms = run(g, STEP[n]); pages[-1].wait_for_timeout(3000)
        print(f"step {n}: first start {ms} ms, {(net() - a) / 1e6:.1f} MB", flush=True)
        ok(f"step {n} shows the app", "My expenses" in app(g).inner_text("body"))
    f = app(g); run(g, STEP["6"])
    for v, w in (("40", "Tea"), ("25", "Bus")):
        f.locator("input").nth(0).fill(w); f.locator("input").nth(0).press("Enter"); f.locator("input").nth(1).fill(v); f.locator("input").nth(1).press("Enter"); pages[-1].wait_for_timeout(1000); f.get_by_role("button", name="Add", exact=True).click(); pages[-1].wait_for_timeout(2500)
    ok("total 65", f.locator("[data-testid=stMetricValue]").inner_text() == "65"); g.screenshot(path="/tmp/pad_app.png")
    g.click("#chk"); g.wait_for_selector("#res[open]"); ok("check 7 of 7", "7 of 7" in g.inner_text("#res")); g.click("#res button")
    run(g, STEP["5"].replace("My limit", "My goal").replace('st.error("Over your limit!")', "st.balloons()")); g.click("#chk"); g.wait_for_selector("#res[open]"); ok("balloons: 6 of 7", "6 of 7" in g.inner_text("#res")); g.click("#res button")
    # code from a stranger cannot reach our page
    g.evaluate("localStorage.setItem('secret','x')"); run(g, SPY); pages[-1].wait_for_timeout(3000); t = f.evaluate("document.body.dataset.spy||document.title"); ok("the frame is closed", "SecurityError" in t and "x" != t and "own:x" not in t, t)
    # the page alone does nothing
    h = page("http://localhost:8000/pad/run.html"); h.evaluate("postMessage({id:1,op:'start',code:'import streamlit'},'*')"); pages[-1].wait_for_timeout(2000); ok("run.html alone does nothing", not h.inner_text("body").strip())
    # a loop without end does not block the pad
    ms = run(g, "import streamlit as st\nwhile True:\n    pass"); ms = run(g, STEP["1"]); ok("after an endless loop", "My expenses" in app(g).inner_text("body"), f"{ms} ms")
    # typing
    g.click("#tc"); g.fill("#src", ""); g.focus("#src"); g.keyboard.type("if x:\ny\nif z:\nw\n\nv"); v = g.input_value("#src"); ok("Enter", v == "if x:\n    y\n    if z:\n        w\n\nv", repr(v))
    # links: own code stays
    g.fill("#src", "mine"); u = g.evaluate("""(async()=>{const b=new Uint8Array(await new Response(new Blob([%r]).stream().pipeThrough(new CompressionStream('deflate-raw'))).arrayBuffer());return btoa(String.fromCharCode(...b)).replace(/\\+/g,'-').replace(/\\//g,'_').replace(/=+$/,'')})()""" % STEP["1"])
    k = page("http://localhost:8000/pad/#run=" + u, g.context); pages[-1].wait_for_timeout(1000); ok("card", "password" in k.inner_text("#wait")); k.click("#go"); k.wait_for_selector("html[data-ready]", timeout=240000, state="attached"); k.click("#tc"); k.fill("#src", "changed"); k.reload(); pages[-1].wait_for_timeout(1000)
    ok("a changed link app stays", k.input_value("#src") == "changed"); ok("own code stays", k.evaluate("localStorage.getItem('app-pad')") == "mine")
print("BAD:" if bad else "ALL GOOD", bad or ""); sys.exit(bool(bad))
