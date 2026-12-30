"""Builds the blog posts and the cards for the website.

python3 blog/build_blog.py                 -> blog/dist: only posts whose video is approved AND public on YouTube
python3 blog/build_blog.py --preview DIR   -> every post as one self-contained private file, plus the cards
Each post is a folder in blog/posts: post.json, run.py, hero.html (interactive opening), demo.html (optional),
before.html (optional, a section shown before the code).
When a live guide's text changes, set "updated": "YYYY-MM-DD" in its post.json; Google then sees the new date."""
import base64, html, io, json, re, shutil, subprocess, sys, zipfile
from pathlib import Path
from PIL import Image
from pygments import lex
from pygments.lexers import get_lexer_for_filename
from pygments.token import Token as T

ROOT = Path(__file__).resolve().parents[1]
SITE, REPO, PYODIDE = "https://pythonforai.in", "https://github.com/compukidsdgp-creator/pythonforai/tree/main/", "314.0.8"
esc = html.escape
KIND = [(T.Comment, "c"), (T.Literal.String.Doc, "d"), (T.String, "s"), (T.Literal.Scalar, "s"), (T.Keyword, "k"), (T.Name.Tag, "k"), (T.Operator.Word, "k"),
        (T.Name.Function, "f"), (T.Name.Decorator, "f"), (T.Number, "n"), (T.Name.Builtin, "b")]


def youtube_id(ledger, vid):
    """The public YouTube id, or None while the video is not posted."""
    for p in ledger["posts"]:
        if (p["id"], p["kind"], p["platform"], p["status"]) == (vid, "long", "youtube", "posted"):
            m = re.search(r"(?:youtu\.be/|v=)([\w-]{11})", p.get("url") or "")
            return m and m.group(1)
    return None


def highlight(src, name):
    out = [""]
    for tok, v in lex(src, get_lexer_for_filename(name)):
        c = next((c for t, c in KIND if tok in t), "")
        for i, part in enumerate(v.split("\n")):
            if i: out.append("")
            if part: out[-1] += f'<i class="{c}">{esc(part)}</i>' if c else esc(part)
    return out[:len(src.split("\n"))]


def lines(src, a, b):
    """Line numbers of the block from text a to text b, found in the real code so a highlight can never drift."""
    L = src.split("\n")
    i = next((k for k, x in enumerate(L) if a in x), None)
    j = i if b is None else next((k for k in range(i or 0, len(L)) if b in L[k]), None)
    if i is None or j is None: raise ValueError(f"code not found: {a!r} to {b!r}")
    return i + 1, j + 1


def webp(path, w):
    im = Image.open(path).convert("RGB"); b = io.BytesIO()
    im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(b, "WEBP", quality=82); return b.getvalue()


def thumb(p): return next(x for x in (ROOT / f"studio/assets/thumbs/{p['video']}_thumb.jpg", ROOT / f"studio/assets/{p['video']}_thumb.jpg") if x.exists())


