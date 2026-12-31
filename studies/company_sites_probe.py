"""Third test, 31 Dec 2026: can a polite nightly program find the openings on company websites by itself?
Company list: Wikidata (free, CC0) plus large recruiters written by hand. Obeys robots.txt, at most 7 pages a company, with pauses. Keeps no job texts."""
import collections, concurrent.futures as cf, json, random, re, time, urllib.parse as up, urllib.robotparser as rp
import requests
UA = "PythonForAI-feasibility-test"; H = {"User-Agent": UA + " (+https://pythonforai.in)", "Accept-Language": "en-IN,en"}
T = "Q4830453 Q6881511 Q783794 Q891723 Q161726 Q22687 Q658255 Q1058914 Q18388277 Q507619 Q4287745 Q210167 Q786820 Q936518 Q46970 Q249556 Q43229 Q16917 Q1194970 Q740752 Q270791 Q2085381 Q1110794".split()
wiki = {}; codes = []
for t in T:
    q = "SELECT DISTINCT ?w ?n WHERE { ?c wdt:P31 wd:%s; wdt:P17 wd:Q668; wdt:P856 ?w. FILTER NOT EXISTS { ?c wdt:P576 ?e } OPTIONAL { ?c rdfs:label ?n FILTER(LANG(?n)='en') } }" % t
    try: r = requests.get("https://query.wikidata.org/sparql", params=dict(query=q, format="json"), headers={"User-Agent": H["User-Agent"]}, timeout=80)
    except Exception: codes.append("x"); continue
    codes.append(r.status_code)
    for b in (r.json()["results"]["bindings"] if r.ok else []):
        h = up.urlparse(b["w"]["value"]).netloc.lower().removeprefix("www.")
        if h: wiki.setdefault(h, b.get("n", {}).get("value", h))
    time.sleep(2)
