"""Feasibility test, 31 Dec 2026: how many open jobs in India do public company job boards show?
Reads only the public job-board addresses that the hiring systems offer without a login. One request per company, with pauses. Keeps no job texts."""
import collections, concurrent.futures as cf, json, re, sys, time
import requests
UA = {"User-Agent": "PythonForAI-feasibility-test (github.com/compukidsdgp-creator/pythonforai)"}
CITY = r"india|bengaluru|bangalore|mumbai|pune|hyderabad|chennai|gurgaon|gurugram|noida|delhi|kolkata|ahmedabad|kochi|coimbatore|jaipur|indore|thiruvananthapuram|trivandrum|chandigarh|bhubaneswar|vadodara|nagpur|lucknow|mysuru|mysore|surat|goa\b"
IN = re.compile(CITY, re.I)
S = dict(
 greenhouse="phonepe postman groww druva rubrik databricks stripe cloudflare mongodb elastic gitlab figma airbnb coinbase zscaler okta twilio datadog hackerrank inmobi glance slice cred razorpaysoftwareprivatelimited sumologic newrelic nutanix cohesity thoughtspot navi tekion toast samsara roku pinterest reddit dropbox instacart lyft robinhood asana discord brex affirm gusto airtable duolingo grammarly purestorage hubspot hubspotjobs intercom amplitude mixpanel braze klaviyo celonis contentful snyk wise agoda n26 adyen bitgo bitpanda okx ripple chainlink moengage whatfix chargebee zenoti highradius capillarytech clevertap uniphore observeai gupshup icertis sprinklr freshworks innovaccer netskope commvault confluent couchbase cockroachlabs scaleai turing toptal canonical remotecom deel upgrad unacademy byjus vedantu physicswallah skyscanner thetradedesk appsflyer branch sentry vercel netlify kong hashicorp tines verkada fivetran dbtlabs starburst sigmacomputing 6sense gleanwork glean anthropic deepmind waymo zoox nuro aurora tripadvisor udemy coursera khanacademy guidewire blackduck appdirect smartsheet anaplan flexport project44 fourkites alphasense harness harnessinc cars24 meesho licious spinny delhivery zepto swiggy ola rapido porter shiprocket dream11 mpl games24x7 sharechat dailyhunt paytm mobikwik cashfree juspay setu m2p perfios signzy axio jar fi epifi jupiter niyo zolve open".split(),
 lever="cred meesho paytm mindtickle whatfix fampay upstox hevodata zeta razorpay spotify palantir netflix plivo saviynt sonatype matillion egen zuora crypto welocalize jumpcloud acko nium fi epifi porter dream11 juspay sprinto atlan hasura zepto swiggy rapido spinny cars24 coindcx leadsquared browserstack postman gojek aircall highspot ro nielsen veeva binance immutable shyftlabs trustwallet housing smallcase cloudsek safe entrata clari outreach quantcast attentive kraken wealthsimple pointclickcare arcadia sysdig appen lifen mistral contentsquare valgenesis levelai toku appzen voltus arrcus nimblerx zimperium regrello tala matchgroup weareplanet dnb ion kpler sonarsource hypersonix fronted xsolla theathletic".split(),
 ashby="openai notion ramp linear replit cursor perplexity elevenlabs cohere supabase posthog atlan sarvam scapia composio lightspeed vapi deel sierra decagon harvey clay zapier airwallex multiplier rippling plain watershed benchling snowflake confluent kraken.com quora vanta drata sprinto hackerone smallest-ai portkey emergent hyperverge netomi rocketlane skydo superhuman docker mercor langchain pinecone llamaindex baseten modal anyscale fireworks-ai together replicate runwayml character ema poshmark uipath nabla everai nirmata lovable juspay phonepe apna".split(),
 smartrecruiters="Visa BoschGroup Swiggy ServiceNow Freshworks NielsenIQ Experian Ubisoft2 Wabtec AveryDennison Sutherland WNSGlobalServices144 LTIMindtree Devoteam PublicisGroupe Eurofins McDonaldsCorporation Accor AccorCorpo Equinox Sodexo SGS Continental KONE Ingersoll Nagarro1 Kyndryl Version1 Verifone Endava Epam Intuitive Turing Entain Colliers2 JLL Alstom Hitachi Square CERN Biorad Gameloft Zenoti Flipkart PhonePe Delhivery HCLTech Coforge1 Virtusa TheHeinekenCompany AECOM2 WesternDigital Arrow Ness Alten Nexthink SquareTrade".split(),
 workable="careem hyperverge zenduty tinuiti huggingface blinkit rapido bluestone testbook fitternity kapture smartsheet pocket-fm mavenclinic nerdy speechify epignosis tamara rackspace simplilearn toppr physicswallah moglix innoviti".split(),
 recruitee="bunq channable tellent hostinger vodafoneziggo".split())
def get(u, **k):
    for i in range(2):
        try:
            r = requests.get(u, headers=UA, timeout=25, **k)
            if r.status_code == 200: return r.json()
            if r.status_code != 429: return None
        except Exception: pass
        time.sleep(3)
