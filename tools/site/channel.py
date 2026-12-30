"""Puts the channel's posts and project cards into website/, ready for publish.py.

    python3 tools/site/channel.py            add every post that is ready; prints what it did
A post is ready only when the owner approved its video in the admin AND the video is posted AND anyone can open it on YouTube.
Outside the PFA markers, the blog list and the sitemap, no existing page changes. A post that went live stays live."""
import hashlib, json, re, sys, urllib.error, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "blog"))
import build_blog as blog  # noqa: E402

HEAD = ('<div class="text-center" style="margin:{gap} auto 30px;max-width:640px"><h2 style="font-family:var(--fh);font-weight:700;font-size:clamp(1.5rem,3vw,2.1rem);color:var(--heading);margin-bottom:8px">From our YouTube channel</h2>'
        '<p style="color:var(--muted);margin:0">Projects built step by step on video, with free code.</p></div>')
BUTTON = '<a href="https://www.youtube.com/@pythonforaidotin" target="_blank" rel="noopener noreferrer" class="btn-o">'
sha = lambda b: hashlib.sha256(b).hexdigest()


def is_public(vid):
    """YouTube answers this only for a video that anyone can open. No key needed."""
    u = "https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote("https://www.youtube.com/watch?v=" + vid, safe="")
    try:
        with urllib.request.urlopen(u, timeout=30) as r: return r.status == 200
    except (urllib.error.URLError, TimeoutError): return False


def apply(web, posts, ledger, public=is_public):
    """Writes the ready posts into the website folder. Returns (posts now live, names of new ones)."""
    known = json.loads((web / "known.json").read_text()); before = {n: (web / n).read_bytes() for n in known if (web / n).exists()}
    live, new = [], []
    for item in blog.ready(posts, ledger):
        is_new = not (web / f"blog/{item[0]}.html").exists()
        if is_new and not public(item[2]["id"]): print(item[0], "waits: its video is not public yet"); continue
        live.append(item); new += [item[0]] * is_new
    if not live: return [], []
    (web / "blog/assets").mkdir(parents=True, exist_ok=True); made = set()

    def asset(n, data, pre="assets/"):
        f = web / "blog/assets" / n; made.add("blog/assets/" + n)
        if not f.exists(): f.write_bytes(data or (ROOT / "blog/assets" / n).read_bytes())      # pictures are made once
        return pre + n
    for slug, p, yt in live:
        (web / f"blog/{slug}.html").write_text(blog.page(slug, p, yt, asset, [(s, o) for s, o, _ in live if s != slug]), encoding="utf-8"); made.add(f"blog/{slug}.html")
        asset(slug + ".jpg", blog.thumb(p).read_bytes())
        blog.code_zip(p["project"], web / f"blog/files/{slug}.zip"); made.add(f"blog/files/{slug}.zip")       # the small ZIP of the guide and the video description
    site = lambda n, d: asset(n, d, "blog/assets/")
    for name, items, gap in (("portfolio.html", live, "64px"), ("index.html", live[:3], "56px")):
        f = web / name; f.write_text(blog.inject(f.read_text(encoding="utf-8"), "project", HEAD.format(gap=gap) + blog.cards(items, "project", site)), encoding="utf-8")
    # the tutorials page, and the home page button that opens it
    plan = json.loads((ROOT / "posting/plan.json").read_text(encoding="utf-8"))
    (web / "tutorials.html").write_text(blog.tutorials(live, posts, plan, site), encoding="utf-8"); made.add("tutorials.html")
    f = web / "index.html"; f.write_text(f.read_text(encoding="utf-8").replace(BUTTON, '<a href="tutorials.html" class="btn-o">'), encoding="utf-8")
    f = web / "assets/data/blogs.json"; old = [x for x in json.loads(f.read_text(encoding="utf-8")) if not x.get("url")]
    f.write_text(json.dumps([{"id": s, "slug": s, "title": p["title"], "excerpt": p["card"], "content": "", "category": p["category"], "tags": p["stack"], "thumbnail": f"blog/assets/{s}.webp",
                              "author": "Biswarup Mukherjee", "date": y["date"], "read_time": f"{round(p['seconds'] / 60)} min video + code", "featured": False, "url": f"blog/{s}.html"} for s, p, y in live] + old,
                            ensure_ascii=False, indent=2), encoding="utf-8")
    f = web / "sitemap.xml"; x = f.read_text(encoding="utf-8")
    for s, _, y in live:
        if f"/blog/{s}.html<" not in x:
            x = x.replace("</urlset>", f"  <url><loc>https://pythonforai.in/blog/{s}.html</loc><lastmod>{y['date']}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n</urlset>")
    if "/tutorials.html<" not in x:
        x = x.replace("</urlset>", f"  <url><loc>https://pythonforai.in/tutorials.html</loc><lastmod>{live[0][2]['date']}</lastmod><changefreq>weekly</changefreq><priority>0.9</priority></url>\n</urlset>")
    elif new: x = re.sub(r"(/tutorials\.html</loc><lastmod>)[^<]+", lambda m: m[1] + live[0][2]["date"], x)
    f.write_text(x, encoding="utf-8")
    for n in sorted(made | set(before)):
        k = known.setdefault(n, [])
        for b in (before.get(n), (web / n).read_bytes()):
            if b is not None and sha(b) not in k: k.append(sha(b))
    (web / "known.json").write_text(json.dumps(known, indent=1, sort_keys=True))
    return live, new


if __name__ == "__main__":
    live, new = apply(ROOT / "website", blog.load(), json.loads((ROOT / "posting/ledger.json").read_text(encoding="utf-8")))
    print(f"{len(live)} channel post(s) on the website, {len(new)} new" + (": " + ", ".join(new) if new else ""))
