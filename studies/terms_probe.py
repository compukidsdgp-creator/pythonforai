"""Reads the terms pages of the career sites that we would like to read, and prints only the sentences about programs, copying and links."""
import re, html, time, urllib.parse as up, requests
H = {"User-Agent": "Mozilla/5.0 (compatible; SkillToJob/1.0; +https://pythonforai.in)"}
W = re.compile(r"robot|spider|scrap|automat(ed|ic) (means|quer|tool|process|access|system|device)|crawl|data.?min|harvest|deep.?link|hyperlink|framing|copy, (reproduce|distribute)|commercial (use|purpose)", re.I)
clean = lambda t: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style).*?</\1>", " ", t, flags=re.S | re.I))))
S = {"smartrecruiters": ["https://www.smartrecruiters.com/legal/candidate-terms/", "https://www.smartrecruiters.com/legal/terms-of-use/", "https://jobs.smartrecruiters.com/robots.txt", "https://api.smartrecruiters.com/robots.txt"], "greenhouse": ["https://boards-api.greenhouse.io/robots.txt", "https://www.greenhouse.com/legal/website-terms-of-use"], "lever": ["https://api.lever.co/robots.txt", "https://www.lever.co/terms-of-service/", "https://raw.githubusercontent.com/lever/postings-api/master/README.md"], "ashby": ["https://api.ashbyhq.com/robots.txt", "https://www.ashbyhq.com/terms"]}
for k, u in {"trent": "https://careers.trentlimited.com", "vodafoneidea": "https://careers.vodafoneidea.com", "mahindra": "https://jobs.mahindracareers.com", "birlasoft": "https://jobs.birlasoft.com", "lupin": "https://careers.lupin.com", "hero": "https://jobs.heromotocorp.com", "kotak": "https://www.kotak.com", "fortis": "https://www.fortishealthcare.com", "startek": "https://www.startek.com", "exl": "https://www.exlservice.com", "zensar": "https://www.zensar.com", "genpact": "https://www.genpact.com", "kotak-oracle": "https://hcbt.fa.em2.oraclecloud.com", "fortis-oracle": "https://fa-ermg-saasfaprod1.fa.ocs.oraclecloud.com", "startek-oracle": "https://fa-evuf-saasfaprod1.fa.ocs.oraclecloud.com"}.items():
    L = [u + "/robots.txt"]
    try:
        p = requests.get(u, headers=H, timeout=25).text
        L += list(dict.fromkeys(up.urljoin(u, m[1]) for m in re.finditer(r'<a[^>]+href="([^"#]+)"[^>]*>(.*?)</a>', p, re.S | re.I) if re.search(r"terms|disclaimer|legal", clean(m[2]) + m[1], re.I)))[:3]
    except Exception as e: print("site", k, type(e).__name__)
    S[k] = L
for k, L in S.items():
    for u in L:
        try:
            r = requests.get(u, headers=H, timeout=25); t = r.text if u.endswith((".txt", ".md")) else clean(r.text)
            if u.endswith("robots.txt"): print("terms", k, u, r.status_code, "|", re.sub(r"\s*\n\s*", " ; ", t)[:420] if r.ok else ""); continue
            hits = [s.strip() for s in re.split(r"(?<=[.;])\s", t) if W.search(s)]; print("terms", k, u, r.status_code, len(t), "hits", len(hits))
            for s in hits[:7]: print("terms     -", s[:330])
        except Exception as e: print("terms", k, u, type(e).__name__)
        time.sleep(1)
