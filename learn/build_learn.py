"""Builds the "Learn with ease" lessons.

python3 learn/build_learn.py --preview DIR   -> every lesson as one private file
Each lesson is learn/lessons/<slug>/lesson.json, with [English, Hindi] texts. Every program is really run and recorded
here, and every assignment answer is checked, so a wrong lesson cannot be built."""
import base64, hashlib, html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in ("learn", "blog"): sys.path.insert(0, str(ROOT / p))
import tracer
from build_blog import LOGO, PYODIDE, SITE, highlight

esc = html.escape
two = lambda p: f'<span class="en">{esc(p[0], False)}</span><span class="hi" lang="hi">{esc(p[1], False)}</span>'
js = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
code = lambda s: "".join(f'<span class="ln" data-n="{i}">{l or " "}</span>' for i, l in enumerate(highlight(s, "a.py"), 1))
LEVELS = [["Easy", "आसान"], ["Medium", "मध्यम"], ["Hard", "कठिन"], ["Challenge", "चुनौती"]]
COLOURS = ["#ffd43b", "#6fd5e8", "#ffae7a", "#a9dd8d"]


def check(L):
    """Runs everything. Returns the lesson with recordings and expected answers."""
    for p in L["programs"]:
        p["trace"] = t = tracer.trace(p["code"], p.setdefault("inputs", []))
        if t["error"] and not p.get("fails"): raise ValueError(f"program {p['id']}: {t['error']['text']}")
        ran, told = {s["l"] for s in t["steps"]}, [l for l, _ in p["lines"]]
        if set(told) != ran: raise ValueError(f"program {p['id']}: lines {sorted(ran ^ set(told))} are not explained")
    L["heroTrace"] = tracer.trace(L["hero"], L.get("hero_inputs", []))
    ids = {p["id"] for p in L["programs"]}
    for k in L["tasks"]:
        if k["like"] not in ids: raise ValueError(f"task {k['id']} is like no program")
        k["need"], k["must"], k["inputs"] = k.get("need", L.get("uses", [])), k.get("must", []), k.get("in", [])
        more, names = k.get("cases", []), []
        for c in more: names += [n for n in c if n != "in" and n not in names]
        first = {n: next((l.split("=", 1)[1].strip() for l in k["start"].split("\n") if l.replace(" ", "").startswith(n + "=")), None) for n in names}
        if None in first.values(): raise ValueError(f"task {k['id']}: {first} is not in the starting code")
        k["cases"] = []
        for c in [first | {"in": k["inputs"]}] + more:
            data = {n: v for n, v in c.items() if n != "in"}; out, err = tracer.run(tracer.swap(k["solution"], data), c.get("in", k["inputs"]))
            if err: raise ValueError(f"task {k['id']}: {err['text']}")
            k["cases"].append({"set": data, "in": c.get("in", k["inputs"]), "out": out})
        G = lambda s: tracer.grade(s, k["cases"], k["need"], k["must"])
        if not G(k["solution"])["ok"]: raise ValueError(f"task {k['id']}: the answer is wrong: {G(k['solution'])}")
        if G(k["start"])["ok"]: raise ValueError(f"task {k['id']}: passes without any work")
        if more and G(f"{k['start']}\nfor _ in [1]:\n    print({k['cases'][0]['out'].rstrip()!r})")["ok"]: raise ValueError(f"task {k['id']}: a fixed answer passes")
    n = len(L["programs"])
    if not 5 <= n <= 8 or len(L["tasks"]) != n or len(L["mistakes"]) != 3: raise ValueError(f"{L['slug']}: {n} programs, {len(L['tasks'])} tasks, {len(L['mistakes'])} mistakes")
    if any(len(a.strip()) > 15 for a, _ in L["anatomy"]["parts"]): raise ValueError(f"{L['slug']}: a label in the explanation is too long to fit")
    def pairs(x, at=""):                                          # every text needs both languages
        if isinstance(x, dict): [pairs(v, f"{at}.{k}") for k, v in x.items() if k not in ("trace", "heroTrace", "cases", "need", "must", "in", "inputs", "hero_inputs", "pick")]
        elif isinstance(x, list):
            if len(x) == 2 and all(isinstance(i, str) for i in x):
                if not all(i.strip() for i in x): raise ValueError(f"empty text at {at}")
            else: [pairs(v, f"{at}[{i}]") for i, v in enumerate(x)]
    pairs(L)
    return L


