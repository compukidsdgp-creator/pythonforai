"""How one job looks on two kinds of career systems (samples only)."""
import re, requests, time, json
H = {"User-Agent": "SkillToJob/1.0 (+https://pythonforai.in)"}
for b in ("https://careers.trentlimited.com", "https://careers.vodafoneidea.com", "https://careers.lupin.com"):
    p = requests.get(b + "/search/?q=&startrow=0", headers=H, timeout=40).text
    L = re.findall(r'href="(/job/[^"]+)"', p); print("look", b, len(p), len(L), L[:3], re.findall(r"[^<>]{0,60}(?:of|Results)[^<>]{0,60}<b>[^<]*</b>", p)[:4], re.findall(r'class="srHelp"[^>]*>[^<]+|"jobsTotal[^,]+|totalcount[^<]{0,60}', p, re.I)[:4])
    p2 = requests.get(b + "/search/?q=&startrow=25", headers=H, timeout=40).text; print("look  page 2", len(set(re.findall(r'href="(/job/[^"]+)"', p2)) - set(L)))
    x = requests.get(b + L[0], headers=H, timeout=40).text; print("look  meta", re.findall(r'<meta itemprop="[^>]+>', x)[:14]); print("look  props", sorted(set(re.findall(r'itemprop="(\w+)"', x)))); time.sleep(1)
    i = x.find('itemprop="description"'); print("look  text", re.sub(r"<[^>]+>|\s+", " ", x[i:i + 2500])[:500])
for n, h in (("startek", "fa-evuf-saasfaprod1.fa.ocs.oraclecloud.com"), ("zensar", "fa-etvl-saasfaprod1.fa.ocs.oraclecloud.com")):
    for s in ("CX_1", "CX_1001", "CX_2", "CX_2001", "CX", "CX_1002"):
        r = requests.get(f"https://{h}/hcmRestApi/resources/latest/recruitingCEJobRequisitions?onlyData=true&expand=requisitionList&finder=findReqs;siteNumber={s},limit=2", headers=H, timeout=40); i = (r.json().get("items") or [{}])[0] if r.ok else {}; print("look", n, s, i.get("TotalJobsCount"), json.dumps((i.get("requisitionList") or [{}])[0])[:700] if i.get("TotalJobsCount") else "")
        u = f"https://{h}/hcmUI/CandidateExperience/en/sites/{s}/job/{(i.get('requisitionList') or [{}])[0].get('Id')}"; 
        if i.get("TotalJobsCount"): print("look  page", u, requests.get(u, headers=H, timeout=40).status_code); break
