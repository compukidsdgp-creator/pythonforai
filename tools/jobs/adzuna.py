"""Openings for beginners from Adzuna India, every night, for the report of Skill to Job.

Adzuna's terms (read 31 Dec 2026): free public page, every advert with the label Adzuna and a link, no login, no full job texts, no published
figures made from its listings, closed jobs removed. So: the whole list is new every night, only facts are kept, it stays in a file of its own,
its numbers are never shown, and it never enters the skill counts. 30 requests a night. Needs env ADZUNA_ID and ADZUNA_KEY; they are never printed."""
import datetime as dt
import json
import os
import re
import sys
import time
from pathlib import Path

import requests

import engine as e          # the engine of skill-to-job, for the same words, cities, sectors and levels

CITIES = "Kolkata,Delhi,Mumbai,Pune,Hyderabad,Chennai,Bangalore".split(",")
ASK = [(dict(what="fresher"), 6), (dict(what="internship"), 4), (dict(what="trainee"), 3), (dict(what_phrase="graduate trainee"), 2), (dict(what="junior"), 2), (dict(what_phrase="entry level"), 1)] + [(dict(what="fresher", where=c), 1) for c in CITIES] + [(dict(what=w), 1) for w in ("accounts assistant", "data entry", "customer support fresher", "sales executive fresher", "nurse fresher")]
DAYS = 30
# signs of a fake offer, or of an advert that is not one job
BAD = re.compile(r"back ?door|&&|non-it fresher|\b(fe)?males?\b|\bbond\b|registration fee|security deposit|refundable|(pay|deposit|invest)\w* (rs|₹|inr|\d)|processing fee|earn (up ?to |rs|₹|\d|daily|money)|daily payment|part.?time.{0,20}(mobile|ghar)|ghar baithe|whats ?app|telegram|captcha|\bmlm\b|network marketing|100% (job|placement)|job guarantee|course fee|training fee|escort|dating", re.I)
WELCOME = re.compile(r"\bfreshers?\b", re.I)


def ask(k, page, get=requests.get):
    for i in range(3):
        try:
            r = get(f"https://api.adzuna.com/v1/api/jobs/in/search/{page}", params=dict(app_id=os.environ["ADZUNA_ID"].strip(), app_key=os.environ["ADZUNA_KEY"].strip(), results_per_page=50, max_days_old=DAYS, sort_by="date", **k), headers=e.UA, timeout=40)
            if r.status_code == 200: return r.json().get("results", [])
            print("answer", r.status_code, "for", k, page)
            if r.status_code in (401, 403, 429): return None
        except requests.RequestException as x: print("no answer", type(x).__name__)         # the message could hold the address with the key
        time.sleep(5)
    return None


def fact(j, today):
    """One advert as facts, or None if it is not for beginners, has no employer, or looks unsafe."""
    title, text = e.clean(j.get("title"))[:110], e.clean(j.get("description")); co = e.clean((j.get("company") or {}).get("display_name"))[:60]
    u = re.sub(r"\?.*", "", j.get("redirect_url") or ""); d = (j.get("created") or "")[:10]
    if not (title and co and re.match(r"https://www\.adzuna\.in/", u) and re.match(r"20\d\d-\d\d-\d\d$", d)) or BAD.search(title + " . " + text): return None
    if (today - dt.date.fromisoformat(d)).days > DAYS + 2: return None
    r = e.row((title, " ".join([(j.get("location") or {}).get("display_name") or "", *((j.get("location") or {}).get("area") or []), "India"]), d, u, text, None), today)
    if not r: return None
    if WELCOME.search(title + " " + text) and not e.SENIOR.search(title) and (r["y"] or 0) <= 1: r["l"] = 0
    return dict(r, co=co) if r["l"] <= 2 else None


def pack(rows, now):
    cities = [*e.CITIES, "Remote"]
    return dict(source="Adzuna", link="https://www.adzuna.in", checked=now.isoformat(timespec="minutes"), cities=cities, sectors=e.SECTOR_IDS, skills=e.SKILL_IDS,
                rows=[[r["t"], r["co"], [cities.index(c) for c in r["c"]], r["u"], r["d"], r["l"], r["y"], e.SECTOR_IDS.index(r["s"]), [e.SKILL_IDS.index(k) for k in r["k"]]] for r in rows])


def main(out):
    now = dt.datetime.now(e.IST); rows, seen, per, asked, failed = [], set(), {}, 0, 0
    for k, pages in ASK:
        for p in range(1, pages + 1):
            L = ask(k, p); asked += 1; time.sleep(2.5)
            if L is None: failed += 1; continue
            for j in L:
                r = fact(j, now.date())
                if not r or (r["t"].lower(), r["co"].lower()) in seen or r["u"] in seen or per.get(r["co"], 0) >= 12: continue
                seen |= {(r["t"].lower(), r["co"].lower()), r["u"]}; per[r["co"]] = per.get(r["co"], 0) + 1; rows.append(r)
            if len(L) < 50: break
    print(f"{asked} requests, {failed} without an answer")
    if failed > asked / 3 or len(rows) < 50: sys.exit("too little came back, so the list of yesterday stays")
    rows.sort(key=lambda r: r["d"], reverse=True); Path(out).write_text(json.dumps(pack(rows, now), ensure_ascii=False, separators=(",", ":")), encoding="utf-8"); print("written")
    if os.environ.get("SHOW"):
        import collections, random
        print("rows", len(rows), collections.Counter(r["l"] for r in rows), collections.Counter(r["s"] for r in rows).most_common(), collections.Counter(c for r in rows for c in r["c"]).most_common(12))
        for r in random.sample(rows, 45): print("   ", r["t"], "|", r["co"], "|", r["c"], r["d"], r["l"], r["y"], r["s"], r["k"][:5])


if __name__ == "__main__": main(sys.argv[1])
