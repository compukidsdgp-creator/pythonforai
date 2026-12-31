"""Second test: reads the full text of the India jobs once (keeps nothing) and asks: how much experience, which skills?"""
import concurrent.futures as cf, html, re, collections, time, importlib.util, sys
import io, contextlib
src = open("studies/job_sources_probe.py", encoding="utf-8").read().split("begin = time.time()")[0]
exec(src)
clean = lambda t: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(html.unescape(t or ""))))
def full(ats, s):
    if ats == "greenhouse":
        d = get(f"https://boards-api.greenhouse.io/v1/boards/{s}/jobs?content=true"); return [(s, j["title"], j["location"]["name"] or "", clean(j.get("content"))) for j in (d or {}).get("jobs", []) if IN.search(j["location"]["name"] or "")]
    if ats == "lever":
        d = get(f"https://api.lever.co/v0/postings/{s}?mode=json") or []; return [(s, j["text"], str((j.get("categories") or {}).get("location")), clean(" ".join([j.get("descriptionPlain") or "", j.get("additionalPlain") or "", *(x.get("text", "") + " " + x.get("content", "") for x in j.get("lists") or [])]))) for j in d if j.get("country") == "IN" or IN.search(str((j.get("categories") or {}).get("location")))]
    if ats == "ashby":
        d = get(f"https://api.ashbyhq.com/posting-api/job-board/{s}") or {}; return [(s, j["title"], j.get("location", ""), clean(j.get("descriptionPlain"))) for j in d.get("jobs", []) if IN.search(j.get("location", "") + " ".join(x.get("location", "") for x in j.get("secondaryLocations") or []))]
    if ats == "smartrecruiters":
        l = jobs(ats, s) or []; out = []
        for t in l[:60]:
            d = get(f"https://api.smartrecruiters.com/v1/companies/{s}/postings/{t[3]}") or {}; out.append((s, t[0], t[1], (d.get("experienceLevel") or {}).get("id", "") + " " + clean(" ".join((x or {}).get("text", "") for x in ((d.get("jobAd") or {}).get("sections") or {}).values() if isinstance(x, dict)))))
        return out
    return []
def one(a):
    try: return a[0], full(*a)
    except Exception as e: return a[0], []
t0 = time.time(); R = []
with cf.ThreadPoolExecutor(8) as x:
    for ats, r in x.map(one, [(a, s) for a in ("greenhouse", "lever", "ashby", "smartrecruiters") for s in dict.fromkeys(S[a])]): R += [(ats, *q) for q in r]
print("read", len(R), "seconds", round(time.time() - t0))
YR = re.compile(r"(\d{1,2})\s*(?:\+|plus)?\s*(?:(?:-|–|—|to)\s*(\d{1,2})\s*\+?)?\s*(?:years|yrs|year)", re.I)
SEN = re.compile(r"senior|\bsr\b|lead|principal|staff|manager|director|head|architect|\bvp\b|president|\bii+\b|\biv\b", re.I)
ENTRY = re.compile(r"\bintern(ship)?\b|trainee|apprentice|fresher|graduate|entry.level|campus|new grad", re.I)
def need(t):
    y = [int(m.group(1)) for m in YR.finditer(t) if int(m.group(1)) <= 20 and re.search(r"experience|exp\b", t[max(0, m.start() - 90):m.end() + 90], re.I)]
    return min(y) if y else None
c = collections.Counter(); fresh = []
for ats, s, title, loc, text in R:
    n = need(text)
    k = "entry word in title" if ENTRY.search(title) and not SEN.search(title) else "senior title" if SEN.search(title) else "0-1 years" if n is not None and n <= 1 else "2 years" if n == 2 else "3+ years" if n else "no years given"
    c[k] += 1
    if k in ("entry word in title", "0-1 years"): fresh.append((s, title, loc[:30]))
print("experience", dict(c)); print("fresher jobs", len(fresh), "companies", len({f[0] for f in fresh}))
import random; random.seed(3)
for f in random.sample(fresh, min(35, len(fresh))): print("  job", f)
SK = dict(python=r"\bpython\b", sql=r"\bsql\b", excel=r"\bexcel\b", java=r"\bjava\b", javascript=r"javascript|typescript", react=r"\breact", cloud=r"\baws\b|azure|\bgcp\b", ml=r"machine learning|\bllms?\b|generative ai", english=r"english", hindi=r"\bhindi\b", bengali=r"bengali|bangla", tamil=r"\btamil\b", communication=r"communication", teamwork=r"team player|teamwork|collaborat", leadership=r"leadership", salary=r"₹|\binr\b|lakh|\blpa\b", degree=r"bachelor|b\.?tech|b\.?e\b|degree|graduate")
for k, p in SK.items(): print("skill", k, sum(1 for r in R if re.search(p, r[4], re.I)), "fresher", sum(1 for r in R if (r[1], r[2], r[3][:30]) in set(fresh) and re.search(p, r[4], re.I)))
