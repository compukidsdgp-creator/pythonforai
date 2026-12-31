"""Fourth test, 31 Dec 2026: are the openings of large employers in India, fresh, and open to beginners? Samples only, one request a second, keeps nothing."""
import collections, html, random, re, time, urllib.parse as up
import requests
H = {"User-Agent": "PythonForAI-feasibility-test (+https://pythonforai.in)"}; random.seed(7)
src = open("studies/job_fresher_probe.py", encoding="utf-8").read()
IN = re.compile(r"india|\bIN\b|bengaluru|bangalore|mumbai|pune|hyderabad|chennai|gurgaon|gurugram|noida|delhi|kolkata", re.I)
clean = lambda t: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(html.unescape(t or ""))))
exec(src[src.index("YR = "):src.index("c = collections")])
FR = re.compile(r"fresher|no experience|0\s*(?:-|–|to)\s*\d|entry.level|any graduate|recent graduate", re.I)
def kind(title, text):
    n = need(text)
    if SEN.search(title) and not (n is not None and n <= 1): return "senior title"
    if ENTRY.search(title) or FR.search(text) or (n is not None and n <= 1): return "beginner"
    return "2 years" if n == 2 else "3+ years" if n else "no years given"
def get(u, **k): time.sleep(1); return requests.get(u, headers=H, timeout=40, **k)
def show(name, total, india, sample, ages=""): 
    c = collections.Counter(kind(t, x) for t, x in sample); print("employer", name, "| total", total, "| India share", india, "| sample", len(sample), dict(c), ages); return c