r = type("R", (), {"status_code": codes})
print("wikidata", r.status_code, "companies in India with a website", len(wiki))
BIG = "tcs.com infosys.com wipro.com hcltech.com techmahindra.com ltimindtree.com cognizant.com accenture.com capgemini.com mphasis.com persistent.com coforge.com hexaware.com birlasoft.com zensar.com kpit.com cyient.com sonata-software.com hdfcbank.com icicibank.com axisbank.com kotak.com indusind.com yesbank.in idfcfirstbank.com federalbank.co.in bandhanbank.com rblbank.com aubank.in bajajfinserv.in hdfclife.com sbilife.co.in icicilombard.com policybazaar.com ril.com relianceretail.com jio.com airtel.in myvi.in dmartindia.com trentlimited.com shoppersstop.com titancompany.in tanishq.co.in tatamotors.com tatasteel.com mahindra.com marutisuzuki.com heromotocorp.com bajajauto.com tvsmotor.com hyundai.com larsentoubro.com adani.com jsw.in vedantalimited.com itcportal.com hul.co.in nestle.in britannia.co.in dabur.com marico.com godrejcp.com asianpaints.com pidilite.com sunpharma.com cipla.com drreddys.com lupin.com zyduslife.com biocon.com apollohospitals.com fortishealthcare.com maxhealthcare.in manipalhospitals.com narayanahealth.org flipkart.com amazon.jobs myntra.com nykaa.com zomato.com swiggy.com blinkit.com zeptonow.com bigbasket.com ola.com uber.com rapido.bike delhivery.com bluedart.com ecomexpress.in xpressbees.com indigo.in goindigo.in airindia.com oyorooms.com makemytrip.com tajhotels.com teleperformance.com concentrix.com genpact.com wns.com exlservice.com firstsource.com startek.com hgs.cx byjus.com vedantu.com pw.live unacademy.com upgrad.com aakash.ac.in zoho.com freshworks.com razorpay.com phonepe.com paytm.com cred.club groww.in zerodha.com angelone.in deloitte.com ey.com kpmg.com pwc.in randstad.in teamlease.com quesscorp.com adecco.com".split()
random.seed(31); pick = [(h, n, "wiki") for h, n in random.sample(sorted(wiki.items()), min(400, len(wiki)))]
pick += [(h, h, "big") for h in BIG]
SYS = {"greenhouse": r"greenhouse\.io", "lever": r"lever\.co", "ashby": r"ashbyhq\.com", "smartrecruiters": r"smartrecruiters\.com", "workable": r"workable\.com", "workday": r"myworkdayjobs\.com|myworkdaysite", "oracle": r"oraclecloud\.com/hcmUI|taleo\.net", "successfactors": r"successfactors\.|jobs2web|sapsf\.", "darwinbox": r"darwinbox\.", "zohorecruit": r"zohorecruit\.|recruit\.zoho", "keka": r"keka\.com", "freshteam": r"freshteam\.com", "peoplestrong": r"peoplestrong\.com", "phenom": r"phenompeople|phenom\.com", "icims": r"icims\.com", "eightfold": r"eightfold\.ai", "greythr/other": r"greythr|hirist|turbohire|ripplehire|skillate|mynexthire|talentrecruit|springrecruit|hono\.ai|adrenalin", "avature": r"avature\.net", "naukri page": r"naukri\.com", "linkedin page": r"linkedin\.com/(company|jobs)"}
LINK = re.compile(r"career|\bjobs?\b|join.?us|work.?with.?us|opening|vacanc|recruit|we.?re.?hiring|current.?opportunit", re.I)
URLS = collections.defaultdict(set)
def one(a):
    host, name, kind = a; s = requests.Session(); s.headers.update(H); n = [0]
    out = dict(host=host, kind=kind, state="site does not answer", sys=[], ld=0, listed=0, pdf=0, pages=0)
    def get(u):
        if n[0] >= 7: return None
        if n[0]: time.sleep(1.5)
        n[0] += 1
        try: return s.get(u, timeout=(10, 20), allow_redirects=True)
        except Exception: return None
    base = None
    for u in (f"https://www.{host}/", f"https://{host}/"):
        x = get(u)
        if x is not None and x.status_code == 200: base = x; break
        if x is not None: out["state"] = f"refused {x.status_code}" if x.status_code in (401, 403, 406, 429, 503) else f"error {x.status_code}"
    if base is None: out["pages"] = n[0]; return out
    R = rp.RobotFileParser(); q = get(up.urljoin(base.url, "/robots.txt")); R.parse(q.text.splitlines() if q is not None and q.status_code == 200 and "<html" not in q.text[:300].lower() else [])
    ok = lambda u: R.can_fetch(UA, u)
    def links(p):
        o = []
        for m in re.finditer(r"<a\b[^>]*href\s*=\s*[\"']([^\"'#]+)[\"'][^>]*>(.*?)</a>", p.text, re.I | re.S):
            t = re.sub(r"<[^>]+>|\s+", " ", m.group(2)).strip()
            if LINK.search(t) or LINK.search(m.group(1)): o.append((up.urljoin(p.url, m.group(1).strip()), t))
        return o
    def look(p):
        for m in re.finditer(r"https?://[\w.-]*(?:myworkdayjobs\.com|oraclecloud\.com|successfactors\.\w+|sapsf\.\w+|darwinbox\.\w+|peoplestrong\.com|zohorecruit\.\w+|keka\.com|phenompeople\.com|ripplehire\.com|turbohire\.co|mynexthire\.com)/[^\s\"'<>\\\\]*", p.text + " " + p.url): URLS[host].add(m.group(0)[:160])
        if re.search(r"rmkcdn|jobs2web|career\d*\.(successfactors|sapsf)", p.text): URLS[host].add("SFSITE " + p.url[:140])
        for k, v in SYS.items():
            if re.search(v, p.text + " " + p.url, re.I) and k not in out["sys"]: out["sys"].append(k)
        for m in re.finditer(r"<script[^>]*ld\+json[^>]*>(.*?)</script>", p.text, re.I | re.S): out["ld"] += len(re.findall(r'"JobPosting"', m.group(1)))
        out["listed"] = max(out["listed"], len(set(re.findall(r"(?:apply now|apply online|view job|job details|view details)", p.text, re.I))) and len(re.findall(r"apply now|apply online|view job|job details|view details", p.text, re.I)))
        out["pdf"] = max(out["pdf"], len(re.findall(r"href=[\"'][^\"']+\.pdf", p.text, re.I)))
    L = [x for x in links(base) if x[0].startswith("http")]
    L.sort(key=lambda x: (not re.search(r"career|job", x[0] + x[1], re.I), len(x[0])))
    if not L:
        for g in ("/careers", "/career"):
            u = up.urljoin(base.url, g)
            if ok(u):
                x = get(u)
                if x is not None and x.status_code == 200 and LINK.search(x.text[:200000]) and x.url.rstrip("/") != base.url.rstrip("/"): L = [(x.url, "guess")]; break
    if not L: out["state"] = "no careers page found"; out["pages"] = n[0]; return out
    if not ok(L[0][0]): out["state"] = "robots.txt says no"; out["pages"] = n[0]; return out
    out["state"] = "careers page found"; seen = set(); todo = [L[0][0]]
    while todo and n[0] < 7 and len(seen) < 3:
        u = todo.pop(0)
        if u in seen or re.search(r"linkedin|naukri|facebook|indeed", u): continue
        seen.add(u); p = get(u)
        for k, v in SYS.items():
            if re.search(v, u, re.I) and k not in out["sys"]: out["sys"].append(k)
        if p is None or p.status_code != 200: continue
        look(p); m = [z[0] for z in links(p) if z[0] not in seen and z[0].startswith("http") and (up.urlparse(z[0]).netloc != up.urlparse(p.url).netloc or ok(z[0]))]
        m.sort(key=lambda z: not re.search(r"opening|search|current|vacanc|job", z, re.I)); todo += m[:3]
    out["careers"] = L[0][0]; out["pages"] = n[0]; return out