def jobs(ats, s):
    """[(title, place, date, link)] or None"""
    if ats == "greenhouse":
        d = get(f"https://boards-api.greenhouse.io/v1/boards/{s}/jobs"); return d and [(j["title"], j["location"]["name"] or "", j.get("first_published") or j.get("updated_at") or "", j["absolute_url"]) for j in d["jobs"]]
    if ats == "lever":
        d = get(f"https://api.lever.co/v0/postings/{s}?mode=json"); return d if d is None else [(j["text"], " ".join([str((j.get("categories") or {}).get("location")), *((j.get("categories") or {}).get("allLocations") or []), str(j.get("country"))]).replace("IN", "India") if j.get("country") == "IN" else str((j.get("categories") or {}).get("location")), time.strftime("%Y-%m-%d", time.gmtime(j.get("createdAt", 0) / 1000)), j["hostedUrl"]) for j in d]
    if ats == "ashby":
        d = get(f"https://api.ashbyhq.com/posting-api/job-board/{s}"); return d and [(j["title"], j.get("location", "") + " " + " ".join(x.get("location", "") for x in j.get("secondaryLocations") or []), j.get("publishedAt") or "", j["jobUrl"]) for j in d["jobs"]]
    if ats == "smartrecruiters":
        out = []
        for o in range(0, 500, 100):
            d = get(f"https://api.smartrecruiters.com/v1/companies/{s}/postings", params=dict(country="in", limit=100, offset=o))
            if not d: break
            out += [(j["name"], "India " + (j["location"].get("city") or ""), j.get("releasedDate") or "", j["id"]) for j in d["content"]]
            if o + 100 >= d["totalFound"]: break
        return out or None
    if ats == "workable":
        d = get(f"https://apply.workable.com/api/v1/widget/accounts/{s}"); return d and [(j["title"], f"{j.get('city')} {j.get('country')}", j.get("published_on") or "", j["url"]) for j in d.get("jobs", [])]
    if ats == "recruitee":
        d = get(f"https://{s}.recruitee.com/api/offers/"); return d and [(j["title"], f"{j.get('city')} {j.get('country')}", j.get("published_at") or "", j["careers_url"]) for j in d["offers"]]
def one(a):
    try: return a, jobs(*a)
    except Exception as e: return a, None
begin = time.time(); allj = []; rows = []
with cf.ThreadPoolExecutor(8) as x:
    for (ats, s), j in x.map(one, [(a, s) for a, l in S.items() for s in dict.fromkeys(l)]):
        if j is None: rows.append((ats, s, None, 0)); continue
        i = [q for q in j if IN.search(q[1])]; rows.append((ats, s, len(j), len(i))); allj += [(ats, s, *q) for q in i]
print("seconds", round(time.time() - begin))
for a in S:
    r = [q for q in rows if q[0] == a]; ok = [q for q in r if q[2] is not None]
    print(a, "asked", len(r), "answered", len(ok), "with India", sum(1 for q in ok if q[3]), "jobs in India", sum(q[3] for q in ok))
co = {}
for q in rows:
    if q[3]: co[q[1].lower()] = max(co.get(q[1].lower(), 0), q[3])
print("companies with India jobs", len(co), "jobs", len(allj))
print("biggest", sorted(co.items(), key=lambda x: -x[1])[:40])
print("no answer", [f"{q[0]}:{q[1]}" for q in rows if q[2] is None])
T = [j[2] for j in allj]; has = lambda p: sum(1 for t in T if re.search(p, t, re.I))
for n, p in dict(intern=r"\bintern(ship)?\b|trainee|apprentice", fresher=r"fresher|graduate|entry.level|\bjunior\b|associate|\bjr\b", senior=r"senior|\bsr\b|lead|principal|staff|manager|director|head|architect|\bvp\b", software=r"engineer|developer|sde|software|programmer", data=r"data|analytics|analyst|machine learning|\bml\b|\bai\b", sales=r"sales|account executive|business development|customer success", support=r"support|service desk|operations", marketing=r"marketing|content|seo|brand", finance=r"finance|account(ant|ing)|audit|tax", hr=r"recruit|talent|\bhr\b|people", design=r"design|\bux\b|\bui\b").items(): print("title", n, has(p))
print("cities", collections.Counter(m.group(0).lower() for j in allj for m in [IN.search(j[3])]).most_common(16))
now = time.time(); age = []
for j in allj:
    try: age.append((now - time.mktime(time.strptime(j[4][:10], "%Y-%m-%d"))) / 86400)
    except Exception: pass
age.sort(); print("age days: known", len(age), "median", round(age[len(age)//2]) if age else None, "over 60 days", sum(a > 60 for a in age), "over 180", sum(a > 180 for a in age))
for u in ("https://www.ncs.gov.in/robots.txt", "https://www.apprenticeshipindia.gov.in/robots.txt", "https://www.ssc.gov.in/robots.txt", "https://upsc.gov.in/robots.txt", "https://api.adzuna.com/v1/api/jobs/in/categories"):
    try: r = requests.get(u, headers=UA, timeout=20); print("site", u, r.status_code, repr(r.text[:220]))
    except Exception as e: print("site", u, type(e).__name__)
