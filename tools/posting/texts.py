"""Titles, descriptions, chapters and captions for every post. Pure text, no network.
Refuses text the owner does not allow (local classes, exam years) and anything over a platform's limit."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = "https://pythonforai.in"
CODE = "https://github.com/compukidsdgp-creator/pythonforai/tree/main/"
CHANNEL = "https://www.youtube.com/@pythonforaidotin"
# Monetisation and trademark safety (28 Dec 2026): league names, betting and money-game words never go out in a text
RISKY = re.compile(r"\bipl\b|indian premier league|आईपीएल|\bwpl\b|dream ?11|\bsatta\b|सट्टा|betting tips?|fantasy (?:team|league|cricket)|sure ?shot|guaranteed (?:win|profit|return)", re.I)
BANNED = re.compile(r"durgapur|asansol|admission|board exam|20\d\d board", re.I)
PAID = {"paid": "Disclaimer: this project needs a paid Claude plan, which is not free. Prices and limits can change, so check claude.com/pricing before you start.",
        "paid_or_api": "Disclaimer: this project needs a paid Claude plan or a pay-as-you-go API key, which are not free. Prices and limits can change, so check claude.com/pricing before you start.",
        "api_limits": "Note: this project uses an AI API with free limits. Going over them can cost money, so check the current limits before you start."}


class NotReady(Exception):
    """Something the owner or I still have to add. Nothing is posted."""


def clock(s): return f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}" if s >= 3600 else f"{s // 60:02d}:{s % 60:02d}"


def chapters(scenes, labels, total):
    """YouTube's rules: start at 0:00, at least three, each at least 10 seconds long."""
    out = []
    for s in scenes:
        t = int(s["start"])
        if out and s["end"] - s["start"] < 10: continue            # the 5-second channel intro
        if out and t - out[-1][0] < 10: continue
        if total - t < 10 and out: break
        out.append((0 if not out else t, labels[s["id"]]))
    return out if len(out) >= 3 else []


def playlist(p, root=ROOT):
    """{title, description} of a plan playlist such as "1 Advanced Excel"."""
    return json.loads((root / "posting/channel.json").read_text(encoding="utf-8"))["playlists"][p.split()[0]]


def guide(vid, root=ROOT):
    for f in (root / "blog/posts").glob("*/post.json"):
        p = json.loads(f.read_text(encoding="utf-8"))
        if p["video"] == vid: return f.parent.name, p
    return None, None


def check(text, limit, what):
    if RISKY.search(text): raise NotReady(f"{what} has a word that is not safe for ads or trademarks: {RISKY.search(text).group(0)}")
    if BANNED.search(text): raise NotReady(f"{what} mentions something the owner does not allow: {BANNED.search(text).group(0)}")
    if len(text) > limit: raise NotReady(f"{what} is too long ({len(text)} of {limit})")
    return text


def cost_line(item, seo):
    if item["playlist"].split()[0] in ("18", "19") and "cost" not in seo:
        raise NotReady("this playlist needs a cost line: set seo.cost to free, paid, paid_or_api or api_limits")
    return PAID.get(seo.get("cost", "free"), "")


def hashtags(seo, n): return " ".join("#" + re.sub(r"\W", "", t.title()) for t in seo["tags"][:n])


def long_youtube(item, spec, scenes, total, root=ROOT):
    seo, (slug, post) = spec["seo"], guide(item["id"], root)
    if not slug: raise NotReady("its website guide has not been written yet")
    ch = chapters(scenes, {s["id"]: s["label"] for s in spec["scenes"]}, total)
    parts = [cost_line(item, seo), "\n\n".join(seo["lead"]),
             f"Free code: {CODE}{post['project']}\nWritten guide, with code you can run in the page: {SITE}/blog/{slug}.html",
             "Chapters\n" + "\n".join(f"{clock(t)} {n}" for t, n in ch) if ch else "",
             f"More projects: {CHANNEL}", "The voice in this video is AI-generated.", hashtags(seo, 3)]
    d = "\n\n".join(p for p in parts if p).replace("<", "").replace(">", "")
    tags, size = [], 0
    for t in seo["tags"]:
        size += len(t) + (2 if " " in t else 0) + 1
        if size > 480: break
        tags.append(t)
    out = {"title": check(seo["title"], 100, "The title"), "description": check(d, 4900, "The description"), "tags": tags}
    if "hi" in seo:                                   # shown to people who use YouTube in Hindi
        h = d.replace("\n\n".join(seo["lead"]), "\n\n".join(seo["hi"]["lead"])).replace("Free code: ", "फ़्री कोड: ").replace("Written guide, with code you can run in the page: ", "लिखित गाइड: ").replace("More projects: ", "और प्रोजेक्ट: ").replace("The voice in this video is AI-generated.", "इस वीडियो की आवाज़ AI से बनी है।")
        out["hi"] = {"title": check(seo["hi"]["title"], 100, "The Hindi title"), "description": check(h, 4900, "The Hindi description")}
    return out


def first_comment(vid, root=ROOT):
    """Our own first comment under a long video, for the owner to post and pin."""
    slug, post = guide(vid, root)
    return f"Free code: {CODE}{post['project']}\nStep-by-step guide: {SITE}/blog/{slug}.html\n\nKoi error aaye to yahan likhiye. Agla project kya banayein?"


def long_facebook(item, spec, url, root=ROOT):
    seo, (slug, post) = spec["seo"], guide(item["id"], root)
    t = "\n\n".join(p for p in [cost_line(item, seo), post["title"], seo["lead"][0], f"Free code and written guide: {SITE}/blog/{slug}.html", f"Watch on YouTube: {url}",
                                "The voice in this video is AI-generated.", hashtags(seo, 3)] if p)
    return {"mark": post["title"], "title": check(post["title"], 100, "The title"), "text": check(t, 5000, "The post")}


def reel(item, spec, r, platform, url):
    """r = one entry of studio/reels/<id>.json: {n, title, text, tags}"""
    cost = cost_line(item, spec["seo"]); tags = " ".join("#" + t for t in r["tags"][:3 if platform != "instagram" else 5]); ai = "Voice: AI-generated."
    if platform == "youtube":
        return {"title": check(r["title"], 100, "The Short's title"), "description": check("\n\n".join(p for p in [cost, r["text"], "Full video with free code: " + url, ai, tags] if p), 4900, "The description"), "tags": r["tags"]}
    where = "Full video: link in bio, on our YouTube channel." if platform == "instagram" else "Full video with free code: " + url
    head = r["title"].replace(" #shorts", "")
    return {"mark": head, "text": check("\n\n".join(p for p in [head, cost, r["text"], where, ai, tags] if p), 2200, "The caption")}


def timing(spec, root=ROOT):
    sys.path.insert(0, str(root / "studio"))
    import render
    scenes, total, _ = render.timeline(spec, root / "studio/voice" / spec["id"])
    return scenes, total


def srt(scenes):
    """Hindi captions from the script. Long lines are split so that each caption is short enough to read."""
    def ts(t): ms = int(round(t * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    out = []
    for s in scenes:
        for at, ln, text in zip(s["steps"], s["lens"], s["texts"]):
            if not text: continue
            parts = [""]
            for w in text.split():
                if len(parts[-1]) + len(w) > 64: parts.append("")
                parts[-1] = (parts[-1] + " " + w).strip()
            n = sum(map(len, parts)); t = at
            for p in parts: d = ln * len(p) / n; out.append(f"{len(out) + 1}\n{ts(t)} --> {ts(t + d)}\n{p}\n"); t += d
    return "\n".join(out)
