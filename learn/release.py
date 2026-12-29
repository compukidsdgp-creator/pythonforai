"""Decides which lessons are ready to show the owner, approved, and due, and writes the due ones into website/.

python3 learn/release.py status        what is ready, approved and next
python3 learn/release.py site          put every due and approved lesson and the "Learn with ease" page into website/
python3 learn/release.py preview DIR   all finished lessons and the page, for the private look in the admin

A lesson goes live only when its date has come AND the owner approved exactly this version (its fingerprint is in approved.json)."""
import hashlib, json, re, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "learn"))
import build_learn as B  # noqa: E402
DAYS = "Mon Wed Sat"
sha = lambda b: hashlib.sha256(b).hexdigest()
today = lambda: datetime.now(timezone(timedelta(hours=5, minutes=30))).date().isoformat()
read = lambda p, d=None: json.loads(p.read_text(encoding="utf-8")) if p.exists() else d


def mark(slug, root=ROOT): return sha((root / f"learn/lessons/{slug}/lesson.json").read_bytes())[:16]


def state(root=ROOT, day=None):
    """The plan with what is true now: written, tested, approved, due."""
    day, plan = day or today(), read(root / "learn/curriculum.json"); ok, tested = read(root / "learn/approved.json", {}), read(root / "learn/tested.json", {}); rows = []
    for x in plan["lessons"]:
        x = dict(x, date=x["date5"] if plan["pace"] == 5 else x["date"]); x["written"] = (root / f"learn/lessons/{x['slug']}/lesson.json").exists()
        if x["written"]: m = mark(x["slug"], root); x["mark"], x["tested"], x["approved"] = m, tested.get(x["slug"]) == m, ok.get(x["slug"], {}).get("mark") == m
        x["live"] = (root / f"website/learn/{x['slug']}.html").exists(); x["due"] = bool(x.get("approved") and x["tested"] and x["date"] <= day); rows.append(x)
    return plan, rows


def waiting(rows): return [x for x in rows if x["written"] and x["tested"] and not x["approved"]]


def stamp(w): return sha("|".join(f"{x['slug']}={x['mark']}" for x in w).encode())[:16]      # names the exact lessons and their exact content
def batch(rows): return stamp(waiting(rows))      # the exact set the owner saw


def approve(root, seen, day):
    """Approves the lessons the owner saw, and nothing that was added or changed after that.
    Lessons that were added behind them later (owner, 29 Dec 2026) do not stop the button: they wait for the next time. Any change in a lesson he saw still does."""
    now = waiting(state(root)[1]); w = next((now[:n] for n in range(len(now), 0, -1) if stamp(now[:n]) == seen), [])
    if not w: raise ValueError("the lessons have changed since that page was opened. Refresh the admin and look again")
    p = root / "learn/approved.json"; ok = read(p, {})
    for x in w: ok[x["slug"]] = {"mark": x["mark"], "day": day}
    p.write_text(json.dumps(ok, indent=1, sort_keys=True) + "\n", encoding="utf-8"); return f"{len(w)} lessons" + (f" ({len(now) - len(w)} newer waiting for you)" if len(now) > len(w) else "")


