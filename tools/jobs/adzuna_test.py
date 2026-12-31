"""First test of the Adzuna account: does it answer, how many openings in India, how old, how many for beginners. Prints no key."""
import collections, datetime as dt, os, re, time
import requests
import engine as e
ID, KEY = os.environ.get("ADZUNA_ID", "").strip(), os.environ.get("ADZUNA_KEY", "").strip()
print("adz values", bool(ID), bool(KEY), "lengths ok" if len(ID) == 8 and len(KEY) == 32 else f"lengths {len(ID)} and {len(KEY)}")
def ask(page=1, **k):
    r = requests.get(f"https://api.adzuna.com/v1/api/jobs/in/search/{page}", params=dict(app_id=ID, app_key=KEY, results_per_page=50, **k), headers=e.UA, timeout=40); time.sleep(3)
    if r.status_code != 200: print("adz answer", r.status_code, r.text[:200].replace(KEY, "***").replace(ID, "***") if KEY else ""); return {}
    return r.json()
for k in (dict(), dict(what="fresher"), dict(what_phrase="entry level"), dict(what="trainee"), dict(what="apprentice"), dict(what="internship"), dict(what="graduate"), dict(what="fresher", max_days_old=30), dict(what="fresher", where="Kolkata"), dict(what="fresher", where="West Bengal")):
    d = ask(**k); L = d.get("results", []); print("adz", k, "count", d.get("count"), "levels", dict(collections.Counter(e.level(e.clean(j["title"]), e.clean(j.get("description")))[0] for j in L)), "companies", len({(j.get("company") or {}).get("display_name") for j in L}))
    for j in L[:4]: print("   adz  ", e.clean(j["title"])[:70], "|", (j.get("company") or {}).get("display_name"), "|", j["location"]["display_name"], "|", j["created"][:10], "|", re.sub(r"\?.*", "", j["redirect_url"]), "|", len(j.get("description") or ""))
