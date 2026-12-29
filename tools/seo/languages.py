"""Which video gets an own English or Bengali voice, and how far each one is (owner's rule, 28 Dec 2026).
Hindi is on every video. English is added where the USA and Canada search the topic, Bengali where Bangladesh does; never both by habit.
    python3 tools/seo/languages.py                 the voices still to make, in posting order
    python3 tools/seo/languages.py measure [n]     refresh the oldest numbers (languages.yml, daily; one YouTube search costs 100 of 10,000 units)
Topics and videos: plan/languages.json. Numbers: plan/language_demand.json. The owner's own choices: posting/language_status.json."""
import json, os, sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LANGS = {"en": {"name": "English", "folder": "english", "geo": ("US", "CA"), "where": "the USA and Canada", "region": "US", "views": 20000},
         "bn": {"name": "Bengali", "folder": "bengali", "geo": ("BD",), "where": "Bangladesh", "region": "BD", "views": 10000}}
MORE, NEAR, OLD = 1.1, .8, 90               # interest compared with India: clearly more, about the same; days until a number is measured again
BIG = {"en": 50000, "bn": 20000}             # with these views, "about the same" is enough for English, and Bengali needs no comparison
LIVE_VIEWS, LIVE_SHARE = 300, .15           # after launch: real viewers count more than search numbers
rd = lambda p, d=None: json.loads(p.read_text(encoding="utf-8")) if p.exists() else d


def interest(lang, d):
    """Searches in the region compared with India: 2.0 = twice as common there. None = not measured, or too few searches to say."""
    t = d.get(lang + "_trend") or d.get("trend")
    if not t: return None
    v = t.get(LANGS[lang]["region"], 0)
    return round(v / max(t.get("IN", 0), 5), 1) if v >= 10 else 0


def verdict(lang, d):
    """(result, reason). yes = high search; soon = the region fits, views not measured yet; no."""
    L, i, m = LANGS[lang], interest(lang, d), (d.get(lang) or {}).get("views")
    fits = i is not None and i >= MORE
    if m is None:
        if i is None: return "soon", "Search numbers are not measured yet"
        near = "Bangla searches are being measured" if lang == "bn" else "About as common there as in India. YouTube views are being measured"
        if fits: return "soon", f"{i} times India’s interest in {'the USA' if lang == 'en' else 'Bangladesh'}. YouTube views are being measured"
        return ("no", "Less interest there than in India") if lang == "en" and i < NEAR else ("soon", near)
    n = f"{m:,} views on a typical video"
    if m >= BIG[lang] and (lang == "bn" or (i or 0) >= NEAR): return "yes", n if lang == "bn" or not fits else f"{i} times India’s interest, {n}"
    if fits and m >= L["views"]: return "yes", f"{i} times India’s interest, {n}"
    return "no", f"Low interest: {n}" if m < L["views"] else f"Less interest there than in India ({n})"


def lines(root, lang, vid, spec):
    """(script complete, voice complete) of one language version."""
    f = root / "studio" / LANGS[lang]["folder"] / f"{vid}.json"; say = rd(f)
    if not say or not spec or any(len(say.get(s["id"], [])) != len(s["say"]) for s in spec["scenes"]): return False, False
    sys.path.insert(0, str(root / "tools")); from language_voice import key
    return True, all((f.parent / vid / f"{key(lang, t)}.opus").exists() for L in say.values() for t in L)