def page(L, asset, preview, links=None):
    L = check(json.loads(json.dumps(L))); url = f"{SITE}/learn/{L['slug']}.html"; like = {p["id"]: (i, p) for i, p in enumerate(L["programs"], 1)}
    src, at = "", 0                                               # underline each explained part of the example
    for i, (a, _) in enumerate(L["anatomy"]["parts"]):
        x = L["anatomy"]["code"].index(a, at); src += esc(L["anatomy"]["code"][at:x], False) + f'<mark style="--c:{COLOURS[i % 4]}">{esc(a, False)}</mark>'; at = x + len(a)
    src += esc(L["anatomy"]["code"][at:], False)
    ana = f'<div class="ana"><pre>{src}</pre><dl>' + "".join(f'<div style="--c:{COLOURS[i % 4]}"><dt>{esc(a.strip())}</dt><dd>{two(b)}</dd></div>' for i, (a, b) in enumerate(L["anatomy"]["parts"])) + "</dl></div>"
    rail = lambda X, pre, tab: "".join(f'<li role="presentation"><button role="tab" id="{pre}t-{x["id"]}" data-id="{x["id"]}" aria-controls="{pre}-{x["id"]}" aria-selected="{str(not i).lower()}" tabindex="{-1 if i else 0}"><b>{i + 1}</b><span>{two(x["title"])}<span class="stx"></span></span></button></li>' for i, x in enumerate(X))
    lv = lambda n: f'<span class="lv"><i>{"".join(f"<u{' class=o' if j < n else ''}></u>" for j in range(4))}</i>{two(LEVELS[n - 1])}</span>'
    cards = "".join(f'<li><div class="meta">{lv(p["level"])}<span class="stt"></span></div><button id="pt-{p["id"]}" data-id="{p["id"]}" aria-pressed="{str(not i).lower()}"><b>{i + 1}</b><span>{two(p["title"])}</span></button><p>{two(p["goal"])}</p><pre aria-hidden="true">{chr(10).join(highlight(p["code"], "a.py"))}</pre><div class="cb"><button class="btn s wa">{two(["Watch", "देखिए"])}</button><button class="btn s tr">{two(["Try it", "खुद चलाइए"])}</button></div></li>' for i, p in enumerate(L["programs"]))
    progs = "".join(f'<article id="p-{p["id"]}" role="tabpanel" aria-labelledby="pt-{p["id"]}"{" hidden" if i else ""}><h3>{two(p["title"])}</h3><p class="lead">{two(p["goal"])}</p><div class="plr"><pre class="pl pc">{code(p["code"])}</pre></div>'
                    f'<div class="acts"><button class="btn ed">{two(["Change this code and run it", "यह code बदलकर चलाइए"])}</button></div><ol class="why">' + "".join(f'<li data-l="{l}"><b>{two([f"Line {l}", f"Line {l}"])}</b><span>{two(x)}</span></li>' for l, x in p["lines"]) + "</ol></article>" for i, p in enumerate(L["programs"]))
    def task(i, k):
        n, p = like[k["like"]]
        return (f'<article id="a-{k["id"]}" role="tabpanel" aria-labelledby="at-{k["id"]}"{" hidden" if i else ""}><div class="chd"><span>{two([f"Challenge {i + 1} of {len(L['tasks'])}"] * 2)}</span>{lv(p["level"])}<span class="stw"></span></div><h3>{two(k["title"])}</h3><p>{two(k["text"])}</p><p class="need">{two([f"Similar to program {n}: {p["title"][0]}", f"Program {n} जैसा: {p["title"][1]}"])}</p>'
                f'<div class="box"><textarea class="ts" spellcheck="false" autocapitalize="off" aria-label="{esc(k["title"][0])}: your code">{esc(k["start"])}</textarea><div class="side"><h4>{two(["Should print", "यह print होना चाहिए"])}</h4><pre class="wt">{esc(k["cases"][0]["out"].rstrip())}</pre><h4>{two(["Your output", "आपका output"])}<span class="pill"></span></h4><pre class="mo"> </pre></div></div>'
                f'<div class="acts go"><button class="btn p ck">Check</button><button class="btn rn">{two(["Run", "चलाइए"])}</button><button class="btn sh">{two(["Show every step", "हर step दिखाइए"])}</button></div><div class="fbx" aria-live="polite"></div><div class="acts"><button class="btn s hb">Hint</button><button class="btn s sl" hidden>{two(["Show the answer", "जवाब दिखाइए"])}</button></div><p class="fb hint" hidden>{two(k["hint"])}</p><div class="mine"></div></article>')
    ld = [{"@context": "https://schema.org", "@type": "LearningResource", "name": L["title"], "description": L["description"], "url": url, "inLanguage": ["en", "hi"], "learningResourceType": ["Lesson", "Exercise"], "educationalLevel": "Beginner", "teaches": L["name"] + " in Python", "isAccessibleForFree": True, "dateModified": L["updated"],
           "author": {"@type": "Person", "name": "Biswarup Mukherjee"}, "publisher": {"@type": "Organization", "name": "Python for AI", "url": SITE + "/"}}]
    d = esc(L["description"])
    meta = (f'<meta name="description" content="{d}"><link rel="canonical" href="{url}"><meta property="og:site_name" content="Python for AI"><meta property="og:type" content="article"><meta property="og:title" content="{esc(L["title"])}"><meta property="og:description" content="{d}"><meta property="og:url" content="{url}">'
            + ('<meta name="robots" content="noindex">' if preview else ""))
    data = {"slug": L["slug"], "name": L["name"], "hero": L["heroTrace"], "watch": L["watch"], "programs": [{k: p[k] for k in ("id", "code", "trace", "inputs")} for p in L["programs"]], "tasks": [{k: x[k] for k in ("id", "solution", "cases", "need", "must", "inputs")} for x in L["tasks"]]}
    rng = "".join(f'<div><code>{esc(a, False)}</code>{"".join(f"<span class=cell>{esc(str(x), False)}</span>" for x in b)}</div>' for a, b in L["side"]["rows"])
    W = lambda ext: (ROOT / f"learn/watch/{L['watch']['kind']}.{ext}").read_text(encoding="utf-8").strip()
    link = lambda x, word: f'<a href="{x["slug"]}.html"><small>{two(word)}</small>{two(x["name"])}</a>' if x else ""
    near = "" if links is None else f'<div class="w"><div class="lks">{link(links[0], ["Previous lesson", "पिछला lesson"])}{link(links[1], ["Next lesson", "अगला lesson"])}</div><p class="all"><a href="../learn.html">{two(["All lessons: Learn with ease", "सभी lessons: Learn with ease"])}</a></p></div>'
    v = dict(TITLE=esc(L["title"]), META=meta, LD=js(ld), INTER=asset("inter.woff2"), JB=asset("jetbrains-mono.woff2"), LOGO=asset("logo.webp", LOGO), H1=two(L["h1"]), DEK=two(L["dek"]), NEED=two(L["need"]), NP=str(len(L["programs"])),
             INTRO="".join(f"<p>{two(x)}</p>" for x in L["intro"]), ANATOMY=ana, EXPLAIN=two(L["explain"]), SIDETITLE=two(L["side"]["title"]), SIDETEXT=two(L["side"]["text"]), SIDEROWS=rng, LINKS=near,
             MISTAKES="".join(f'<li><div class="pair"><pre style="--m:var(--bad)">{esc(m["bad"])}</pre><pre style="--m:var(--ok)">{esc(m["good"])}</pre></div><p>{two(m["text"])}</p></li>' for m in L["mistakes"]),
             PRAIL=cards, HERO=f'<pre>{code(L["hero"])}</pre>', LEVEL=two(L["level"]), TIME=two(L["time"]), NAME=esc(L["name"]), PROGRAMS=progs, TRAIL=rail(L["tasks"], "a", "a"), TASKS="".join(task(i, k) for i, k in enumerate(L["tasks"])), PLAY=esc(L["play"]), PLAYIN=esc(L["play_input"]),
             DATA=js(data), TRACER=js((ROOT / "learn/tracer.py").read_text(encoding="utf-8")), PAGEJS=js(url), VER=PYODIDE, ADS="" if preview else '<script src="../assets/js/ads.js" async></script>')
    t = (ROOT / "learn/template.html").read_text(encoding="utf-8").replace("{{WATCH}}", W("html") + "\n").replace("{{WATCHJS}}", W("js") + "\n").replace("{{NP}}", v["NP"]).replace("{{NT}}", str(len(L["tasks"])))
    t = t.replace("{{WTITLE}}", two(L["watch"]["title"]) if "title" in L["watch"] else "").replace("{{WLEAD}}", two(L["watch"]["lead"]) if "lead" in L["watch"] else "")
    t = re.sub(r"\{\{=(.*?)\|(.*?)\}\}", lambda m: two([m.group(1), m.group(2)]), t)
    miss = {k for k in re.findall(r"\{\{([A-Z0-9]+)\}\}", t) if k not in v}
    if miss: raise ValueError(f"no content for {miss}")
    return re.sub(r"\{\{([A-Z0-9]+)\}\}", lambda m: v[m.group(1)], t)


def lessons(): return [json.loads(f.read_text(encoding="utf-8")) for f in sorted((ROOT / "learn/lessons").glob("*/lesson.json"))]


def locked():
    """The owner approved this design. Only after the owner approves a change is learn/locked.json updated."""
    want = json.loads((ROOT / "learn/locked.json").read_text())
    bad = [n for n, h in want.items() if n != "approved" and hashlib.sha256((ROOT / "learn" / n).read_bytes()).hexdigest() != h]
    if bad: sys.exit(f"locked and changed: {', '.join(bad)}. See STYLE_GUIDE.md.")


def main(a):
    locked()
    if a[:1] != ["--preview"]: sys.exit(__doc__)
    out = Path(a[1]); out.mkdir(parents=True, exist_ok=True)
    asset = lambda n, data=None: f"data:{'font/woff2' if n.endswith('woff2') else 'image/webp'};base64," + base64.b64encode(data or (ROOT / "blog/assets" / n).read_bytes()).decode()
    for L in lessons(): f = out / f"{L['slug']}-lesson.html"; f.write_text(page(L, asset, True), encoding="utf-8"); print(f, f.stat().st_size // 1024, "KB")


if __name__ == "__main__": main(sys.argv[1:])