def hub(plan, rows, live, asset, preview, base="learn/"):
    """The page that lists every lesson by module. Later topics are named, without a promise of a date."""
    L = {s: read(ROOT / f"learn/lessons/{s}/lesson.json") for s in live}; two, esc = B.two, B.esc; out, n = [], 0
    for m in plan["modules"]:
        mine = [x for x in rows if x["module"] == m["n"]]; on = [x for x in mine if x["slug"] in live]
        if not on: continue
        items = ""
        for x in mine:
            i = mine.index(x) + 1; items += f'<li data-s="{x["slug"]}"><b>{i}</b><a href="{base}{x["slug"]}.html">{two(L[x["slug"]].get("name2") or [L[x["slug"]]["name"]] * 2)}</a></li>' if x in on else f'<li class="soon"><b>{i}</b><span>{esc(x["title"])} <small>{two(["coming soon", "जल्द आएगा"])}</small></span></li>'
        out.append(f'<section><div><h2>{two(m["name"])}</h2><p>{two([f"{len(on)} of {len(mine)} lessons ready", f"{len(mine)} में से {len(on)} lessons तैयार"])}</p></div><ol>{items}</ol></section>')
    order = [x["slug"] for x in rows if x["slug"] in live]; mod = {x["slug"]: next(m["name"] for m in plan["modules"] if m["n"] == x["module"]) for x in rows}; name = lambda s: two(L[s].get("name2") or [L[s]["name"]] * 2)
    rail = "".join(f'<button><b>{i}</b><span>{name(s)}</span></button>' for i, s in enumerate(order, 1))
    cards = "".join(f'<article class="dc" data-s="{s}"><pre>{chr(10).join(B.highlight(L[s]["hero"], "a.py"))}</pre><div class="in"><small>{two(mod[s])}</small><h2>{name(s)}</h2><p>{two(L[s]["dek"])}</p><div class="ft"><a class="p" href="{base}{s}.html">{two(["Open the lesson", "Lesson खोलिए"])}</a><span class="x">{two([f"{len(L[s]['tasks'])} challenges"] * 2)}</span></div></div></article>' for s in order)
    drum = lambda x: (ROOT / f"blog/drum.{x}").read_text(encoding="utf-8")
    url = B.SITE + "/learn.html"
    d = "Learn Python step by step with short animated lessons, live code and checked challenges. From print() to Pandas and Matplotlib. Free, in English and Hindi."
    meta = f'<meta name="description" content="{d}"><link rel="canonical" href="{url}"><meta property="og:title" content="Learn Python with ease"><meta property="og:description" content="{d}"><meta property="og:url" content="{url}">' + ('<meta name="robots" content="noindex">' if preview else "")
    ld = {"@context": "https://schema.org", "@type": "Course", "name": "Learn Python with ease", "description": d, "url": url, "inLanguage": ["en", "hi"], "isAccessibleForFree": True, "provider": {"@type": "Organization", "name": "Python for AI", "url": B.SITE + "/"}}
    t = re.sub(r"\{\{=(.*?)\|(.*?)\}\}", lambda x: two([x[1], x[2]]), (ROOT / "learn/hub.html").read_text(encoding="utf-8"))
    v = dict(META=meta, LD=B.js(ld), INTER=asset("inter.woff2"), JB=asset("jetbrains-mono.woff2"), RAIL=rail, CARDS=cards, DRUMCSS=drum("css"), DRUMJS=drum("js"), LOGO=asset("logo.webp", B.LOGO), FIRST=f"{base}{order[0]}.html", MODULES="".join(out), TASKS=B.js({s: len(L[s]["tasks"]) for s in order}), ADS="" if preview else '<script src="assets/js/ads.js" async></script>')
    return re.sub(r"\{\{([A-Z]+)\}\}", lambda m: v[m[1]], t)


def write(folder, plan, rows, live, preview):
    """Pages and the shared fonts. Returns the names written."""
    made = []; (folder / "learn/assets").mkdir(parents=True, exist_ok=True)
    def asset(n, data=None, pre="assets/"):
        f = folder / "learn/assets" / n; b = data or (ROOT / "blog/assets" / n).read_bytes()
        if not f.exists() or f.read_bytes() != b: f.write_bytes(b)
        made.append("learn/assets/" + n); return pre + n
    order = [x["slug"] for x in rows if x["slug"] in live]
    names = {s: read(ROOT / f"learn/lessons/{s}/lesson.json") for s in order}; ref = lambda i: dict(slug=order[i], name=[names[order[i]]["name"]] * 2) if 0 <= i < len(order) else None
    for i, s in enumerate(order):
        (folder / f"learn/{s}.html").write_text(B.page(names[s], asset, preview, (ref(i - 1), ref(i + 1))), encoding="utf-8"); made.append(f"learn/{s}.html")
    (folder / "learn.html").write_text(hub(plan, rows, live, lambda n, d=None: asset(n, d, "learn/assets/"), preview), encoding="utf-8"); made.append("learn.html"); return sorted(set(made))