def page(slug, p, yt, asset, others):
    src = {Path(f).name: (ROOT / p["project"] / f).read_text(encoding="utf-8").rstrip("\n") for f in p["files"]}
    first, url = next(iter(src)), f"{SITE}/blog/{slug}.html"
    part = lambda n: (ROOT / "blog/posts" / slug / n).read_text(encoding="utf-8") if (ROOT / "blog/posts" / slug / n).exists() else ""
    panes = "".join(f'<pre class="pane" id="pane-{i}" role="tabpanel" aria-labelledby="tab-{i}" data-f="{k}" tabindex="0"{"" if k == first else " hidden"}><code>' + "".join(
        f'<span class="ln" data-n="{n}">{l or " "}</span>' for n, l in enumerate(highlight(v, k), 1)) + "</code></pre>" for i, (k, v) in enumerate(src.items()))
    steps = ""
    for i, s in enumerate(p["steps"]):
        a, b = lines(src[s["file"]], *s["lines"])
        steps += f'<li class="step{" on" if not i else ""}" data-f="{s["file"]}" data-r="{a},{b}"><h3>{s["title"]}</h3><p>{s["text"]}</p></li>'
    img = f"{SITE}/blog/assets/{slug}.jpg"
    ld = [{"@context": "https://schema.org", "@type": ["BlogPosting", "TechArticle"], "headline": p["title"], "description": p["description"], "image": img, "url": url,
           "mainEntityOfPage": {"@type": "WebPage", "@id": url}, "inLanguage": "en",
           "author": {"@type": "Person", "name": "Biswarup Mukherjee"}, "publisher": {"@type": "Organization", "name": "Python for AI", "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/logo.png", "width": 512, "height": 512}}, "dependencies": p["needs"]}]
    if yt:
        ld[0]["datePublished"] = yt["date"]; ld[0]["dateModified"] = max(yt["date"], p.get("updated", ""))
        ld.append({"@context": "https://schema.org", "@type": "VideoObject", "name": p["title"], "description": p["description"], "thumbnailUrl": img,
                   "uploadDate": yt["date"], "duration": f"PT{p['seconds']}S", "embedUrl": "https://www.youtube.com/embed/" + yt["id"]})
    meta = f'<meta name="description" content="{esc(p["description"])}"><link rel="canonical" href="{url}"><meta property="og:site_name" content="Python for AI"><meta property="og:type" content="article"><meta property="og:title" content="{esc(p["title"])}"><meta property="og:description" content="{esc(p["description"])}"><meta property="og:url" content="{url}"><meta property="og:image" content="{img}"><meta property="og:image:alt" content="{esc(p["thumb_alt"])}"><meta name="twitter:card" content="summary_large_image">' + ("" if yt else '<meta name="robots" content="noindex">')
    inter = asset("inter.woff2", None)
    if not inter.startswith("data:"): meta += f'<link rel="preload" href="{inter}" as="font" type="font/woff2" crossorigin>'
    ads = '' if inter.startswith('data:') else '<script>(function(d,s){s.src="../assets/js/ads.js?h="+Math.floor(Date.now()/36e5);s.async=true;d.head.appendChild(s)})(document,document.createElement("script"))</script>'
    js = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")
    v = dict(TITLE=esc(p["title"]), META=meta, H1=esc(p["h1"]), DEK=esc(p["dek"]), LEVEL=esc(p["level"]), NAME=esc(p["name"]), MINS=str(round(p["seconds"] / 60)), HERO=part("hero.html"), DEMO=part("demo.html"), BEFORE=part("before.html"),
             THUMB=asset(slug + ".webp", webp(thumb(p), 1280)), LOGO=asset("logo.webp", LOGO), INTER=inter, ADS=ads, THUMBALT=esc(p["thumb_alt"]), JB=asset("jetbrains-mono.woff2", None),
             TABS="".join(f'<button role="tab" id="tab-{i}" aria-controls="pane-{i}" data-f="{k}" aria-selected="{str(k == first).lower()}" tabindex="{0 if k == first else -1}">{k}</button>' for i, k in enumerate(src)), PANES=panes, STEPS=steps,
             CHAPS="".join(f'<li><button data-t="{t}" aria-label="Play from {t // 60}:{t % 60:02d}, {esc(n)}"><b>{t // 60}:{t % 60:02d}</b>{esc(n)}</button></li>' for t, n in p["chapters"]), RUNLEAD=esc(p["run_lead"]), RUNNER=esc(part("run.py").rstrip("\n")),
             SETUP=p["setup"], KNOW=p["know"], GITTEXT=esc(p["github"]), TURN=p["turn"], GH=REPO + p["project"], VER=PYODIDE, LD=js(ld), SRC=js(src), PAGEJS=js(url), YTJS=js(yt["id"] if yt else ""), SHAREJS=js(p["share"]),
             CARDS="".join(f'<a class="next" href="{s}.html"><img src="{asset(s + "-card.webp", webp(thumb(o), 640))}" alt="" width="640" height="360" loading="lazy"><b>{esc(o["name"])}</b><span>{esc(o["card"])}</span></a>' for s, o in others[:2]))
    t = (ROOT / "blog/template.html").read_text(encoding="utf-8")
    if not others: t = re.sub(r'<section id="more">.*?</section>', "", t, flags=re.S)
    if not v["RUNNER"]: t = re.sub(r'<section id="run">.*?</section>', "", t, flags=re.S)
    miss = {k for k in re.findall(r"\{\{([A-Z0-9]+)\}\}", t) if k not in v}
    if miss: raise ValueError(f"no content for {miss}")
    return re.sub(r"\{\{([A-Z0-9]+)\}\}", lambda m: v[m.group(1)], t)      # one pass, so code that contains {{ }} is left alone