ALL = collections.Counter(); W = {}
for name, host, site in (("Kotak Bank", "hcbt.fa.em2.oraclecloud.com", None), ("Fortis Hospitals", "fa-ermg-saasfaprod1.fa.ocs.oraclecloud.com", None), ("EXL", "fa-ewjt-saasfaprod1.fa.ocs.oraclecloud.com", None), ("Startek", "fa-evuf-saasfaprod1.fa.ocs.oraclecloud.com", None), ("Zensar", "fa-etvl-saasfaprod1.fa.ocs.oraclecloud.com", None)):
    try:
        A = f"https://{host}/hcmRestApi/resources/latest/"; best = (0, None)
        for s in ("CX_1", "CX_1001", "CX_2", "CX_2001", "CX", "CX_1002"):
            r = get(A + f"recruitingCEJobRequisitions?onlyData=true&expand=requisitionList&finder=findReqs;siteNumber={s},limit=1")
            t = r.ok and r.json().get("items") and r.json()["items"][0].get("TotalJobsCount") or 0
            if t > best[0]: best = (t, s)
        t, s = best; L = []
        for o in sorted(random.sample(range(0, max(t - 25, 1)), min(5, max(t // 25, 1)))):
            L += get(A + f"recruitingCEJobRequisitions?onlyData=true&expand=requisitionList&finder=findReqs;siteNumber={s},limit=25,offset={o}").json()["items"][0]["requisitionList"]
        ind = [x for x in L if (x.get("PrimaryLocationCountry") or "") == "IN" or IN.search(x.get("PrimaryLocation") or "")]
        dates = sorted((time.time() - time.mktime(time.strptime(x["PostedDate"][:10], "%Y-%m-%d"))) / 86400 for x in L if x.get("PostedDate"))
        smp = []
        for x in random.sample(ind, min(25, len(ind))):
            d = get(A + f"recruitingCEJobRequisitionDetails?expand=all&onlyData=true&finder=ById;Id=%22{x['Id']}%22,siteNumber={s}"); d = (d.json().get("items") or [{}])[0] if d.ok else {}
            smp.append((x["Title"], clean(" ".join(str(d.get(k) or "") for k in ("ExternalDescriptionStr", "ExternalQualificationsStr", "ExternalResponsibilitiesStr", "ShortDescriptionStr")) + " " + str(x.get("ShortDescriptionStr") or ""))))
        c = show(name, t, f"{len(ind)}/{len(L)}", smp, f"median age {round(dates[len(dates)//2])} days" if dates else ""); ALL += c; print("   ", [q[0][:45] for q in smp][:9])
    except Exception as e: print("employer", name, "failed", type(e).__name__, str(e)[:80])
for name, t, wd, site, q in (("Accenture", "accenture", "wd103", "AccentureCareers", "India"), ("Genpact", "genpact", "wd108", None, "India"), ("Concentrix", "cnx", "wd1", None, "India"), ("JioStar", "jiostar", "wd102", "JioStar", "")):
    try:
        b = f"https://{t}.{wd}.myworkdayjobs.com"
        for st in ([site] if site else ["External", "external_global", "Careers", "Genpact_Careers", "genpactcareers", "External_Careers", "Concentrix_Careers"]):
            r = requests.post(f"{b}/wday/cxs/{t}/{st}/jobs", json=dict(appliedFacets={}, limit=20, offset=0, searchText=q), headers=H, timeout=30)
            if r.ok and "total" in r.json(): break
        else: print("employer", name, "site name not known"); continue
        n = r.json()["total"]; L = []
        for o in sorted(random.sample(range(0, max(min(n, 1900) - 20, 1)), min(5, max(n // 20, 1)))): time.sleep(1); L += requests.post(f"{b}/wday/cxs/{t}/{st}/jobs", json=dict(appliedFacets={}, limit=20, offset=o, searchText=q), headers=H, timeout=30).json()["jobPostings"]
        smp = []; ni = 0; m = 0
        for x in random.sample([y for y in L if y.get("externalPath")], min(25, len(L))):
            d = get(f"{b}/wday/cxs/{t}/{st}{x['externalPath']}"); j = d.json().get("jobPostingInfo", {}) if d.ok else {}; m += 1
            if (j.get("country") or {}).get("descriptor") == "India" or IN.search(j.get("location") or x.get("locationsText") or ""): ni += 1; smp.append((x["title"], clean(j.get("jobDescription"))))
        ALL += show(name, n, f"{ni}/{m}", smp); print("   ", [q[0][:45] for q in smp][:9])
    except Exception as e: print("employer", name, "failed", type(e).__name__, str(e)[:80])
for name, b in (("Mahindra", "https://jobs.mahindracareers.com"), ("Vodafone Idea", "https://careers.vodafoneidea.com"), ("Birlasoft", "https://jobs.birlasoft.com"), ("Lupin", "https://careers.lupin.com"), ("Hero MotoCorp", "https://jobs.heromotocorp.com"), ("Trent (Westside, Zudio)", "https://careers.trentlimited.com")):
    try:
        p = get(b + "/search/?q=&locationsearch=").text; n = re.search(r"of <b>([\d,]+)</b>", p); n = int(n.group(1).replace(",", "")) if n else 0; L = []
        for o in range(0, max(min(n, 400), 1), 100): L += re.findall(r'href="(/job/[^"]+)"', get(b + f"/search/?q=&locationsearch=&startrow={o}").text)
        L = list(dict.fromkeys(L)); smp = []; ni = 0
        for l in random.sample(L, min(20, len(L))):
            x = get(b + l).text; ti = clean((re.search(r"<title>(.*?)</title>", x, re.S) or [0, ""])[1]); body = clean(re.sub(r"<script.*?</script>|<style.*?</style>", " ", x, flags=re.S)); ni += bool(IN.search(body) or "addressCountry\" content=\"IN" in x); smp.append((ti.split(" Job Details")[0], body))
        ALL += show(name, n, f"{ni}/{len(smp)}", smp); print("   ", [q[0][:45] for q in smp][:9])
    except Exception as e: print("employer", name, "failed", type(e).__name__, str(e)[:80])
print("all samples", sum(ALL.values()), dict(ALL))