def home_link(web):
    """The link in both menus and the box on the home page (owner's yes of 29 Dec 2026). It appears with the first lessons, once."""
    f, d = web / "index.html", ROOT / "learn/home_link"; x = f.read_text(encoding="utf-8")
    if 'href="learn.html"' in x: return False
    for n, before in read(d / "before.json").items():
        if x.count(before) != 1: print(f"::warning::home page: no single place for the {n} link, so no link was added"); return False
        x = x.replace(before, (d / f"{n}.html").read_text(encoding="utf-8") + before)
    f.write_text(x, encoding="utf-8"); return True


def site(web, day=None):
    B.locked(); plan, rows = state(ROOT, day); live = {x["slug"] for x in rows if x["due"] or x["live"] and x["written"] and x.get("approved")}
    new = [x["slug"] for x in rows if x["slug"] in live and not x["live"]]; stuck = [x["slug"] for x in rows if x["live"] and x["slug"] not in live]
    if stuck: sys.exit(f"these live lessons were changed and need a new approval: {', '.join(stuck)}")
    if not live: return [], []
    known = json.loads((web / "known.json").read_text()); names = [f"learn/{s}.html" for s in live] + ["learn.html", "sitemap.xml", "index.html", "learn/assets/inter.woff2", "learn/assets/jetbrains-mono.woff2", "learn/assets/logo.webp"]
    before = {n: (web / n).read_bytes() for n in names if (web / n).exists()}; made = write(web, plan, rows, live, False) + (["index.html"] if home_link(web) else [])
    f = web / "sitemap.xml"; x = f.read_text(encoding="utf-8")
    for n, pr in [("learn.html", "0.9")] + [(f"learn/{r['slug']}.html", "0.8") for r in rows if r["slug"] in live]:
        if f"/{n}<" not in x: x = x.replace("</urlset>", f"  <url><loc>{B.SITE}/{n}</loc><lastmod>{day or today()}</lastmod><changefreq>monthly</changefreq><priority>{pr}</priority></url>\n</urlset>")
    if new: x = re.sub(r"(/learn\.html</loc><lastmod>)[^<]+", lambda m: m[1] + (day or today()), x)
    f.write_text(x, encoding="utf-8")
    for n in made + ["sitemap.xml"]:
        k = known.setdefault(n, [])
        for b in (before.get(n), (web / n).read_bytes()):
            if b is not None and sha(b) not in k: k.append(sha(b))
    (web / "known.json").write_text(json.dumps(known, indent=1, sort_keys=True)); return sorted(live), new


def admin():
    """What the admin's Lessons page shows."""
    plan, rows = state(); w = waiting(rows); soon = [x for x in rows if not x["live"]][:30]
    keep = lambda x: {k: x.get(k) for k in ("slug", "title", "date", "kind", "written", "tested", "approved", "live")} | {"module": next(m["name"][0] for m in plan["modules"] if m["n"] == x["module"])}
    return {"total": len(rows), "live": sum(x["live"] for x in rows), "approved": sum(bool(x.get("approved")) and not x["live"] for x in rows), "waiting": [keep(x) for x in w], "batch": batch(rows) if w else "", "soon": [keep(x) for x in soon], "pace": plan["pace"], "written": sum(x["written"] for x in rows)}


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["status"]: d = admin(); print(json.dumps({k: v if not isinstance(v, list) else [x["slug"] for x in v][:12] for k, v in d.items()}, indent=1))
    elif a[:1] == ["site"]: live, new = site(ROOT / "website"); print(f"{len(live)} lessons on the website, {len(new)} new" + (": " + ", ".join(new) if new else ""))
    elif a[:1] == ["preview"]: plan, rows = state(); live = {x["slug"] for x in rows if x["written"]}; print(len(write(Path(a[1]), plan, rows, live, True)), "files")
    else: sys.exit(__doc__)