CARD_CSS = """<style>.pfa-cards{display:flex;flex-wrap:wrap;justify-content:center;gap:28px;font-family:Inter,system-ui,sans-serif;text-align:left}
.pfa-card{width:min(100%,358px);background:#0e1b31;color:#edf3fc;border-radius:16px;overflow:hidden;display:flex;flex-direction:column}.pfa-card img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;display:block}
.pfa-card div{padding:20px 22px 22px;display:flex;flex-direction:column;gap:8px;flex:1}.pfa-card h3{font-size:21px;line-height:1.2;letter-spacing:-.02em;margin:0;color:#edf3fc!important}.pfa-card p{color:#adbdd6;font-size:16px;line-height:1.5;margin:0}.pfa-card small{color:#ffd43b;font-size:14.5px;font-weight:600}
.pfa-card nav{display:flex;flex-wrap:wrap;gap:10px;margin-top:auto;padding-top:12px}.pfa-card a{color:#edf3fc;font-weight:650;font-size:15.5px;text-decoration:none;border:1px solid #3a5585;border-radius:9px;padding:9px 13px}.pfa-card a.p{background:#ffd43b;border-color:#ffd43b;color:#14223a}.pfa-card a:focus-visible{outline:3px solid #6aa5ff;outline-offset:2px}</style>"""


def cards(posts, kind, asset, base="blog/"):
    """kind 'blog' = article cards; 'project' = portfolio and home page cards with video and code links."""
    out = []
    for slug, p, yt in posts:
        art = f'<a class="p" href="{base}{slug}.html">Read the guide</a>'
        links = art if kind == "blog" else art + (f'<a href="https://youtu.be/{yt["id"]}">Video</a>' if yt else "") + f'<a href="{REPO + p["project"]}">Code</a>'
        top = p["category"] if kind == "blog" else ", ".join(p["stack"])
        out.append(f'<article class="pfa-card" data-category="{esc(p["category"] if kind == "blog" else p["tech"])}"><img src="{asset(slug + "-card.webp", webp(thumb(p), 640))}" alt="{esc(p["thumb_alt"])}" width="640" height="360" loading="lazy">'
                   f'<div><small>{esc(top)}</small><h3>{esc(p["title"] if kind == "blog" else p["name"])}</h3><p>{esc(p["card"])}</p><nav>{links}</nav></div></article>')
    return CARD_CSS + '<div class="pfa-cards">' + "".join(out) + "</div>"


def tutorials(live, posts, plan, asset):
    """The cascading page of every public video, plus the next three as "Coming soon"."""
    V = [dict(name=p["name"], card=p["card"], tech=", ".join(p["stack"]), min=round(p["seconds"] / 60), img=asset(s + "-card.webp", webp(thumb(p), 640)), alt=p["thumb_alt"],
              video="https://youtu.be/" + yt["id"], guide=f"blog/{s}.html") for s, p, yt in live]
    done, by = {p["video"] for _, p, _ in live}, {p["video"]: p for p in posts.values()}
    for v in [v for v in plan["longs"] if v["id"] not in done][:3]:
        p = by.get(v["id"]); V.append(dict(name=p["name"] if p else v["title"], card=p["card"] if p else "A new project video with the complete code.", tech=v["playlist"].split(" ", 1)[1], soon=1))
    d = "Free Python, AI and Excel project videos in Hindi and English, each with a written guide and the complete code."
    u = SITE + "/tutorials.html"; img = f"{SITE}/blog/assets/{live[0][0]}.jpg"
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Free video tutorials", "url": u, "description": d,
          "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i, "url": f"{SITE}/blog/{s}.html", "name": p["title"]} for i, (s, p, _) in enumerate(live, 1)]}}
    js = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")
    meta = (f'<meta name="description" content="{d}"><link rel="canonical" href="{u}"><meta property="og:site_name" content="Python for AI"><meta property="og:type" content="website"><meta property="og:title" content="Free video tutorials">'
            f'<meta property="og:description" content="{d}"><meta property="og:url" content="{u}"><meta property="og:image" content="{img}"><meta name="twitter:card" content="summary_large_image"><script type="application/ld+json">{js(ld)}</script>')
    v = {"META": meta, "FONT": asset("inter.woff2", None), "LOGO": asset("logo.webp", LOGO), "V": js(V), "LIST": "".join(f'<li><a href="blog/{s}.html">{esc(p["title"])}</a></li>' for s, p, _ in live),
         "DRUMCSS": (ROOT / "blog/drum.css").read_text(encoding="utf-8"), "DRUMJS": (ROOT / "blog/drum.js").read_text(encoding="utf-8")}
    return re.sub(r"%(META|FONT|LOGO|V|LIST|DRUMCSS|DRUMJS)%", lambda m: v[m.group(1)], (ROOT / "blog/tutorials.html").read_text(encoding="utf-8"))


