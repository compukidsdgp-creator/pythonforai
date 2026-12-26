"""Keeps search engines up to date about pythonforai.in. Runs by itself every day and after every website update.

1. IndexNow: tells Bing and the engines that share it about every new or changed page. No account needed.
2. Google (when GSC_SERVICE_ACCOUNT_JSON is set): sends the sitemap again when it changed, and asks Google for the status of every page.
Google has no way to press "Request indexing" by program for normal pages, so the admin lists those pages for the owner.
State: seo/index_status.json, seo/indexnow.json. Never prints the key or the account name."""
import json, os, re, sys, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE, HOST, KEY = "https://pythonforai.in", "pythonforai.in", "01b6ae2e5802e010da3cd7f67a60e1c8"      # this key is public by design
SC = "https://www.googleapis.com/webmasters/v3/sites"
today = lambda: datetime.now(timezone(timedelta(hours=5, minutes=30))).date().isoformat()


def load(p, d):
    try: return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError): return d


def dump(p, d): p.parent.mkdir(exist_ok=True); p.write_text(json.dumps(d, indent=1, sort_keys=True) + "\n", encoding="utf-8")


def pages(root=ROOT): return dict(re.findall(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", (root / "website/sitemap.xml").read_text(encoding="utf-8")))


def http(method, url, tok=None, body=None):
    h = {"User-Agent": "Mozilla/5.0"} | ({"Authorization": "Bearer " + tok} if tok else {}) | ({"Content-Type": "application/json; charset=utf-8"} if body is not None else {})
    with urllib.request.urlopen(urllib.request.Request(url, json.dumps(body).encode() if body is not None else None, h, method=method), timeout=60) as r:
        return r.read().decode("utf-8", "ignore")


def indexnow(root, urls, call=http):
    sent = load(root / "seo/indexnow.json", {}); fresh = sorted(u for u, d in urls.items() if d > sent.get(u, ""))
    if not fresh: return 0
    if call("GET", f"{SITE}/{KEY}.txt").strip() != KEY: raise ValueError("the key file is not on the website yet")
    call("POST", "https://api.indexnow.org/indexnow", body={"host": HOST, "key": KEY, "keyLocation": f"{SITE}/{KEY}.txt", "urlList": fresh})
    dump(root / "seo/indexnow.json", {u: urls[u] for u in urls}); return len(fresh)


def token():
    raw = os.environ.get("GSC_SERVICE_ACCOUNT_JSON", "").strip()
    if not raw: return None
    from google.auth.transport.requests import Request
    from google.oauth2 import service_account
    c = service_account.Credentials.from_service_account_info(json.loads(raw), scopes=["https://www.googleapis.com/auth/webmasters"]); c.refresh(Request()); return c.token


def google(root, urls, tok, call=http):
    old = load(root / "seo/index_status.json", {})
    out = {"google": "off", "note": "Waiting for the Search Console key (GSC_SERVICE_ACCOUNT_JSON).", "property": None, "checked": None, "pages": old.get("pages", {})}
    if not tok: return out
    have = [s["siteUrl"] for s in json.loads(call("GET", SC, tok)).get("siteEntry", []) if s.get("permissionLevel") != "siteUnverifiedUser"]
    prop = next((s for s in ("sc-domain:" + HOST, SITE + "/") if s in have), None)
    if not prop: return out | {"google": "error", "note": "The key works, but it has not been added as a user of pythonforai.in in Search Console."}
    q = urllib.parse.quote(prop, safe=""); res = {}
    note = ""
    if max(urls.values()) >= (old.get("sitemap_sent") or ""):
        try: call("PUT", f"{SC}/{q}/sitemaps/{urllib.parse.quote(SITE + '/sitemap.xml', safe='')}", tok); out["sitemap_sent"] = today()
        except urllib.error.HTTPError: note = "Google refused the sitemap: give the key's account Full permission."
    for u in urls:
        try: r = json.loads(call("POST", "https://searchconsole.googleapis.com/v1/urlInspection/index:inspect", tok, {"inspectionUrl": u, "siteUrl": prop}))["inspectionResult"]["indexStatusResult"]
        except (urllib.error.HTTPError, KeyError):
            if u in old.get("pages", {}): res[u] = old["pages"][u]
            continue
        res[u] = {"ok": r.get("verdict") == "PASS", "state": r.get("coverageState", ""), "crawled": (r.get("lastCrawlTime") or "")[:10], "checked": today()}
    return out | {"google": "ok", "note": note, "property": prop, "checked": today(), "pages": res, "sitemap_sent": out.get("sitemap_sent") or old.get("sitemap_sent")}


def main():
    urls = pages()
    try: print("IndexNow:", indexnow(ROOT, urls), "page(s) sent")
    except (urllib.error.URLError, TimeoutError, ValueError) as e: print("IndexNow: not sent,", e if isinstance(e, ValueError) else type(e).__name__)
    try: s = google(ROOT, urls, token())
    except Exception as e: s = load(ROOT / "seo/index_status.json", {"pages": {}}) | {"google": "error", "note": f"Search Console did not answer ({type(e).__name__})."}
    dump(ROOT / "seo/index_status.json", s); print("Google:", s["google"], s["note"], f"{sum(p['ok'] for p in s['pages'].values())} of {len(urls)} pages indexed" if s["google"] == "ok" else "")


if __name__ == "__main__": main()