def plan(root=ROOT, files=(), regions=None):
    """{video id: {topic, en: {...}, bn: {...}}}. files = names in the private Drive folder; regions = {video id: views by country}."""
    P, D, S = rd(root / "plan/languages.json"), rd(root / "plan/language_demand.json", {}), rd(root / "posting/language_status.json", {})
    led, out = rd(root / "posting/ledger.json"), {}
    onyt = {p["id"]: p for p in led["posts"] if p["kind"] == "long" and p["platform"] == "youtube" and p["status"] in ("scheduled", "posted")}
    for v in rd(root / "posting/plan.json")["longs"]:
        vid, info = v["id"], P["videos"].get(v["id"], {"topic": ""}); spec = rd(root / f"studio/specs/{vid}.json")
        r = out[vid] = {"topic": info["topic"]}; live = (regions or {}).get(vid) or {}
        for lang, L in LANGS.items():
            res, why = verdict(lang, D.get(info["topic"], {})) if info["topic"] else ("soon", "New topic, search numbers come next")
            block = info.get("no", {}).get(lang)
            if block: res, why = "no", block
            total, there = live.get("all", 0), sum(live.get(g, 0) for g in L["geo"])
            if not block and res != "yes" and total >= LIVE_VIEWS and there / total >= LIVE_SHARE: res, why = "yes", f"{round(100 * there / total)}% of its viewers are already in {L['where']}"
            own, done = S.get(f"{vid}/{lang}/pick", {}).get("s"), S.get(f"{vid}/{lang}/done")
            script, voice = lines(root, lang, vid, spec); want = own == "add" or (res == "yes" or voice) and own != "skip"; name = f"{vid}_{L['folder']}.mp3"; ready = name in files
            if voice and res != "yes" and not own: why = "Already recorded, so it is used"
            stage = "Added" if done else ("Ready for you" if vid in onyt else "Ready, waits for upload") if want and ready else "Voice recorded" if want and voice else "Script ready" if want and script else "To make" if want else "Being measured" if res == "soon" and own != "skip" else "Not needed"
            r[lang] = {"result": res, "why": why, "own": own or "", "want": bool(want or done), "stage": stage, "steps": [script, voice, ready, bool(done)], "file": name, "added": done["d"] if done else "", "views": there if total else None}
        r["all_views"], r["yt"] = live.get("all"), onyt[vid].get("url", "") if vid in onyt else ""
    return out


def due(P, D, now):
    """Everything that needs a (new) number, oldest first, video with the nearest date first."""
    order = list(dict.fromkeys(v["topic"] for v in P["videos"].values() if v["topic"])); jobs = []
    for k in order:
        d, t = D.get(k, {}), P["topics"][k]
        for kind in ("trend", "bn_trend", "en", "bn"):
            if not t.get(kind): continue
            if kind == "en" and (interest("en", d) or 0) < NEAR and d.get("trend"): continue       # the USA searches it clearly less than India: views would not change the answer
            day = d.get(kind, {}).get("day", "")
            if not day or (now - date.fromisoformat(day)).days >= OLD: jobs.append((day, kind, k))
    return sorted(jobs, key=lambda j: j[0])


def number(lang, m, day):
    """What one search says. Bengali counts only videos that are in Bangla, and needs at least 5 of them."""
    if lang == "bn": return {"views": m["bangla_median"] if m["bangla"] >= 5 else 0, "top": m["bangla_top"], "found": m["bangla"], "day": day.isoformat()}
    return {"views": m["long_median"], "top": m["long_top"], "found": m["found"], "day": day.isoformat()}


def measure(limit, root=ROOT):
    sys.path[:0] = [str(root / "tools/seo"), str(root / "tools/posting")]
    import demand, trends; from apis import ApiError, YouTube
    P, f = rd(root / "plan/languages.json"), root / "plan/language_demand.json"; D = rd(f, {}); now = datetime.now(timezone.utc); day = (now + timedelta(hours=5.5)).date(); yt = None
    jobs, stop = due(P, D, day), False; print(len(jobs), "numbers to refresh")
    for old, kind, k in [j for j in jobs if "trend" in j[1]][:limit]:
        geo = ["US", "CA", "BD", "IN"] if kind == "trend" else ["BD", "IN"]; v = trends.averages(P["topics"][k][kind], geo)
        if v: D.setdefault(k, {})[kind] = dict(zip(geo, v), day=day.isoformat())
        print("trend", k, v)
    for old, lang, k in [j for j in jobs if j[1] in LANGS][:limit]:
        if stop: break
        yt = yt or YouTube(); demand.REGION, demand.LANG = LANGS[lang]["region"], lang
        try: m = demand.measure(yt, P["topics"][k][lang], now)
        except ApiError as e: print("stopped:", e); stop = True; continue
        D.setdefault(k, {})[lang] = number(lang, m, day); print("views", lang, k, D[k][lang])
    f.write_text("{\n" + ",\n".join(" " + json.dumps(k) + ": " + json.dumps(v) for k, v in D.items()) + "\n}\n", encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1:2] == ["measure"]: measure(int(sys.argv[2]) if len(sys.argv) > 2 else 40)
    else:
        title = {v["id"]: v for v in rd(ROOT / "posting/plan.json")["longs"]}
        for vid, r in plan().items():
            for lang in LANGS:
                x = r[lang]
                if x["want"] and not x["steps"][1]: print(f"{vid:26}{LANGS[lang]['name']:9}{x['stage']:14}{'finished' if title[vid].get('finished') else 'Hindi first':13}{x['why']}")
