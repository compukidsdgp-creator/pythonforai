"""Pictures of the home page and the menu with every outside style, on GitHub. The later "Learn" link is put in for the test."""
import functools, http.server, os, threading
from pathlib import Path
from playwright.sync_api import sync_playwright
W = Path(__file__).resolve().parents[2] / "website"; O = Path(os.environ.get("PICS", "/tmp/pics")); O.mkdir(exist_ok=True)
s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(W))); threading.Thread(target=s.serve_forever, daemon=True).start(); b = f"http://127.0.0.1:{s.server_port}"
with sync_playwright() as p:
    br = p.chromium.launch()
    for w in (1024, 1110, 1150, 1200, 1280, 1366, 1440, 1920, 390):
        g = br.new_page(viewport=dict(width=w, height=800)); g.goto(b + "/index.html"); g.wait_for_timeout(2500)
        g.evaluate("""()=>{const a=document.querySelector('.nav-links a[href="blog.html"]');if(a&&!document.querySelector('.nav-links a[href="learn.html"]')){const n=a.cloneNode();n.textContent='Learn';n.href='learn.html';a.before(n)}}"""); g.wait_for_timeout(300)
        print("home", w, g.evaluate("""(()=>{const v=e=>e&&e.offsetParent?e.getBoundingClientRect():0,n=v(document.querySelector('.nav-links')),L=[...document.querySelectorAll('.nav-links > *')].filter(e=>e.offsetParent).map(e=>e.getBoundingClientRect());const p=n&&document.querySelector('.nav-links').parentElement,k=p?[...p.children].filter(e=>e.offsetParent).map(e=>{const r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.right)]}):0;return JSON.stringify({page:document.documentElement.scrollWidth,rows:new Set(L.map(r=>Math.round(r.top+r.height/2))).size,parts:k})})()"""))
        g.screenshot(path=str(O / f"menu{w}.png"), clip=dict(x=0, y=0, width=w, height=130)); e = g.query_selector("#skill-to-job"); e.scroll_into_view_if_needed(); g.wait_for_timeout(2500); e.screenshot(path=str(O / f"box{w}.png"))
    g = br.new_page(viewport=dict(width=1280, height=800)); g.goto(b + "/tools.html"); g.wait_for_timeout(2500); g.screenshot(path=str(O / "sub.png"), clip=dict(x=0, y=0, width=1280, height=130)); print("home sub", g.evaluate("document.documentElement.scrollWidth"))
