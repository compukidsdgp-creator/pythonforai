#!/usr/bin/env python3
"""Skill to Job, the nightly engine. Reads the public job boards of companies and writes small open files with facts and links. No job text is kept.

    python3 engine.py            collect, clean, check, write data/
Rules: only boards that answer without a login, one request at a time for each hiring system, our own name in every request, no personal data.
A board that does not answer keeps yesterday's openings for 3 days. If the total falls or rises by more than 30%, nothing is published."""
import collections
import concurrent.futures as cf
import datetime as dt
import html
import json
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
UA = {"User-Agent": "SkillToJob/1.0 (+https://pythonforai.in/skill-to-job.html)"}
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
SKILLS = {k: re.compile(v[1], re.I) for k, v in json.loads((HERE / "skills.json").read_text(encoding="utf-8")).items()}
CITIES = {"Bengaluru": "bengaluru|bangalore", "Mumbai": "mumbai|thane", "Pune": "pune", "Hyderabad": "hyderabad", "Chennai": "chennai", "Delhi NCR": "delhi|gurgaon|gurugram|noida|faridabad|ghaziabad", "Kolkata": "kolkata", "Ahmedabad": "ahmedabad|gandhinagar", "Kochi": "kochi|cochin", "Coimbatore": "coimbatore", "Jaipur": "jaipur", "Indore": "indore", "Thiruvananthapuram": "thiruvananthapuram|trivandrum", "Chandigarh": "chandigarh|mohali", "Bhubaneswar": "bhubaneswar", "Vadodara": "vadodara", "Nagpur": "nagpur", "Lucknow": "lucknow", "Mysuru": "mysuru|mysore", "Surat": "surat", "Goa": "goa", "Patna": "patna", "Guwahati": "guwahati", "Visakhapatnam": "visakhapatnam|vizag"}
CITY = {k: re.compile(rf"\b(?:{v})\b", re.I) for k, v in CITIES.items()}
INDIA = re.compile(r"\bindia\b", re.I)
REMOTE = re.compile(r"\bremote\b|work from home|\banywhere\b", re.I)
SENIOR = re.compile(r"senior|\bsr\b|\blead\b|principal|staff|manager|director|\bhead\b|architect|\bvp\b|\bavp\b|president|chief|partner\b|\bii+\b|\biv\b|\b[23]\b", re.I)
ENTRY = re.compile(r"\bintern(ship)?\b|trainee|apprentice|fresher|\bgraduate\b|entry.level|campus|new grad", re.I)
YEARS = re.compile(r"(\d{1,2})\s*(?:\+|plus)?\s*(?:(?:-|–|—|to)\s*(\d{1,2})\s*\+?)?\s*(?:years|yrs|year)", re.I)
# order matters: the first that fits the title wins
SECTORS = [("security", r"security|\bsoc\b|penetration|threat"), ("data", r"\bdata\b|machine learning|\bml\b|\bai\b|analytics|scientist|\bbi\b|business analyst|insights"), ("design", r"design(er)?\b(?!.*(engineer|verification))|\bux\b|\bui\b|creative|video|graphic|animat"),
           ("marketing", r"marketing|content|\bseo\b|brand|social media|communications|writer|growth|community"), ("hr", r"recruit|talent|human resources|\bhr\b|people (partner|operations|ops)|\bl&d\b"), ("finance", r"financ|account(ant|ing|s payable|s receivable)|audit|\btax|payroll|treasury|\brisk\b|compliance|legal|counsel|credit|underwrit"),
           ("sales", r"sales|account (executive|manager|director)|business development|partnership|\bbdr\b|\bsdr\b|pre-?sales|solutions? (engineer|consultant|architect)|relationship"), ("support", r"support|customer (success|service|experience|care)|help ?desk|service desk|technical account"),
           ("cloud", r"devops|\bsre\b|site reliability|cloud|infrastructure|network|system administrator|platform engineer|\bit\b"), ("hardware", r"hardware|silicon|asic|vlsi|\brtl\b|embedded|firmware|electrical|mechanical|verification|manufactur|validation engineer"),
           ("software", r"engineer|developer|software|\bsde\b|programmer|full.?stack|front.?end|back.?end|\bqa\b|tester|android|\bios\b"), ("education", r"teacher|tutor|faculty|trainer|curriculum|academic|instructor"), ("operations", r"operations|\bops\b|program|project|supply|logistic|procurement|product|coordinator|warehouse|fleet|\badmin|assistant|executive|associate|analyst|specialist")]