t0 = time.time(); O = []
with cf.ThreadPoolExecutor(40) as ex:
    fs = [ex.submit(one, a) for a in pick]
    for f in cf.as_completed(fs):
        try: O.append(f.result())
        except Exception as e: O.append(dict(host="?", kind="wiki", state="program error " + type(e).__name__, sys=[], ld=0, listed=0, pdf=0, pages=0))
print("minutes", round((time.time() - t0) / 60, 1), "pages", sum(o["pages"] for o in O))
REAL = set(SYS) - {"naukri page", "linkedin page"}; OPEN = {"greenhouse", "lever", "ashby", "smartrecruiters", "workable"}
for kind in ("wiki", "big"):
    K = [o for o in O if o["kind"] == kind]; print("group", kind, len(K), collections.Counter(re.sub(r"error \d+", "error", o["state"]) for o in K).most_common())
    F = [o for o in K if o["state"] == "careers page found"]; way = collections.Counter()
    for o in F:
        way["open board" if set(o["sys"]) & OPEN else "job data in the page" if o["ld"] else "other hiring system" if set(o["sys"]) & REAL else "openings listed on the page" if o["listed"] >= 2 else "notices as PDF" if o["pdf"] >= 3 else "text, e-mail or built by script"] += 1
    print("  way", kind, way.most_common()); print("  systems", kind, collections.Counter(s for o in F for s in o["sys"]).most_common())
print("big list"); 
for o in sorted((o for o in O if o["kind"] == "big"), key=lambda o: o["host"]): print("  big", o["host"], "|", o["state"], "|", ",".join(s for s in o["sys"] if s in REAL), "| ld", o["ld"], "listed", o["listed"])
print("examples", [(o["host"], o["sys"][:3], o["listed"]) for o in O if o["kind"] == "wiki" and o["state"] == "careers page found"][:40])

# ---- can the hiring systems be read?
def robots(u):
    p = up.urlparse(u); q = rp.RobotFileParser()
    try:
        x = requests.get(f"{p.scheme}://{p.netloc}/robots.txt", headers=H, timeout=20); q.parse(x.text.splitlines() if x.status_code == 200 and "<html" not in x.text[:300].lower() else []); return q.can_fetch(UA, u)
    except Exception: return None
