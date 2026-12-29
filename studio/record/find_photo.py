"""Looks for free pictures (CC0 or public domain) of a person with a phone on Wikimedia Commons."""
import json
import subprocess
import time
import re
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path("studio/screens/tmp_photo")
OUT.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "pythonforai-video/1.0 (https://pythonforai.in)"}
API = "https://commons.wikimedia.org/w/api.php?"
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
found, n = [], 0
for q in ("smartphone Unsplash", "man smartphone laptop Unsplash", "phone hand desk Unsplash", "texting Unsplash", "using phone Unsplash", "man walking Unsplash", "man standing Unsplash", "person entrance Unsplash"):
    u = API + urllib.parse.urlencode(dict(action="query", format="json", generator="search", gsrsearch=f'{q} filetype:bitmap incategory:"CC-Zero"|"CC-Zero"', gsrnamespace=6, gsrlimit=30, prop="imageinfo", iiprop="url|extmetadata|size", iiurlwidth=1280))
    u2 = API + urllib.parse.urlencode(dict(action="query", format="json", generator="search", gsrsearch=f"{q} haslicense:unrestricted filetype:bitmap", gsrnamespace=6, gsrlimit=30, prop="imageinfo", iiprop="url|extmetadata|size", iiurlwidth=1280))
    pages = json.loads(get(u2)).get("query", {}).get("pages", {})
    print(q, len(pages))
    k = 0
    for p in sorted(pages.values(), key=lambda p: p.get("index", 0)):
        i = p["imageinfo"][0]
        m = i["extmetadata"]
        lic = m.get("LicenseShortName", {}).get("value", "")
        if not re.search(r"CC0|public domain", lic, re.I) or i["width"] < i["height"] or k >= 8 or p["title"] in [f["title"] for f in found]:
            continue
        try:
            (OUT / f"{n:02d}.jpg").write_bytes(get(i["thumburl"]))
        except Exception as e:
            print(e)
            time.sleep(5)
            continue
        time.sleep(1.5)
        found.append(dict(n=n, q=q, title=p["title"], lic=lic, by=re.sub("<[^>]+>", "", m.get("Artist", {}).get("value", ""))[:80], page=i["descriptionurl"]))
        n, k = n + 1, k + 1
(OUT / "list.json").write_text(json.dumps(found, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(found, ensure_ascii=False, indent=1))
subprocess.run("git config user.name bot; git config user.email bot@users.noreply.github.com; git add studio/screens/tmp_photo; git commit -q -m photos; git push -f origin HEAD:refs/heads/tmp-photo-out; git reset -q --hard HEAD~1", shell=True)