SECTORS = [(k, re.compile(v, re.I)) for k, v in SECTORS] + [("other", re.compile(""))]
SKILL_IDS, SECTOR_IDS = list(SKILLS), [k for k, _ in SECTORS]
NAMES = json.loads((HERE / "names.json").read_text(encoding="utf-8")) if (HERE / "names.json").exists() else {}
clean = lambda t: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(html.unescape(t or "")))).strip()


def get(u):
    import requests
    for i in range(3):
        try:
            r = requests.get(u, headers=UA, timeout=40)
            if r.status_code == 200:
                return r.json()
            if r.status_code not in (429, 500, 502, 503):
                return None
        except (requests.RequestException, ValueError):
            pass
        time.sleep(4 * (i + 1))


def board(ats, s):
    """All jobs of one company as (title, place, date, link, text, company), or None if the board did not answer."""
    if ats == "greenhouse":
        d = get(f"https://boards-api.greenhouse.io/v1/boards/{s}/jobs?content=true")
        return d and [(j["title"], j["location"]["name"] or "", j.get("first_published") or j.get("updated_at") or "", j["absolute_url"], j.get("content"), j.get("company_name")) for j in d["jobs"]]
    if ats == "lever":
        d = get(f"https://api.lever.co/v0/postings/{s}?mode=json")
        if d is None:
            return None
        out = []
        for j in d:
            c = j.get("categories") or {}
            place = " ".join([str(c.get("location") or ""), *(c.get("allLocations") or []), "India" if j.get("country") == "IN" else "", j.get("workplaceType") or ""])
            text = " ".join([j.get("descriptionPlain") or "", j.get("additionalPlain") or "", *(x.get("text", "") + " " + x.get("content", "") for x in j.get("lists") or [])])
            out.append((j["text"], place, dt.datetime.fromtimestamp(j.get("createdAt", 0) / 1000, dt.timezone.utc).date().isoformat(), j["hostedUrl"], text, None))
        return out
    if ats == "ashby":
        d = get(f"https://api.ashbyhq.com/posting-api/job-board/{s}")
        return d and [(j["title"], " ".join([j.get("location") or "", *(x.get("location", "") for x in j.get("secondaryLocations") or []), "remote" if j.get("isRemote") else ""]), j.get("publishedAt") or "", j["jobUrl"], j.get("descriptionPlain"), None) for j in d["jobs"]]


def years(text):
    """The highest number of years of experience that the text asks for. The highest, so that a job is never called easier than it is."""
    y = [int(m[1]) for m in YEARS.finditer(text) if int(m[1]) <= 15 and re.search(r"experience|\bexp\b", text[max(0, m.start() - 60):m.end() + 60], re.I)]
    return max(y) if y else None


def level(title, text):
    """0 clearly for beginners, 1 no years given, 2 one to two years, 3 three to five, 4 more or a senior title. And the years."""
    y, entry = years(text), ENTRY.search(title) and not SENIOR.search(re.sub(r"\b(graduate|intern).*", "", title, flags=re.I))
    if entry and (y or 0) <= 2: return 0, y
    if SENIOR.search(title): return 4 if y is None or y >= 5 else 3, y
    if y is None: return 1, None
    return (0 if y == 0 else 2 if y <= 2 else 3 if y <= 5 else 4), y


def places(p):
    c = [k for k, r in CITY.items() if r.search(p)]
    if not c and not INDIA.search(p): return None
    if REMOTE.search(p): c.append("Remote")
    return c