def inject(page_html, name, block):
    """Puts the cards between <!-- PFA:name --> and <!-- /PFA:name -->. Nothing else on the page can change."""
    a, b = f"<!-- PFA:{name} -->", f"<!-- /PFA:{name} -->"
    if page_html.count(a) != 1 or page_html.count(b) != 1 or page_html.index(a) > page_html.index(b): raise ValueError(f"markers for {name} missing")
    return page_html[:page_html.index(a) + len(a)] + "\n" + block + "\n" + page_html[page_html.index(b):]


def ready(all_posts, ledger):
    """Newest first: only posts whose video the owner approved and that is public on YouTube."""
    out = []
    for slug, p in all_posts.items():
        yid = youtube_id(ledger, p["video"])
        if yid and p["video"] in ledger["approved"]:
            d = next(x["date"] for x in ledger["posts"] if x["id"] == p["video"] and x["platform"] == "youtube" and x["kind"] == "long")
            out.append((slug, p, {"id": yid, "date": d}))
    return sorted(out, key=lambda x: x[2]["date"], reverse=True)


def load(): return {f.parent.name: json.loads(f.read_text(encoding="utf-8")) for f in sorted((ROOT / "blog/posts").glob("*/post.json"))}


_b = io.BytesIO(); _i = Image.open(ROOT / "studio/assets/brand/logo_v2.png"); _i.resize((96, round(_i.height * 96 / _i.width)), Image.LANCZOS).save(_b, "WEBP", lossless=True); LOGO = _b.getvalue()


def code_zip(project, to):
    """The student gets only this project, a few kilobytes, not the whole repository. Only files that git knows."""
    folder = ROOT / project
    files = subprocess.run(["git", "ls-files", "."], cwd=folder, capture_output=True, text=True, check=True).stdout.splitlines()
    to.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(to, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            if not f.startswith("tests/") and f != "pytest.ini":
                i = zipfile.ZipInfo(f"{folder.name}/{f}", (2027, 1, 1, 0, 0, 0))
                i.compress_type, i.external_attr = zipfile.ZIP_DEFLATED, (0o755 if f.endswith(".sh") else 0o644) << 16
                z.writestr(i, (folder / f).read_bytes())


def main(argv):
    posts, ledger = load(), json.loads((ROOT / "posting/ledger.json").read_text(encoding="utf-8"))
    if argv[:1] == ["--preview"]:
        out = Path(argv[1]); out.mkdir(parents=True, exist_ok=True)
        def asset(n, data):
            data = data or (ROOT / "blog/assets" / n).read_bytes()
            return f"data:{'font/woff2' if n.endswith('woff2') else 'image/webp'};base64," + base64.b64encode(data).decode()
        for slug, p in posts.items(): (out / f"{slug}-blog-sample.html").write_text(page(slug, p, None, asset, [x for x in posts.items() if x[0] != slug]), encoding="utf-8")
        return posts, asset
    dist = ROOT / "blog/dist"; shutil.rmtree(dist, ignore_errors=True); (dist / "blog/assets").mkdir(parents=True)
    def asset(n, data, pre="assets/"):
        (dist / "blog/assets" / n).write_bytes(data or (ROOT / "blog/assets" / n).read_bytes()); return pre + n
    live = ready(posts, ledger)
    for slug, p, yt in live:
        (dist / f"blog/{slug}.html").write_text(page(slug, p, yt, asset, [(s, o) for s, o, _ in live if s != slug]), encoding="utf-8")
        shutil.copy(thumb(p), dist / f"blog/assets/{slug}.jpg")
        code_zip(p["project"], dist / f"blog/files/{slug}.zip")
    site = lambda n, d: asset(n, d, "blog/assets/")
    if live:
        for k in ("blog", "project"): (dist / f"cards-{k}.html").write_text(cards(live, k, site), encoding="utf-8")
    print(f"{len(live)} post(s) ready to publish, {len(posts) - len(live)} waiting for approval or a public video")


if __name__ == "__main__": main(sys.argv[1:])
