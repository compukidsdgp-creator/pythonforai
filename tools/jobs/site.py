"""Puts Skill to Job into website/: links in both menus, the box on the home page, the sitemap, and the list of files that may be published.

    python3 tools/jobs/site.py        can be run again at any time; also copies the newest openings as a reserve"""
import datetime, hashlib, json, re, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]; WEB = ROOT / "website"; J = "assets/jobs/"
RAW = "https://raw.githubusercontent.com/compukidsdgp-creator/skill-to-job/main/"
sha = lambda b: hashlib.sha256(b).hexdigest()
NEW = ["skill-to-job.html", J + "app.js", J + "words.js", J + "inter.woff2", J + "openings.json", J + "official.json"]
CHANGED = ["index.html", "sitemap.xml", "assets/js/nav.js"]
LINKS = [("index.html", '        <a href="blog.html" class="nav-link" style="color:var(--cyan2)">', '        <a href="skill-to-job.html" class="nav-link" style="color:#FFD43B;white-space:nowrap">Skill to Job</a>\n'),
         ("index.html", '  <a href="blog.html" class="mob-link" style="color:var(--cyan2)">', '  <a href="skill-to-job.html" class="mob-link" style="color:#FFD43B"><i class="bi bi-diagram-3-fill"></i> Skill to Job (free)</a>\n'),
         ("assets/js/nav.js", '        <a href="blog.html" class="sn-link" data-page="blog">', '        <a href="skill-to-job.html" class="sn-link" style="white-space:nowrap">Skill to Job</a>\n'),
         ("assets/js/nav.js", '      <a href="blog.html" class="sn-ml">', '      <a href="skill-to-job.html" class="sn-ml">🧭 Skill to Job (free)</a>\n')]


def main():
    known = json.loads((WEB / "known.json").read_text()); before = {n: (WEB / n).read_bytes() for n in NEW + CHANGED if (WEB / n).exists()}
    for n, u in (("openings.json", "data/openings.json"), ("official.json", "official.json")):
        with urllib.request.urlopen(RAW + u, timeout=60) as r: b = r.read()
        json.loads(b); (WEB / J / n).write_bytes(b)
    for name, spot, link in LINKS:
        f = WEB / name; x = f.read_text(encoding="utf-8")
        if link in x: continue
        if x.count(spot) != 1: sys.exit(f"{name}: no single place for the link")
        f.write_text(x.replace(spot, link + spot), encoding="utf-8")
    f = WEB / "index.html"; x = f.read_text(encoding="utf-8"); box = (ROOT / "tools/jobs/box.html").read_text(encoding="utf-8"); spot = '<section id="features" class="sec">'
    x = re.sub(r'<section id="skill-to-job".*?</section>\n', "", x, flags=re.S); assert x.count(spot) == 1; f.write_text(x.replace(spot, box + spot), encoding="utf-8")
    f = WEB / "skill-to-job.html"; x = f.read_text(encoding="utf-8")
    f.write_text(re.sub(r"(assets/jobs/(\w+\.js))\?v=\w+", lambda m: f"{m[1]}?v={sha((WEB / J / m[2]).read_bytes())[:8]}", x), encoding="utf-8")
    f = WEB / "sitemap.xml"; x = f.read_text(encoding="utf-8")
    if "/skill-to-job.html<" not in x: f.write_text(x.replace("</urlset>", f"  <url><loc>https://pythonforai.in/skill-to-job.html</loc><lastmod>{datetime.date.today()}</lastmod><changefreq>daily</changefreq><priority>0.9</priority></url>\n</urlset>"), encoding="utf-8")
    for n in NEW + CHANGED:
        k = known.setdefault(n, [])
        for b in (before.get(n), (WEB / n).read_bytes()):
            if b is not None and sha(b) not in k: k.append(sha(b))
    (WEB / "known.json").write_text(json.dumps(known, indent=1, sort_keys=True)); print("Skill to Job is in website/")


if __name__ == "__main__": main()