def row(job, today):
    title, place, date, link, text, _ = job
    c = places(place)
    if c is None or not str(link).startswith("https://"): return None
    title, text = clean(title)[:110], clean(text)
    date = date[:10] if re.match(r"20\d\d-\d\d-\d\d", date or "") else ""
    if date and (today - dt.date.fromisoformat(date)).days > 365: return None
    lv, y = level(title, text)
    sector = next(k for k, r in SECTORS if r.search(title))
    return dict(t=title, c=c, d=date, u=link, l=lv, y=y, s=sector, k=[k for k, r in SKILLS.items() if r.search(title + " . " + text)])


def one(a):
    try: return a, board(*a)
    except Exception as e: print("reader failed", a, type(e).__name__); return a, None


def collect(boards, today):
    """Each hiring system is asked by one worker, one page at a time."""
    def system(ats):
        out = []
        for s in boards[ats]: out.append(one((ats, s))); time.sleep(.3)
        return out
    with cf.ThreadPoolExecutor(3) as x: got = [r for l in x.map(system, boards) for r in l]
    return got


def merge(got, old, today):
    """Today's openings, plus yesterday's of companies that did not answer, for at most 3 days."""
    co, day = {}, today.isoformat()
    for (ats, s), jobs in got:
        key = f"{ats}:{s}"
        if jobs is None:
            o = old.get(key)
            if o and (today - dt.date.fromisoformat(o["ok"])).days <= 3: co[key] = o
            continue
        rows, seen = [], set()
        for j in jobs:
            r = row(j, today)
            if r and (r["t"], tuple(r["c"])) not in seen: seen.add((r["t"], tuple(r["c"]))); rows.append(r)
        name = NAMES.get(key) or next((clean(j[5]) for j in jobs if j[5]), None) or s.replace("-", " ").title()
        if rows: co[key] = dict(name=name, ok=day, rows=rows)
    done = {}                                  # the same company on two systems: the bigger list stays
    for k, v in co.items():
        n = v["name"].lower()
        if n not in done or len(co[done[n]]["rows"]) < len(v["rows"]): done[n] = k
    return {k: co[k] for k in sorted(done.values(), key=lambda k: co[k]["name"].lower())}


def guard(new, old):
    a, b = sum(len(v["rows"]) for v in old.values()), sum(len(v["rows"]) for v in new.values())
    return not a or .7 <= b / a <= 1.3, a, b


def pack(co, now):
    """The file for the website: short rows with numbers for company, city, sector and skill."""
    cities = [*CITIES, "Remote"]; names = [v["name"] for v in co.values()]
    rows = [[r["t"], i, [cities.index(c) for c in r["c"]], r["u"], r["d"], r["l"], r["y"], SECTOR_IDS.index(r["s"]), [SKILL_IDS.index(k) for k in r["k"]]] for i, v in enumerate(co.values()) for r in v["rows"]]
    return dict(checked=now.isoformat(timespec="minutes"), companies=names, cities=cities, sectors=SECTOR_IDS, skills=SKILL_IDS, rows=rows)


def main():
    now = dt.datetime.now(IST); today = now.date(); DATA.mkdir(exist_ok=True)
    f = DATA / "companies.json"; old = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    boards = json.loads((HERE / "boards.json").read_text()); got = collect(boards, today); new = merge(got, old, today); ok, a, b = guard(new, old)
    c = collections.Counter(r["l"] for v in new.values() for r in v["rows"])
    print(f"{sum(j is not None for _, j in got)} of {len(got)} boards answered, {len(new)} companies, {b} openings in India (before: {a}), levels {dict(sorted(c.items()))}")
    if not ok and "--force" not in sys.argv: sys.exit("GUARD: the number changed by more than 30%, so yesterday's list stays")
    dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
    f.write_text("{\n" + ",\n".join(f"{json.dumps(k)}:{dump(v)}" for k, v in new.items()) + "\n}\n", encoding="utf-8")
    (DATA / "openings.json").write_text(dump(pack(new, now)), encoding="utf-8")
    h = DATA / "history.csv"; lines = h.read_text().splitlines() if h.exists() else ["date,boards answered,companies,openings,for beginners,no years given"]
    lines = [x for x in lines if not x.startswith(today.isoformat())] + [f"{today},{sum(j is not None for _, j in got)},{len(new)},{b},{c[0]},{c[1]}"]
    h.write_text("\n".join(lines) + "\n")


if __name__ == "__main__": main()
