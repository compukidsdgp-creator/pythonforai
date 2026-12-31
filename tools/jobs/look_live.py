"""Opens the live page like a visitor, answers the questions, and takes pictures. Changes nothing."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
O = Path(os.environ.get("PICS", "/tmp/pics")); O.mkdir(exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_context(**p.devices["Pixel 7"]).new_page(); bad = []; g.on("pageerror", lambda e: bad.append(str(e)))
    g.goto("https://pythonforai.in/"); g.wait_for_timeout(2500); print("live home", g.title(), len(g.content()), "Skill to Job" in g.content(), g.inner_text("body")[:200].replace("\n", " ")); g.screenshot(path=str(O / "live0.png")); e = g.query_selector("#skill-to-job"); e.scroll_into_view_if_needed(); g.wait_for_timeout(2500); g.screenshot(path=str(O / "live1.png")); g.click("#skill-to-job a"); g.wait_for_selector("#go"); g.wait_for_timeout(1500); g.screenshot(path=str(O / "live2.png")); print("live", g.url, g.inner_text(".how h3:visible"), "|", g.inner_text(".how p"))
    g.click("#go")
    for ks in (["college"], ["0"], ["excel", "excel", "python", "customer"], ["l_en", "l_hi"], ["debate"], ["data", "support"], [], ["10"]):
        for k in ks: g.click(f'.chip[data-k="{k}"]')
        g.click("#nx")
    g.wait_for_timeout(7200); g.screenshot(path=str(O / "live3.png")); g.wait_for_selector("#rep", timeout=15000); g.screenshot(path=str(O / "live4.png")); print("live", g.inner_text("#rep")[:900]); print("live adzuna", g.locator(".adz").count(), "| own", g.locator(".job").count()); print("live errors", bad)
