#!/usr/bin/env python3
"""The practical check (locked by the owner, 30 December 2026):  python3 tools/practical/check.py <video id>
Every video teaches a professional application. A new or remade video is not finished until this passes.
The spec carries a block "practical":
  problem   who has which problem today, in one sentence
  learn     what the student can do or explain afterwards
  workflow  [[step, why it is there and why at this place], ...]  3 to 7 steps, in order
  roles     {"see_it": [scene ids], "setup": [...], "workflow": [...], "mistake": [...], "limits": [...], "your_own": [...]}
  setup     every command that a viewer needs, exactly as on the screen
  screens   folder in studio/screens with pictures of the real program (or "none: reason")
  your_own  what the viewer changes to use it for himself or a client
  wins      [[scene id, what the viewer has or understands at this point], ...]  the small rewards on the way
  loop      [scene id where a question is opened, scene id where it is answered, the question]
  flow      {"map": scene, "run": scene, "here": [3 or more scenes]}: check number 8 of the standard, see FLOW below
  recap     scene id where the viewer hears what he has built and can do now"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SINCE = "2026-12-30"
ROLES = ("see_it", "setup", "workflow", "mistake", "limits", "your_own")
SEE_BY, HANDS_ON, WIN_GAP = 45, .55, 100                       # the running program within 45 seconds; more than half of the time is doing; never longer than this without a win for the viewer

FLOW_SINCE, FLOW_BY, FLOW_RUN = "2027-01-01", 150, .55          # the complete flow (owner, 1 Jan 2027): the map within 150 seconds, the run through it in the second half
FLOW_FREE = {"pfa_phone_app": "approved before the rule, small system (owner, 1 Jan 2027)", "pfa_phone_python": "approved before the rule, small system (owner, 1 Jan 2027)"}


def seconds(scene):
    return sum(len(x if isinstance(x, str) else next(iter(x.values()))) for x in scene["say"]) * .075 + scene.get("hold", 0)


def problems(spec, page="", readme=""):
    p, out = spec.get("practical"), []
    if not p:
        return ["the spec has no block 'practical'"]
    for k in ("problem", "learn", "your_own"):
        if len(str(p.get(k, ""))) < 30:
            out.append(f"{k}: say it in a full sentence")
    w = p.get("workflow", [])
    if not 3 <= len(w) <= 7 or any(len(x) != 2 or len(x[1]) < 20 for x in w):
        out.append("workflow: 3 to 7 steps, each with the reason why it is there")
    ids, at, t = {s["id"]: s for s in spec["scenes"]}, {}, 0
    for s in spec["scenes"]:
        at[s["id"]] = t
        t += seconds(s)
    roles = p.get("roles", {})
    for r in ROLES:
        if not roles.get(r):
            out.append(f"no scene for: {r}")
        out += [f"{r}: scene {i} does not exist" for i in roles.get(r, []) if i not in ids]
    seen = [at[i] for i in roles.get("see_it", []) if i in at]
    if seen and min(seen) > SEE_BY:
        out.append(f"the running program comes only after {min(seen):.0f} seconds, the limit is {SEE_BY}")
    doing = {i for r in ROLES if r != "limits" for i in roles.get(r, []) if i in ids}
    share = sum(seconds(ids[i]) for i in doing) / max(t, 1)
    if share < HANDS_ON:
        out.append(f"only {share:.0%} of the video is doing, at least {HANDS_ON:.0%} is needed")
    wins = [w for w in p.get("wins", []) if len(w) == 2 and w[0] in ids and len(w[1]) >= 15]
    if len(wins) < 4:
        out.append("wins: at least 4 small rewards, each with its scene")
    else:
        times = sorted(at[w[0]] for w in wins) + [t]
        gap = max(b - a for a, b in zip([0] + times, times))
        if gap > WIN_GAP:
            out.append(f"wins: {gap:.0f} seconds without a reward, the limit is {WIN_GAP}")
    loop = p.get("loop", [])
    if len(loop) != 3 or loop[0] not in ids or loop[1] not in ids or at[loop[1]] - at[loop[0]] < 45:
        out.append("loop: open one question early and answer it at least 45 seconds later")
    if p.get("recap") not in ids:
        out.append("recap: no scene tells the viewer what he can do now")
    if not p.get("setup"):
        out.append("setup: no commands")
    flat = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", page)))
    for c in p.get("setup", []):
        if page and c not in flat:
            out.append(f"this command is not on the screen: {c}")
        if readme and c not in readme:
            out.append(f"this command is not in the README: {c}")
    s = str(p.get("screens", ""))
    if s.startswith("none:"):
        if len(s) < 30:
            out.append("screens: give the reason why there are none")
    elif not s or not list((ROOT / "studio/screens" / s).glob("*.jpg")):
        out.append("screens: no pictures of the real program")
    elif page and f"screens/{s}/" not in page:
        out.append("screens: the video does not show the recorded pictures")
    return out


def flow(spec, page=""):
    """Check number 8: the complete flow as a moving map, a small map during the build, and one real run through it."""
    f, out = spec.get("practical", {}).get("flow") or {}, []
    ids, at, t = {s["id"] for s in spec["scenes"]}, {}, 0
    for s in spec["scenes"]:
        at[s["id"]] = t
        t += seconds(s)
    if f.get("map") not in ids or f.get("run") not in ids or len(set(f.get("here", [])) & ids) < 3:
        return ["flow: the map of the complete system, one run through it, and at least 3 steps with the small map are needed"]
    if at[f["map"]] > FLOW_BY:
        out.append(f"flow: the map comes after {at[f['map']]:.0f} seconds, the limit is {FLOW_BY}")
    if at[f["run"]] < t * FLOW_RUN:
        out.append("flow: the run through the map belongs into the second half, when everything is built")
    parts = dict(re.findall(r'data-scene="(\w+)">(.*?)</section>', page, re.S))
    for scene, kind in [(f["map"], "flowmap"), (f["run"], "flowrun"), *((h, "flowhere") for h in f["here"])]:
        if page and f'data-live="{kind}"' not in parts.get(scene, ""):
            out.append(f"flow: the scene {scene} has no {kind}")
    return out


def needs_flow(video):
    plan = json.loads((ROOT / "posting/plan.json").read_text(encoding="utf-8"))
    return video not in FLOW_FREE and any(v["id"] == video and v.get("finished", "9") >= FLOW_SINCE for v in plan["longs"])


def check(video):
    spec = json.loads((ROOT / f"studio/specs/{video}.json").read_text(encoding="utf-8"))
    page, project = ROOT / f"studio/templates/{video}.html", spec.get("practical", {}).get("project")
    readme = ROOT / f"projects/{project}/README.md" if project else None
    shown = page.read_text(encoding="utf-8") if page.exists() else ""
    return (flow(spec, shown) if needs_flow(video) else []) + problems(spec, shown, readme.read_text(encoding="utf-8") if readme and readme.exists() else "")


def due():
    """Videos that were finished since the rule began."""
    plan = json.loads((ROOT / "posting/plan.json").read_text(encoding="utf-8"))
    return [v["id"] for v in plan["longs"] if v.get("finished", "") >= SINCE]


if __name__ == "__main__":
    bad = 0
    for v in sys.argv[1:] or due():
        found = check(v)
        bad += bool(found)
        print(f"{v}: " + ("practical check passed" if not found else "NOT READY"))
        [print("  -", x) for x in found]
    sys.exit(bool(bad))
