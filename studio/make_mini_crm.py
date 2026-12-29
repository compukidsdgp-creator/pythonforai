#!/usr/bin/env python3
"""Builds templates/pfa_mini_crm.html. World: a small model railway. A train is an open order, a coach is a customer's card, the signal is the next step, the last station is SOLD.
Every number on the screen comes from projects/mini-crm (practice data, tests/first_try.json, tests/real_run.json)."""
import html
import json
import re
import sys
import tempfile
from pathlib import Path

from railway import COL, RAILCSS, RAILJS, coach, engine, land, rails, signal, sky, station

from screens import SCRCSS, SCRJS, Player

HERE = Path(__file__).resolve().parent
PRO = HERE.parent / "projects/mini-crm"

src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, ch, g, typed, icon = (NS[k] for k in ("CSS", "ch", "g", "typed", "icon"))
editor = lambda x, y, w, h, name, lines, size=27: NS["editor"](x, y, w, h, name, lines).replace('class="body"', f'class="body" style="font-size:{size}px;line-height:1.62"')
INTRO, V2CSS, LIVEJS, HOOK_CSS = (NS[k] for k in ("INTRO", "V2CSS", "LIVEJS", "HOOK_CSS"))
SPEC = json.loads((HERE / "specs/pfa_mini_crm.json").read_text(encoding="utf-8"))
SAY = {s["id"]: s["say"] for s in SPEC["scenes"]}
val = lambda x: x if isinstance(x, str) else next(iter(x.values()))

sys.path.insert(0, str(PRO))
import crm  # noqa: E402
import practice  # noqa: E402

DB = crm.connect(Path(tempfile.mkdtemp()) / "shop.db")
practice.fill(DB)
TODAY, NUM = crm.today(DB), crm.numbers(DB)
assert (len(TODAY), NUM["late"], sum(NUM["stages"][s][0] for s in crm.OPEN), NUM["stages"]["price"][1]) == (7, 4, 9, 3650000)
neha = next(d for d in TODAY if d["name"] == "Neha Gupta")
assert neha["value"] == 1450000 and neha["next_on"] == str(crm.in_days(-5))
TRY = json.loads((PRO / "tests/first_try.json").read_text(encoding="utf-8"))["briefs"]
POOJA = next(b for b in TRY if b["name"] == "Pooja Shaw")["raw"]["care"]
RUN = json.loads((PRO / "tests/real_run.json").read_text(encoding="utf-8"))["stories"]
HIT = sum(n in s["ai"] for s in RUN for n in s["ours"])
assert (HIT, len(RUN), sum(len(s["ours"]) for s in RUN)) == (12, 8, 16) and POOJA.startswith("Do not send photos")
sys.path.insert(0, str(PRO / "tests"))
from long_stories import STORIES  # noqa: E402

card = lambda x, y, w, h, body, a, extra="": f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" {a}>{body}</div>'
tag = lambda x, y, t, a, cls="", size=27: f'<div class="tag {cls}" style="left:{x}px;top:{y}px;font-size:{size}px" {a}>{t}</div>'
two = lambda t, p, c="", q=28: f'<h3 style="font-size:38px;{c}">{t}</h3><p style="font-size:{q}px;margin-top:8px;color:#dbe6f5">{p}</p>'
term = lambda x, y, w, h, name, lines, a, size=27: f'<div class="win term" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {a}><div class="bar"><i></i><i></i><i></i><span class="nm">{name}</span></div><div class="body" style="font-size:{size}px;line-height:1.6">{"".join(lines)}</div></div>'
tl = lambda t, a, c="": f'<span class="cl {c}" {a}>{t}</span>'
PS = '<span class="ps">$</span> '
RED, GRN, YEL = "#ff8f8f", "#58c17c", "#ffd43b"


def bubble(x, y, hindi, english, a, jarvis=False, size=54):
    return f'<div class="bub{" j" if jarvis else ""}" style="left:{x}px;top:{y}px;font-size:{size}px" {a}>{hindi}<small>{english}</small></div>'


arrow = lambda x, y, a, w=150: f'<svg style="position:absolute;left:{x}px;top:{y}px" width="{w}" height="70" viewBox="0 0 {w} 70" {a}><path d="M6 35H{w - 14}M{w - 42} 9L{w - 10} 35L{w - 42} 61" stroke="#ffd43b" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
mono = lambda t: f'<span style="font-family:JB;font-variant-ligatures:none">{html.escape(t)}</span>'
live = lambda x, y, what, body, a="": f'<div style="position:absolute;left:{x}px;top:{y}px" {a}><div data-live="{what}">{body}</div></div>'
S = []
MID = "chahiye"


def prog(on=None, done=()):
    names = ["1 Tables", "2 One rule", "3 Today", "4 One card", "5 AI points"]
    return '<div class="prog">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