print("system addresses", {k: sorted(v)[:3] for k, v in list(URLS.items())[:60]})
def read(u):
    try:
        m = re.match(r"https?://([\w-]+)\.(wd\d+)\.myworkdayjobs\.com/(?:[a-z]{2}-[A-Z]{2}/)?([\w-]+)", u)
        if m:
            a = f"https://{m[1]}.{m[2]}.myworkdayjobs.com/wday/cxs/{m[1]}/{m[3]}/jobs"; g = robots(a)
            if g is False: return "workday", "robots no"
            x = requests.post(a, json=dict(appliedFacets={}, limit=20, offset=0, searchText="India"), headers=H, timeout=30); return "workday", (x.status_code, x.ok and x.json().get("total"))
        m = re.match(r"https?://([\w.-]+oraclecloud\.com)/hcmUI/CandidateExperience/\w+/sites/([\w-]+)", u)
        if m:
            a = f"https://{m[1]}/hcmRestApi/resources/latest/recruitingCEJobRequisitions"; g = robots(a)
            if g is False: return "oracle", "robots no"
            x = requests.get(a + f"?onlyData=true&expand=requisitionList.secondaryLocations&finder=findReqs;siteNumber={m[2]},facetsList=LOCATIONS,limit=25,locationId=300000000106947,sortBy=POSTING_DATES_DESC", headers=H, timeout=30)
            if not x.ok or not x.json().get("items"): x = requests.get(a + f"?onlyData=true&expand=requisitionList&finder=findReqs;siteNumber={m[2]},limit=25", headers=H, timeout=30)
            return "oracle", (x.status_code, x.ok and [i.get("TotalJobsCount") for i in x.json().get("items", [])])
        if u.startswith("SFSITE"):
            b = u.split()[1]; p = up.urlparse(b); a = f"{p.scheme}://{p.netloc}/search/?q=&locationsearch=India"
            if robots(a) is False: return "successfactors", "robots no"
            x = requests.get(a, headers=H, timeout=30); l = re.findall(r'href="(/job/[^"]+)"', x.text); y = re.search(r"of <b>([\d,]+)</b>", x.text); d = ""
            if l:
                time.sleep(2); z = requests.get(f"{p.scheme}://{p.netloc}" + l[0], headers=H, timeout=30).text; d = "JobPosting marked" if "schema.org/JobPosting" in z or '"JobPosting"' in z else "no mark"
            return "successfactors", (x.status_code, y and y.group(1), len(set(l)), d)
        m = re.match(r"https?://([\w.-]+darwinbox\.\w+)/", u)
        if m:
            a = f"https://{m[1]}/ms/candidateapi/job"; g = robots(a); x = requests.get(f"https://{m[1]}/ms/candidate/careers", headers=H, timeout=30); return "darwinbox", (g, x.status_code, len(x.text), "jobs in page" if re.search("experience|posted", x.text, re.I) else "built by script")
        k = re.search(r"zohorecruit|keka|peoplestrong|ripplehire|turbohire|mynexthire|phenom", u)
        if k:
            g = robots(u); x = requests.get(u, headers=H, timeout=30); return k.group(0), (g, x.status_code, len(x.text), len(re.findall(r"apply|JobPosting", x.text)))
    except Exception as e: return "failed", type(e).__name__
EXTRA = ["https://accenture.wd103.myworkdayjobs.com/AccentureCareers", "https://genpact.wd5.myworkdayjobs.com/External", "https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite", "https://wipro.wd3.myworkdayjobs.com/careers", "https://pwc.wd3.myworkdayjobs.com/Global_Experienced_Careers", "https://target.wd5.myworkdayjobs.com/targetcareers", "https://philips.wd3.myworkdayjobs.com/jobs-and-careers", "https://jpmc.fa.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001", "SFSITE https://careers.wipro.com/", "SFSITE https://careers.lupin.com/", "SFSITE https://jobs.sap.com/"]
done = set(); res = []
for h, us in [("known", EXTRA)] + list(URLS.items()):
    c = 0
    for u in sorted(us):
        key = up.urlparse(u.removeprefix("SFSITE ")).netloc
        if key in done and h != "known": continue
        z = read(u)
        if z: done.add(key); res.append((h, key, *z)); c += 1; time.sleep(1)
        if c >= 2 and h != "known": break
for z in res: print("  read", z)
