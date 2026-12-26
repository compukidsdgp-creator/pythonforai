"""Saves every page of the public website, and everything it loads, so the site can be replayed and checked offline.

    python3 tools/site/capture.py <file.zip>
Opens only what any visitor can open: pages linked from the home page or listed in sitemap.xml. Forms are never sent."""
import hashlib, json, re, sys, zipfile
from urllib.parse import urljoin, urldefrag, urlparse
from playwright.sync_api import sync_playwright

SITE = "https://pythonforai.in/"


def main(out):
    got, status, seen, todo, errors = {}, {}, set(), [SITE, SITE + "index.html"], {}
    with sync_playwright() as pw:
        b = pw.chromium.launch(); c = b.new_context(viewport={"width": 1366, "height": 800})

        def keep(r):
            if r.request.method != "GET" or r.url in got or r.url.startswith("data:"): return
            status[r.url] = r.status
            try: got[r.url] = (r.headers.get("content-type", ""), r.body())
            except Exception: pass
        c.on("response", keep)
        sm = c.request.get(SITE + "sitemap.xml")
        if sm.ok:
            got[SITE + "sitemap.xml"] = ("text/xml", sm.body()); todo += re.findall(r"<loc>\s*(.*?)\s*</loc>", sm.text())
        while todo and len(seen) < 80:
            u = urldefrag(todo.pop(0))[0]
            if u in seen or urlparse(u).hostname not in ("pythonforai.in", "www.pythonforai.in") or not re.search(r"(/|\.html)(\?.*)?$", u): continue
            seen.add(u); g = c.new_page(); er = errors.setdefault(u, [])
            g.on("console", lambda m: m.type == "error" and er.append(m.text[:300])); g.on("pageerror", lambda e: er.append("JS: " + str(e)[:300]))
            try:
                for i in range(3):
                    try: g.goto(u, wait_until="load", timeout=45000); break
                    except Exception:
                        if i == 2: raise
                for y in range(0, 12000, 700): g.evaluate("y=>scrollTo(0,y)", y); g.wait_for_timeout(120)
                g.wait_for_timeout(2500)
                todo += [urljoin(u, h) for h in g.evaluate("[...document.querySelectorAll('a[href]')].map(a=>a.href)")]
                todo += [urljoin(u, "post.html?slug=" + s) for s in re.findall(r"openPost\('([\w-]+)'\)", g.content())]
            except Exception as e: er.append("did not open: " + str(e)[:200])
            g.close()
        b.close()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        idx = {}
        for u, (ct, body) in got.items():
            n = hashlib.sha1(u.encode()).hexdigest(); z.writestr(n, body); idx[u] = [n, ct, status.get(u, 200)]
        z.writestr("index.json", json.dumps({"files": idx, "pages": sorted(seen), "errors": errors, "status": status}))
    print(len(seen), "pages,", len(got), "files")


if __name__ == "__main__": main(sys.argv[1])