at = lambda x, y, z, body, cls="", more="": f'<div class="h12 {cls}" {more} style="transform:translate3d({x}px,{y}px,{z}px)">{body}</div>'
# a small window on the model railway, for the flat scenes. The rail is 64 px above the lower edge.
scenic = lambda x, y, w, h, body, a, what="lidle", night="": f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:20px;overflow:hidden;background:{"linear-gradient(#070d24,#16305f 62%,#31598f)" if night else "linear-gradient(#5db4ee,#cfeaf8 70%)"}" {a}><div data-live="{what}" style="position:absolute;inset:0"><div style="position:absolute;left:0;right:0;bottom:0;height:96px;background:{"#24503a" if night else "#78bd7e"}"></div><div style="position:absolute;left:{w // 2}px;bottom:64px">{rails(w + 200)}</div><div style="position:absolute;left:0;bottom:64px">{body}</div></div></div>'
put = lambda x, body, cls="", more="": f'<div class="{cls}" {more} style="position:absolute;left:{x}px;top:0">{body}</div>'
ASHA = [("blue", "Asha Sen", "9000000001"), ("orange", "Asha S", "asha@example.com"), ("purple", "Asha Sen", "phone and email")]
WORLD = f'''{land()}{at(0, 111, -600, rails())}{at(0, 171, -40, rails())}{at(-1250, 164, -58, station("TALKING", 1.1))}{at(700, 164, -58, station("PRICE GIVEN", 1.1))}{at(2500, 164, -58, station("SOLD", 1.25))}
{at(1240, 168, -20, signal(1.05, "sgn sga"))}{"".join(at(0, 111, -596, coach(1, *c), "ash", f'data-i="{i}"') for i, c in enumerate(ASHA))}{at(0, 111, -596, engine(1, "green"), "ase")}
{at(0, 171, -36, coach(1, "red", "Neha Gupta", crm.rupees(neha["value"])) + '<div style="position:absolute;left:390px">' + engine(1, "red") + "</div>", "nht")}{at(0, 171, -36, coach(1, "teal", "Ravi Das", "₹9,200") + '<div style="position:absolute;left:390px">' + engine(1, "orange") + "</div>", "rvt")}'''
flag = lambda cls, t, s: f'<div class="h12 {cls}"><div class="note" style="top:-320px">{t}<small>{s}</small></div></div>'

# 1 ---- cold open
S.append(f"""<section class="scene" data-scene="hook">{RAILCSS}{V2CSS}{HOOK_CSS}
<div class="hk" data-live="lhook" style="background:#5db4ee">{sky()}<div class="st3"><div class="w3">{WORLD}{flag("fl0", "No date. No reminder.", "price given, then nothing")}{"".join(flag(f"fa{i}", "?", "") for i in range(3))}</div></div>
<div class="dayc" style="position:absolute;right:80px;top:60px;font:900 84px JB;color:#fff;text-shadow:0 4px 24px #000c">Day 1</div>
<div class="lst" style="position:absolute;right:80px;top:60px;opacity:0"><div class="ui" style="position:relative;width:680px;padding:30px 36px"><div style="font:800 40px Inter;margin-bottom:14px">To do today</div>{"".join(f'<div style="display:flex;justify-content:space-between;font:600 32px/1.7 Inter;white-space:nowrap"><span>🔴 {n}</span><span style="color:#51617a">{t}</span></div>' for n, t in (("Neha Gupta", "Ask about the advance"), ("Asha Sen", "Ask if the price is fine")))}</div></div>
<div class="hcap"><b>01</b><span></span></div>
<div class="hchips"><div class="chip y"><span class="ic">🐍</span>Python</div><div class="chip"><span class="ic">🗃️</span>SQLite, one file</div><div class="chip y"><span class="ic">0</span>Free</div></div></div></section>""")
S.append(INTRO)

P = Player("pfa_mini_crm", {k: [val(x) for x in v] for k, v in SAY.items()})
LOG = P.log
PL = LOG["places"]
mid = lambda k: [PL[k][0] + PL[k][2] / 2, PL[k][1] + PL[k][3] / 2]
prog = lambda on=None, done=(): '<div class="prog">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(["1 One card", "2 Next step", "3 Today", "4 Write it"])) + "</div>"
FULL, LEFT, RIGHT = [0, 0, 1280], [50, 95, 720], [540, 330, 700]
side = lambda y, h, t, p, a, c=YEL, q=36: card(1290, y, 560, h, f'<h3 style="font-size:46px;line-height:1.2;color:{c}">{t}</h3><p style="font-size:{min(q, 32)}px;line-height:1.3;margin-top:12px">{p}</p>', a, "padding:28px 38px")
W_ = dict(x=70, y=235, w=1170, h=700)

# 2 ---- see it work
S.append(f"""<section class="scene" data-scene="live">{SCRCSS}{ch("THE REAL PROGRAM", "See it work")}
{P.show("live", **W_, keys=[(0, None, 0, "home", FULL, None), (0, "सात काम", 0, "home", LEFT, None), (0, "नेहा", 0, "before_neha", [60, 330, 520], None), (0, "पाँच दिन", 0, "before_neha", [60, 420, 620], None), (1, "ओपन", .2, "before_neha", None, mid("open Neha Gupta")), (1, "ओपन", .9, "neha", None, None), (1, "कहानी", 0, "neha", RIGHT, None), (1, "शेरवानी", 0, "neha", [540, 420, 560], None), (2, "बाद में", 0, "neha", [540, 330, 720], None), (2, "पर क्या", 0, "neha", FULL, None)], a=g(0, .05, fx="pop"), title="localhost:8501 · invented customers")}
{side(235, 200, "7 things to do today", "4 of them are late", g(0, w="सात काम", fx="pop"))}{side(460, 200, "Neha: ₹14,500", "5 days late: ask about the advance", g(0, w="चौदह", fx="pop"), RED)}{side(685, 250, "Her whole story", "wedding on 2 March, sherwani size 40, pink pagdi", g(1, w="शादी", fx="pop"), GRN)}
{tag(90, 955, "🤖 Can we trust an AI with this?", g(2, w="पर क्या", fx="pop"), "b", 42)}</section>""")

# 3 ---- the habits
hab = lambda i, s, t, p, bad, w, w2, c: card(70 + i * 455, 440, 415, 560, f'<div style="width:86px;height:86px;border-radius:50%;background:{c};color:#10253f;font:900 50px/86px Inter;text-align:center">{i + 1}</div><h3 style="font-size:50px;margin-top:22px">{t}</h3><p style="font-size:34px;line-height:1.35;margin-top:12px;color:#dbe6f5">{p}</p><div style="position:absolute;left:30px;right:30px;bottom:34px;border-radius:14px;background:#3a1a26;color:#ffb3ad;font:600 29px/1.35 Inter;padding:20px 22px" {g(s, w=w2, fx="pop")}><b>Without it:</b> {bad}</div>', g(s, w=w, fx="pop"), "padding:36px 34px")
S.append(f"""<section class="scene" data-scene="way">{prog()}{ch("THE WORKFLOW", "Four habits, and why")}
{P.show("way", 70, 225, 1780, 190, [(0, None, 0, "home", [60, 552, 760], None), (0, "आज की लिस्ट", 0, "neha", [60, 552, 1180], None), (0, "चार आदतों", 0, "home", [60, 178, 1160], None), (2, None, 0, "home", [60, 178, 1160], None)], g(0, .05, fx="pop"), title="Neha’s order: ₹14,500, 5 days late")}
{hab(0, 1, "One card", "one person, one story", "you ask everything again", "पहली", "पूरी बात", "#7ee7ff")}{hab(1, 1, "Next step", "each open order has a day", "nobody asks again", "दूसरी", "याद कौन", GRN)}{hab(2, 2, "Today", "only the work of this day", "a long list that nobody reads", "तीसरी", "आज का काम", YEL)}{hab(3, 2, "Write it", "right after the talk", "half is forgotten tomorrow", "चौथी", "कल तक", "#ff9ec4")}</section>""")

# 4 ---- install
cmd = lambda x, y, w, n, c, t, a, size=36: f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px" {a}><div style="position:absolute;left:-14px;top:-22px;width:74px;height:74px;border-radius:50%;background:{YEL};color:#10253f;font:900 42px/74px Inter;text-align:center;z-index:9">{n}</div><div class="win term" style="position:relative;left:0;top:0;width:{w}px;height:112px"><div class="body" style="font-size:{size}px;line-height:1.5;padding:28px 12px 0 84px;white-space:nowrap">{PS}{c}</div></div><div style="font:600 31px Inter;color:#cfe0f5;margin:8px 0 0 24px">{t}</div></div>'
S.append(f"""<section class="scene" data-scene="install">{ch("SET IT UP", "Three commands, and it runs")}
{card(70, 240, 560, 190, two("🐍 Python 3.11 or newer", "python.org · free", "font-size:40px", 34), g(0, w="पाइथन", fx="pop"), "padding:46px 40px")}
<div class="gh" style="left:660px;top:240px;width:1190px;height:190px" {g(0, w="गिटहब", fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} pythonforai / projects / <b>mini-crm</b></div><div style="display:flex;gap:30px;align-items:center;padding:24px 30px;font:700 33px Inter;color:#e6edf3"><span style="background:#238636;border-radius:10px;padding:12px 24px">Code ▾ Download ZIP</span><span {g(0, w="ज़िप", fx="pop")}>→ unzip → <b style="color:{YEL}">projects / mini-crm</b> → terminal</span></div></div>
{tag(660, 455, "terminal = the window where you write commands", g(0, w="यानी वो", fx="pop", until=1), "b", 36)}{tag(1154, 890, "🧠 It stays on your own computer", g(2, w="वो आपके", fx="pop"), "b", 36)}
{cmd(84, 490, 1010, 1, "pip install -r requirements.txt", "libraries = ready-made code", g(1, w="पहली", fx="pop"))}{cmd(84, 680, 1010, 2, "python practice.py", "18 invented enquiries", g(1, w="दूसरी", fx="pop"))}{cmd(84, 870, 1010, 3, "streamlit run desk.py --server.address localhost", "the page opens", g(1, w="तीसरी", fx="pop"), 30)}
{P.show("install", 1140, 470, 710, 440, [(1, "तीसरी", 0, "home", FULL, None)], g(1, w="यही पेज", fx="pop", until=2), title="localhost:8501")}
{card(1140, 470, 710, 180, two("🦙 Ollama", "ollama.com · free, for the AI button", "font-size:44px", 32), g(2, w="ओलामा", fx="pop"), "padding:38px 42px")}{cmd(1154, 700, 696, 4, "ollama pull qwen3.5:4b", "a new terminal · the AI model, 3.3 GB", g(2, w="चौथी", fx="pop"))}</section>""")

# 5 ---- the rule
S.append(f"""<section class="scene" data-scene="rule">{prog(2, (1,))}{ch("THE RULE", "No open order without a next step")}
{P.show("rule", **W_, keys=[(0, None, 0, "neha_form", [540, max(0, PL["said"][1] - 120), 700], None)] + P.typing(0, "पाँच हज़ार", 0, "neha_s", .16) + [(0, "सेव", -.3, "neha_nostep", [540, 300, 700], mid("save")), (0, "पर पेज", 0, "neha_refused", [540, 0, 700], None), (1, None, .2, "neha_refused", [540, max(0, PL["refused"][1] - 230), 640], None), (1, "यही पूरे", 0, "neha_refused", FULL, None)] + P.typing(2, "अगला क़दम", .2, "neha_t", .18) + [(2, "अब सेव", -.4, "neha_ready", None, mid("save2")), (2, "अब सेव", .4, "neha_saved", LEFT, None), (2, "दो दिन", 0, "neha_saved", FULL, None), (3, None, .3, "neha_saved", FULL, None)], a=g(0, .05, fx="pop"), title="localhost:8501")}
{side(235, 210, "✗ Not saved", "“What is the next step, and on which day?”", g(0, w="मना कर", fx="pop"), RED, 34)}{side(470, 210, "✓ Saved", "to do today: 7 → 6. She comes back in 2 days", g(2, w="सेव हो", fx="pop"), GRN, 34)}
{editor(1290, 705, 560, 230, "crm.py", [("CHECK (stage IN ('won','lost')", g(3, w="डेटाबेस")), ("  OR (next_step is there", g(3, w="डेटाबेस", d=.4)), ("      AND next_on is there))", g(3, w="डेटाबेस", d=.8))], 26)}
{tag(90, 955, "🗄️ The database refuses it too", g(3, w="वो खुला", fx="pop"), "b", 38)}{tag(700, 955, "database = the file shop.db", g(3, w="वो फ़ाइल", fx="pop"), "", 38)}</section>""")

# 6 ---- people
S.append(f"""<section class="scene" data-scene="people">{prog(1, (2,))}{ch("ONE CARD", "Three cards, one person")}
{P.show("people", **W_, keys=[(0, None, 0, "same", FULL, None), (0, "आशा", 0, "same", [60, 350, 560], None), (0, "एक बार ईमेल", 0, "same", [60, 350, 760], None), (1, "दो बार", .2, "same", None, mid("join")), (1, "दो बार", .9, "same_1", None, mid("join")), (1, "वन पर्सन", .6, "same_2", None, None), (1, "कहानी", 0, "asha_story", [540, 60, 720], None), (2, None, 0, "family", [60, 330, 560], None), (2, "पति", 0, "family", None, mid("two people")), (2, "पति", .8, "family_done", None, None)], a=g(0, .05, fx="pop"), title="localhost:8501")}
{side(235, 220, "Asha · Asha · Asha", "phone only · email only · both", g(0, w="तीन अलग", fx="pop"))}{side(480, 220, "Join = only a link", "nothing is copied, nothing is deleted. Separate takes it back", g(1, w="सेपरेट", fx="pop"), GRN, 33)}{side(725, 210, "Sunita and Rakesh", "one phone, two people", g(2, w="सुनीता", fx="pop"), RED)}{tag(90, 955, "🙋 The computer asks. A person decides", g(2, w="इंसान", fx="pop"), "b", 38)}</section>""")

# 7 ---- the AI
S.append(f"""<section class="scene" data-scene="brief">{prog(None, (1, 2, 3, 4))}{ch("A REAL MISTAKE", "Can we trust the AI?")}
{card(70, 240, 860, 210, '<p style="margin:0;font:700 30px Inter;color:#9fb3cf">The plan in our test, 29 December</p><h3 style="font-size:50px;margin-top:14px">22 Dec: Send photos</h3>', g(0, w="बाईस", fx="pop", until=1), "padding:44px 48px")}{card(990, 240, 860, 210, f'<p style="margin:0;font:700 30px Inter;color:#9fb3cf">The AI wrote</p><h3 style="font-size:40px;margin-top:14px;color:{RED};line-height:1.25">“Do not send photos until after 2026-12-22”</h3>', g(0, w="ए-आई ने लिखा", fx="pop", until=1), "padding:40px 48px")}{tag(590, 500, "✗ The opposite!", g(0, w="उल्टा", fx="pop", until=1), "", 60)}
{P.show("brief", 70, 235, 1170, 700, [(1, None, 0, "asha", FULL, None), (1, None, .3, "ai_reading", [540, 330, 640], None), (1, None, .4, "ai_reading", None, mid("ai")), (1, "तीन नोट", 0, "ai_notes", [540, 520, 600], None), (2, None, .3, "ai_notes", [540, 380, 700], None), (2, "पूरी कहानी", 0, "asha_story", [540, 330, 700], None)], g(1, .05, fx="pop"), title="localhost:8501")}
{side(235, 220, "Now it only points", "the words stay your own", g(1, w="शब्द", fx="pop"), GRN)}{card(1290, 480, 560, 250, f'<div style="font:900 104px/1 Inter Display,Inter;color:{YEL}">12 / 16</div><p style="font-size:31px;margin-top:14px">important notes found,<br>in 8 invented stories</p>', g(2, w="बारह", fx="pop"), "padding:32px 42px")}{side(755, 180, "4 were missed", "so the whole story stays below", g(2, w="छूट", fx="pop"), RED, 32)}{tag(90, 955, "Help: yes. Blind trust: no", g(2, w="भरोसा", fx="pop"), "b", 40)}</section>""")

# 8 ---- client
S.append(f"""<section class="scene" data-scene="client">{ch("MAKE IT YOUR OWN", "A new client: a coaching centre")}
{card(1290, 235, 560, 150, '<h3 style="font-size:36px;line-height:1.3">📁 a clean copy of the folder for each client</h3>', g(0, w="फ़ोल्डर", fx="pop"), "padding:28px 40px")}
{editor(1290, 410, 560, 210, "client.toml", [('shop = "Demo Coaching"', g(0, w="नाम बदलिए")), ('kind = "coaching centre"', g(0, w="नाम बदलिए", d=.3))], 31)}
{P.show("client", **W_, keys=[(0, None, 0, "coach_a", FULL, None), (0, "नाम बदलिए", 0, "coach_a", [60, 70, 640], None), (1, None, .2, "coach_a", [60, 330, 560], None)] + P.typing(1, "पहला नाम", 0, "coach_n", .2) + [(1, "रिया", 0, "coach_w06", [60, 200, 560], None), (1, "कल उसे", 0, "coach_ready", [60, 280, 560], None), (2, None, 0, "coach_done", FULL, None)], a=g(0, .05, fx="pop"), title="localhost:8501")}
{tag(90, 955, "🔒 Two clients, two folders", g(0, w="ताकि", fx="pop"), "b", 38)}{tag(660, 955, "Where you talk to people again", g(2, w="जहाँ ग्राहक", fx="pop"), "", 36)}
{"".join(f'<div style="position:absolute;left:1290px;top:{650 + i * 98}px;width:560px;height:84px;border-radius:16px;background:#192c4b;box-shadow:inset 0 0 0 3px {YEL};font:800 36px/84px Inter;padding-left:36px;box-sizing:border-box" {g(2, w=w, fx="pop")}>{t}</div>' for i, (t, w) in enumerate((("🧵 a tailor", "दर्ज़ी"), ("💇 a salon", "सलून"), ("🔧 a repair shop", "मरम्मत"))))}</section>""")

# 9 ---- demo
S.append(f"""<section class="scene" data-scene="show">{ch("FOR FREELANCERS", "A demo in five minutes")}
{P.show("show", **W_, keys=[(0, None, 0, "demo_form", FULL, None), (0, "नाम बदल", 0, "demo_form", [60, 60, 560], None), (1, "तारीख़", 0, "demo_form", [60, 200, 520], None), (2, None, 0, "demo_1", LEFT, None), (2, "तीन काम", 0, "demo_2", None, None), (2, "आज की", .2, "demo_3", None, None)], a=g(0, .05, fx="pop"), title="Demo Darzi · an empty copy")}
{side(235, 190, "1 · Three open orders", "of the client himself", g(0, w="तीन ऑर्डर", fx="pop"), YEL, 33)}{side(445, 190, "🔒 Changed names", "made-up email, no real number", g(0, w="नक़ली", fx="pop"), RED, 33)}{side(655, 190, "2 · Next step, today", "for each of the three", g(1, w="अगला क़दम", fx="pop"), YEL, 33)}{side(865, 150, "3 · Ask him:", "how many were lost last month?", g(2, w="पिछले", fx="pop"), GRN, 30)}</section>""")

# 10 ---- agree
need = lambda i, e, t, w: f'<div style="position:absolute;left:{70 + i * 600}px;top:240px;width:580px;height:210px;border-radius:20px;background:#192c4b;padding:34px 38px;box-sizing:border-box;display:flex;gap:28px;align-items:center" {g(0, w=w, fx="pop")}><div style="font-size:84px;line-height:1">{e}</div><div style="font:800 37px/1.25 Inter">{t}</div></div>'
S.append(f"""<section class="scene" data-scene="agree">{ch("BE HONEST", "What it does not do yet")}
{tag(70, 520, "✅ A good start: one computer, one person", g(0, w="अच्छी", fx="pop", until=1), "b", 46)}{tag(70, 880, "💾 The copy button is on the page", g(1, w="बटन पेज", fx="pop", until=2), "b", 42)}
{need(0, "🔕", "no reminder: open the page every morning", "मैसेज")}{need(1, "🔐", "no login: one computer, one person", "लॉगिन")}{need(2, "🗑️", "no delete button for a customer", "मिटाने")}
<div style="position:absolute;left:70px;top:490px;width:1780px;height:345px;border-radius:14px;background:repeating-linear-gradient(#fdf8ea 0 82px,#d9e4f2 82px 85px);color:#33230f;padding:8px 50px;box-sizing:border-box;font:800 42px/85px Inter" {g(1, .1, fx="pop")}><div style="font-size:36px;color:#8a6a3a">Agree on this in writing, before you start</div><div {g(1, w="किस कंप्यूटर", fx="pop")}>☐ On which computer does it run?</div><div {g(1, w="कॉपी रोज़", fx="pop")}>☐ Who makes the daily copy, also on a second disk?</div><div {g(1, w="जानकारी", fx="pop")}>☐ Who may see the customers' data?</div></div>
{tag(70, 880, "✍️ Write only what the work needs", g(2, w="उतना ही", fx="pop"), "b", 42)}{tag(900, 880, "⛔ No illness, no religion, no family matters", g(2, w="बीमारी", fx="pop"), "", 42)}</section>""")

# 11 ---- cinematic
S.append(f"""<section class="scene" data-scene="demo">{V2CSS}{prog(None, (1, 2, 3, 4, 5))}{ch("ONE DAY", "On the railway")}
<div class="cine" data-live="lcine" style="background:#5db4ee">{sky()}<div class="st3"><div class="w3">{WORLD}{flag("fd0", "Ask about the advance", "today")}{flag("fd1", "Show the sample", "today")}</div></div><div class="capt" style="z-index:32"><b>01</b><span></span></div></div></section>""")


# 12 ---- what you can do now
S.append(f"""<section class="scene" data-scene="recap">{prog(None, (1, 2, 3, 4))}{ch("WHAT YOU HAVE LEARNT", "You can do this now")}
{P.show("recap", 70, 235, 870, 560, [(0, None, 0, "home", [50, 95, 760], None), (0, "अगला क़दम", 0, "neha_ready", [540, 0, 700], None), (0, "आज की", 0, "neha_saved", [50, 95, 640], None), (0, "और आपके", 0, "neha_saved", FULL, None)], g(0, .05, fx="pop"), title="Mini CRM")}
{"".join(f'<div style="position:absolute;left:{990 + (i % 2) * 440}px;top:{235 + (i // 2) * 290}px;width:420px;height:270px;border-radius:20px;background:#192c4b;padding:36px;box-sizing:border-box" {g(0, w=w, fx="pop")}><div style="font:900 60px Inter;color:{YEL}">{i + 1}</div><div style="font:800 42px Inter;margin-top:20px">{t}</div></div>' for i, (t, w) in enumerate((("One card", "एक कार्ड"), ("A next step", "अगला क़दम"), ("Today’s list", "आज की"), ("Write it down", "लिख लेना"))))}
{tag(70, 860, "🔎 Show a shop where its orders get lost", g(1, w="कहाँ खोते", fx="pop"), "", 46)}{tag(1130, 860, "and how to stop it", g(1, w="रोका", fx="pop"), "b", 46)}{tag(70, 955, "💻 And a program that remembers it for you", g(0, w="याद रखता", fx="pop"), "b", 40)}</section>""")

# 16 ---- repo
S.append(f"""<section class="scene" data-scene="repo">{ch("FREE CODE", "Take it from GitHub")}
{term(70, 250, 1060, 400, "projects/mini-crm", [tl(PS + "pip install -r requirements.txt", g(0, w="कोड")), tl(PS + "python practice.py", g(0, w="नमूना")), tl("18 invented enquiries are in shop.db.", g(0, w="नमूना", d=.4)), tl(PS + "streamlit run desk.py --server.address localhost", g(0, w="गिटहब"))], g(0, .1, fx="pop"), 33)}
{card(1180, 250, 670, 400, f'<div style="font:900 130px/1 Inter Display,Inter;color:{GRN}">58</div><p style="font-size:36px;margin-top:18px">tests, all green</p><p style="font-size:36px;margin-top:10px">on Linux and Windows</p>', g(0, w="टेस्ट", fx="pop"), "padding:62px 56px")}
{card(70, 700, 860, 280, f'<h3 style="font-size:46px">Lead form (part 1)</h3><p style="font:700 44px JB;margin-top:26px;color:{YEL}">shop.db</p><p style="font-size:34px;margin-top:14px;color:#dbe6f5">one file, set with SHOP_DB</p>', g(1, w="पहला", fx="pop"), "padding:44px 50px")}{arrow(955, 805, g(1, w="फ़ॉर्म", fx="pop"), 170)}{card(1150, 700, 700, 280, two("Mini CRM (part 2)", "opens the same file: new enquiries appear here", f"font-size:46px;color:{GRN}", 36), g(1, w="सीधे", fx="pop"), "padding:58px 50px")}{tag(1430, 150, "📖 How: see README.md", g(1, w="तरीक़ा", fx="pop"), "", 34)}</section>""")

# 17 ---- challenge
S.append(f"""<section class="scene" data-scene="challenge">{ch("YOUR TURN", "Ten open orders")}
<div style="position:absolute;left:70px;top:250px;width:1130px;height:760px;border-radius:14px;background:repeating-linear-gradient(#fdf8ea 0 66px,#cfdbe8 66px 69px);box-shadow:0 24px 60px #0006;color:#22304a;font:600 36px/69px Inter;padding:0 50px;box-sizing:border-box" {g(0, .1, fx="pop")}><div style="display:grid;grid-template-columns:70px 1fr 1fr 210px;font-weight:800;color:#0b7285" ><span></span><span>Order</span><span {g(0, w="क़दम", fx="pop")}>Next step</span><span {g(0, w="क़दम", fx="pop")}>Day</span></div>{"".join(f'<div style="display:grid;grid-template-columns:70px 1fr 1fr 210px"><b>{i + 1}</b><span style="letter-spacing:3px;color:#8fa0b5" {g(0, w="दस", d=round(i * .08, 2))}>· · · · · · · ·</span><span style="color:#1f8a4c" {g(0, w="क़दम", d=round(.3 + i * .08, 2))}>{s}</span><b style="color:#b3261e" {g(1, w="तारीख़", d=round(i * .06, 2))}>{"?" if i in (1, 3, 4, 7) else "✓"}</b></div>' for i, s in enumerate(("Call", "Send photos", "Ask", "Call", "Make a bill", "Ask", "Send photos", "Call", "Visit", "Ask")))}</div>
{card(1260, 250, 590, 300, two("Ask the owner first", "and change the names: Customer 1, Customer 2", f"font-size:46px;color:{YEL}", 38), g(0, w="इजाज़त", fx="pop"), "padding:84px 50px")}{card(1260, 590, 590, 420, f'<div style="font:900 170px/1 Inter Display,Inter;color:{RED}">?</div><p style="font-size:40px;line-height:1.35;margin-top:20px">orders had no day.<br>Write the number below.</p>', g(1, w="कितने", fx="pop"), "padding:50px 56px")}</section>""")
S.append(f"""<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:280px;width:1660px;font-size:80px" {g(0, w="ग्राहक")}>“Before the talk ends,</div><div class="quote" style="left:130px;top:430px;width:1660px;color:#ffd43b;font-size:80px" {g(0, w="अगली तारीख़")}>fix the next day.”</div>
{card(130, 770, 1000, 150, '<p style="margin:0">Ideas for later</p><h3>One prompt, three AIs</h3>', g(1, .1, fx="pop"), "padding:22px 30px")}<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div><div style="position:absolute;left:760px;top:812px;font-size:52px;letter-spacing:14px" {g(1, w="प्रॉम्प्ट", fx="pop")}>🚕🚙🚗</div></section>""")

JS = SCRJS + "(function(){" + RAILJS + r"""
const cl=(x)=>Math.max(0,Math.min(1,x)),eo=(x)=>1-Math.pow(1-cl(x),3),io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},sm=(a,b,x)=>cl((x-a)/(b-a));
const back=(x)=>{x=cl(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const cam=(K,t)=>{let c=K[0][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];c={};for(const k in A)c[k]=A[k]+(B[k]-A[k])*u;}if(t>=K[K.length-1][0])c=K[K.length-1][1];return c;};
const place=(w,c,t)=>{const q=Math.sin(t*.7)*.5;w.style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+q*.3}deg) rotateY(${c.yaw+q}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;};
const cap=(e,list,at,t,on)=>{let i=0;at.forEach((x,k)=>{if(t>=x)i=k});e.querySelector('b').textContent='0'+(i+1);e.querySelector('span').textContent=list[i];const q=t-at[i];e.style.opacity=on*cl(q/.35);e.style.transform=`translateX(${(1-eo(q/.5))*-30}px)`;};
const V=(x,y,z,d,yaw,pitch)=>({x,y,z,d,yaw,pitch});
const path=(K,t)=>{let x=K[0][1];for(let i=0;i<K.length-1;i++){if(t>=K[i][0])x=K[i][1]+(K[i+1][1]-K[i][1])*io((t-K[i][0])/(K[i+1][0]-K[i][0]));}return x;};
const spd=(K,t)=>Math.min(1,Math.abs(path(K,t+.05)-path(K,t-.05))/12);
const pin=(e,x,y,z,on,off,t)=>{const v=back(sm(on,on+.4,t));e.style.transform=`translate3d(${x}px,${y}px,${z}px)`;e.style.opacity=sm(on,on+.15,t)*(1-sm(off,off+.25,t));e.firstElementChild.style.transform=`translate(-50%,0) scale(${.7+.3*v})`;};
// N, R = where Neha's and Ravi's trains are; A = the three coaches of Asha; go = the signal; night 0..1
function world(el,t,N,R,A,go,night){
 el.querySelector('.ngt').style.opacity=night;el.querySelectorAll('.cld').forEach((c,i)=>{c.style.left=((+c.dataset.x+t*(9+i*3))%2100)-150+'px';});
 [['.nht',N],['.rvt',R]].forEach(([s,K])=>{const e=el.querySelector(s),x=path(K,t);e.style.transform=`translate3d(${x}px,171px,-36px)`;roll(e,x);smoke(e,t,spd(K,t));});
 el.querySelectorAll('.ash').forEach((e,i)=>{const x=path(A[i],t);e.style.transform=`translate3d(${x}px,111px,-596px)`;roll(e,x);});
 const e=el.querySelector('.ase'),x=path(A[3],t);e.style.transform=`translate3d(${x}px,111px,-596px)`;roll(e,x);smoke(e,t,spd(A[3],t));lamp(el.querySelector('.sga'),go);}
const pop=(x,on,off,t)=>{const v=back(sm(on,on+.45,t));x.style.opacity=sm(on,on+.15,t)*(1-sm(off,off+.25,t));x.style.transform=`scale(${.7+.3*v})`;x.style.transformOrigin='100% 0';};
window.LIVE.lidle=function(el,t){smoke(el,t,0);el.querySelectorAll('.sgn').forEach(s=>lamp(s,0));};
window.LIVE.ljoin=function(el,t,s){const a=s.steps[0]+s.lens[0]*.72,u=io(sm(a,a+1.1,t)),z=s.steps[2]+s.lens[2]*.28,v=io(sm(z,z+1,t)),k=u*(1-v);el.querySelectorAll('.jc').forEach((e,i)=>{const x=890+(i-1)*(590-(590-368)*k);e.style.transform=`translateX(${x}px)`;roll(e,x);});};
window.LIVE.lhook=function(el,t,s){
 const st=s.steps,L=s.lens,q=(x)=>el.querySelector(x),a=st[0],b=st[1],c=st[2],E=1e3,D=a+L[0];
 const d=cl((t-a-.3)/(L[0]*.94)),n=Math.min(5,1+Math.floor(d*5)),nt=t<b?Math.pow(Math.max(0,-Math.cos(d*5*2*Math.PI)),1.2)*.92:0;
 const j=c+L[2]*.36,go=c+L[2]*.56,N=[[0,700],[go+.2,700],[go+4,2320]],R=[[0,-2600],[go,-2600],[c+L[2]+1,-900]];
 const A=[[[0,-790],[j-1,-790],[j+.5,-640]],[[0,-250],[j-1,-250],[j+.5,-250]],[[0,290],[j-1,290],[j+.5,140]],[[0,1300],[j-1,1300],[j+.5,530]]].map(k=>[...k,[go+.6,k[2][1]],[go+6,k[2][1]+1500]]);
 world(el,t,N,R,A,sm(go-.1,go+.1,t),nt);
 const dc=q('.dayc');dc.textContent='Day '+n;dc.style.opacity=sm(a+.2,a+.5,t)*(1-sm(b-.1,b+.2,t));
 pin(q('.fl0'),700,171,-30,a+L[0]*.5,b+.1,t);
 [0,1,2].forEach(i=>{pin(q('.fa'+i),path(A[i],t),150,-590,b+.7+i*.45,j-.6,t);});
 pop(q('.lst'),c+L[2]*.62,E,t);
 place(q('.w3'),cam([[0,V(1150,-60,-40,330,-14,-3)],[a+L[0]*.5,V(980,-70,-40,30,6,-2)],[b-.2,V(960,-60,-40,-40,9,-2)],[b+1.4,V(-250,-20,-560,120,-7,-2)],[c-.1,V(-240,-20,-560,20,6,-1)],[j+.7,V(-120,-20,-560,60,-4,-2)],[go,V(900,-80,-100,330,-9,-3)],[go+2,V(1500,-190,-200,640,-4,-4)],[s.dur+1,V(1560,-215,-200,900,3,-4)]],t),t);
 cap(q('.hcap'),['A forgotten order','One customer, three cards','One card, one story','Every order has a next step'],[.3,b+.1,j-.4,go],t,1-sm(c+L[2]*.74,c+L[2]*.78,t));
 el.querySelectorAll('.hchips .chip').forEach((x,i)=>{const at=c+L[2]*[.77,.83,.9][i],v=back(sm(at,at+.4,t));x.style.opacity=sm(at,at+.2,t);x.style.transform=`translateY(${(1-v)*40}px)`;});
};
window.LIVE.lcine=function(el,t,s){
 const st=s.steps,on=sm(.05,.7,t),q=(x)=>el.querySelector(x),a=st[1],b=st[2],c=st[3],d=st[4];el.style.opacity=on;
 const N=[[0,120],[a-.1,680],[c+.5,700],[d+.3,1500],[d+2.2,2350]],R=[[0,-2300],[a+.6,-1450],[b+.4,-1420],[b+1.4,-2300],[c+.3,-2300],[s.dur+2,-300]];
 const A=[[[0,-950],[b+.2,-950],[b+1.2,-640]],[[0,-250],[b+.2,-250],[b+1.2,-250]],[[0,450],[b+.2,450],[b+1.2,140]],[[0,1200],[b+.2,1200],[b+1.3,530]]].map(k=>[...k,[c+.2,k[2][1]],[c+4,k[2][1]+700]]);
 world(el,t,N,R,A,sm(c+.35,c+.5,t),0);
 pin(q('.fd0'),path(N,t)+60,171,-30,a+.1,b,t);pin(q('.fd1'),path(R,t)+200,171,-30,a+.6,b,t);
 place(q('.w3'),cam([[0,V(-300,-160,-200,820,14,-6)],[a-.2,V(-200,-130,-200,760,8,-4)],[a+1.2,V(-150,-110,-40,900,-4,-3)],[b-.1,V(-160,-90,-60,820,-6,-3)],[b+.6,V(-250,-20,-560,120,-10,-2)],[c-.2,V(-150,-20,-560,20,4,-1)],[c+.5,V(1150,-90,-40,60,16,-3)],[d-.1,V(1240,-90,-40,120,10,-3)],[d+1.3,V(2300,-60,-40,300,-12,-3)],[s.dur+.5,V(2360,-70,-40,240,-8,-2)]],t),t);
 cap(q('.capt'),['Morning on the railway','A next step on every train','Three coaches, one story','Green for the forgotten one','Last station: sold'],[.3,a,b,c,d+.2],t,on);
};})();
"""

for part_ in S:                                                            # every cue word must really be spoken in its line
    k = re.search(r'data-scene="(\w+)"', part_)[1]
    for t in re.findall(r"<[^>]*data-s=[^>]*>", part_):
        s, w = re.search(r'data-s="(\d+)"', t)[1], re.search(r'data-w="([^"]+)"', t)
        if k != "intro" and (int(s) >= len(SAY[k]) or (w and w[1] not in val(SAY[k][int(s)]))): raise SystemExit(f"{k} line {s}: '{w and w[1]}' is not spoken")
page = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}.brand{{z-index:40}}.ed .body,.term .body,.win,.card h3{{font-variant-ligatures:none;font-feature-settings:"calt" 0,"liga" 0}}.grid{{position:absolute;border-radius:14px;overflow:hidden;background:#10231c;box-shadow:0 24px 60px #0006;color:#eef7f1;font-family:Inter;font-weight:600}}.grid span{{min-width:0;overflow:hidden;display:flex;align-items:center;padding:0 16px;border-right:1px solid #2f5a47;border-top:1px solid #2f5a47;white-space:nowrap}}.grid .rn{{justify-content:center;padding:0;background:#214a36;color:#cfe8da;font-weight:700}}.bub.j{{background:#10253f}}.hcap,.capt{{background:#0b1a2dd9;border-radius:16px;padding:14px 24px!important}}.ed .body,.term .body{{font-family:JB,'Noto Sans Devanagari'}}</style></head><body><div class="bgfx"></div>
<div class="brand"><img src="../../assets/brand/logo_v2.png" style="height:56px">Python for <i>AI</i></div>
{"".join(S)}<script>{LIVEJS}{JS}</script></body></html>'''
(HERE / "templates" / "pfa_mini_crm.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S))
