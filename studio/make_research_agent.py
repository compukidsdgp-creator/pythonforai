#!/usr/bin/env python3
"""Builds templates/pfa_research_agent.html: a research agent with proof for every sentence. World: a coral reef. It opens in the eye of an octopus, and later we look out of the round window of a small submarine.
Every step, quote and report on the screen comes from projects/research-agent/tests/real_run.json, the real run of 29 December 2026."""
import html
import json
import re
from pathlib import Path

from sea import SEAJS, bubbles, coral, octo, sub, weed

HERE = Path(__file__).resolve().parent
src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, ch, g, typed, icon = (NS[k] for k in ("CSS", "ch", "g", "typed", "icon"))
editor = lambda x, y, w, h, name, lines, size=27: NS["editor"](x, y, w, h, name, lines).replace('class="body"', f'class="body" style="font-size:{size}px;line-height:1.62"')
INTRO, V2CSS, LIVEJS, HOOK_CSS, grain = (NS[k] for k in ("INTRO", "V2CSS", "LIVEJS", "HOOK_CSS", "grain_dots"))
SPEC = json.loads((HERE / "specs/pfa_research_agent.json").read_text(encoding="utf-8"))
SAY = {s["id"]: s["say"] for s in SPEC["scenes"]}
val = lambda x: x if isinstance(x, str) else next(iter(x.values()))
RUN = json.loads((HERE.parent / "projects/research-agent/tests/real_run.json").read_text(encoding="utf-8"))
OCT, CAT, YAWN = RUN
Q = [n["quote"] for n in OCT["notes"]]

card = lambda x, y, w, h, body, a, extra="": f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" {a}>{body}</div>'
tag = lambda x, y, t, a, cls="", size=27: f'<div class="tag {cls}" style="left:{x}px;top:{y}px;font-size:{size}px" {a}>{t}</div>'
two = lambda t, p, c="", q=28: f'<h3 style="font-size:38px;{c}">{t}</h3><p style="font-size:{q}px;margin-top:8px;color:#dbe6f5">{p}</p>'
win = lambda x, y, w, h, name, inner, a, extra="": f'<div class="win" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" {a}><div class="bar"><i></i><i></i><i></i><span class="nm">{name}</span></div>{inner}</div>'
term = lambda x, y, w, h, name, lines, a, size=27: f'<div class="win term" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {a}><div class="bar"><i></i><i></i><i></i><span class="nm">{name}</span></div><div class="body" style="font-size:{size}px;line-height:1.6">{"".join(lines)}</div></div>'
tl = lambda t, a, c="": f'<span class="cl {c}" {a}>{t}</span>'
PS = '<span class="ps">$</span> '




XCSS = """<style>
.n8{position:absolute;transform-style:preserve-3d;font-family:Inter}
.pn8{position:absolute;left:-460px;top:-265px;width:920px;height:530px;border-radius:32px;background:linear-gradient(160deg,#f7fbff,#d9e9f5);color:#10253f;padding:40px 48px;box-shadow:0 0 0 5px #ffffff55,0 50px 120px #0009;overflow:hidden}.pn8 h4{font:900 54px 'Inter Display',Inter;letter-spacing:-1.5px;margin-bottom:24px}.pn8 p{font:600 38px/1.45 Inter}
.li8{display:flex;gap:20px;align-items:center;font:700 36px/1.25 Inter;padding:16px 22px;border-radius:16px;background:#fff;margin-bottom:14px;box-shadow:0 0 0 2px #b9cfe2}
.nr8{flex:none;min-width:58px;height:50px;border-radius:12px;background:#10253f;color:#ffd43b;font:800 27px/50px JB;text-align:center;padding:0 8px}
.wk8{position:absolute;border-radius:22px;background:#fff;color:#16243a;box-shadow:0 26px 70px #0008}
.doc8{font:600 33px/1.5 Inter;color:#1c2a40}.doc8 b{color:#1f5fd0;font-weight:800}
.hcap,.capt{background:#071527d9;border-radius:14px;padding:9px 20px 9px 12px;margin-left:-12px}
</style>"""
S = []


def prog(on=None, done=()):
    names = ["1 Tools", "2 Loop", "3 Real run", "4 Proof"]
    return '<div class="prog">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


num = lambda n: f'<span class="nr8">{n}</span>'
white = lambda x, y, w, h, body, a, extra="": f'<div class="wk8" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" {a}>{body}</div>'
rock = lambda c, w=10400: f'<svg width="{w}" height="1500" viewBox="0 0 5200 1500" preserveAspectRatio="none" style="position:absolute;left:{1100 - w // 2}px;top:0"><path d="M0 170Q420 20 860 130T1700 60 2500 150 3300 40 4200 140 5200 80V1500H0z" fill="{c}"/></svg>'
at3 = lambda x, y, z, body: f'<div class="n8" style="transform:translate3d({x}px,{y}px,{z}px)">{body}</div>'
RAYS = "".join(f'<div style="position:absolute;left:{x}px;top:-300px;width:{w}px;height:1500px;background:linear-gradient(#cdf4ff2e,#cdf4ff00);transform:rotate({r}deg);transform-origin:50% 0"></div>' for x, w, r in ((180, 130, 16), (520, 70, 11), (900, 190, 4), (1300, 90, -5), (1580, 150, -13)))
REEF = (at3(0, 330, -1500, rock("#0b4a63")) + "".join(at3(x, 420, z, coral(c, k, s)) for x, z, c, k, s in ((-1500, -1100, "#2f6f86", 1.7, 2), (1350, -1200, "#2f6f86", 1.9, 5), (-760, -520, "#c94f45", 1.7, 1), (-330, -420, "#e4705a", 1.5, 3), (420, -430, "#d85c4e", 1.7, 4), (860, -560, "#ee8a5c", 1.8, 7), (1560, -420, "#c94f45", 1.6, 6)))
        + at3(0, 380, -330, rock("#14566a")) + "".join(at3(x, 520, z, weed("#2c8f5f", 760, k, i)) for i, (x, z, k) in enumerate(((1780, -250, 1.2), (1950, -120, 1.4), (2130, -300, 1.1), (2320, -200, 1.3), (-1900, -200, 1.3), (-2080, -90, 1.1)))))

# 1 ---- cold open
S.append(f"""<section class="scene" data-scene="hook">{XCSS}{V2CSS}{HOOK_CSS}
<div class="hk" data-live="chook"><div style="position:absolute;inset:0;background:radial-gradient(1500px 900px at 55% 0,#39b3cf,#0f6f94 45%,#063450 80%)"></div>{RAYS}
<div class="st3"><div class="w3">{REEF}
<div class="n8 oc8">{octo("", 1)}</div>
<div class="n8 sb8"><div class="beam8" style="position:absolute;left:-1500px;top:-250px;width:1260px;height:520px;background:linear-gradient(270deg,#fff6c8aa,#fff6c800);clip-path:polygon(100% 47%,100% 53%,0 100%,0 0)"></div>{sub(1)}</div>
{"".join(f'<div class="n8 kd8" data-i="{i}"><div style="position:absolute;left:-190px;top:-70px;width:380px;height:140px;border-radius:26px;background:#fff;color:#10253f;font:800 50px/140px Inter;text-align:center;box-shadow:0 26px 60px #0008">{t}</div></div>' for i, t in enumerate(("🔍 Search", "📖 Read", "✓ Proof")))}
{bubbles(46)}</div></div><div class="vig"></div><div class="hcap"><b>01</b><span></span></div>
<div class="hchips"><div class="chip y"><span class="ic">🐍</span>Python</div><div class="chip"><span class="ic">0</span>Free, no API key</div><div class="chip y"><span class="ic">💻</span>On your own computer</div></div>
</div></section>""")
S.append(INTRO)

# 3 ---- chatbot or agent
def wheel(cx, cy, r, live="cwheel", names=("Think", "Act", "Look"), k=1):
    pos = [(0, -r), (r * .87, r * .5), (-r * .87, r * .5)]
    return f'<div data-live="{live}" style="position:absolute;left:{cx}px;top:{cy}px"><svg viewBox="{-r - 30} {-r - 30} {2 * r + 60} {2 * r + 60}" style="position:absolute;left:{-r - 30}px;top:{-r - 30}px;width:{2 * r + 60}px;overflow:visible"><circle r="{r}" fill="none" stroke="#35507e" stroke-width="14"/><circle class="go8" r="{r}" fill="none" stroke="#ffd43b" stroke-width="14" stroke-linecap="round" stroke-dasharray="{r * 1.1} {r * 6.29 - r * 1.1}"/></svg>' + "".join(f'<div class="nd8" data-i="{i}" style="position:absolute;left:{x - 105 * k}px;top:{y - 52 * k}px;width:{210 * k}px;height:{104 * k}px;border-radius:{52 * k}px;background:#1d3a68;box-shadow:0 0 0 4px #4d78bd;color:#fff;font:800 {40 * k}px/{104 * k}px Inter;text-align:center">{n}</div>' for i, ((x, y), n) in enumerate(zip(pos, names))) + "</div>"


S.append(f"""<section class="scene" data-scene="idea">{prog()}{ch("THE IDEA", "Chatbot or agent?")}
{card(70, 250, 760, 330, '<h3 style="font-size:46px">💬 Chatbot</h3><div style="display:flex;align-items:center;gap:22px;margin-top:40px;font:700 34px Inter"><span style="background:#0f1f3a;border-radius:18px;padding:22px 28px">Question</span><span style="font-size:52px;color:#9fb3cf">→</span><span style="background:#0f1f3a;border-radius:18px;padding:22px 28px">Answer</span></div><p style="font-size:30px;margin-top:26px">one time, and finished</p>', g(0, w="चैटबॉट", fx="pop"), "padding:34px 40px")}
<div class="card" style="left:880px;top:250px;width:970px;height:770px" {g(0, w="एजेंट", fx="pop")}><h3 style="font-size:46px;padding:34px 40px 0">🤖 Agent</h3><p style="padding:0 40px;font-size:30px" {g(0, w="फिर सोचो", fx="pop")}>again and again, until it knows enough</p>{wheel(485, 465, 205)}</div>
{"".join(card(70, 610 + i * 0, 0, 0, "", "", "display:none") for i in range(0))}
{"".join(f'<div class="card" style="left:{70 + i * 260}px;top:610px;width:240px;height:190px;text-align:center;padding:24px 10px" {g(1, w=w, fx="pop")}><div style="font-size:64px;line-height:1.1">{e}</div><h3 style="font-size:36px;margin-top:12px">{t}</h3></div>' for i, (e, t, w) in enumerate((("🔍", "Search", "खोजना"), ("📖", "Read", "पढ़ना"), ("✏️", "Note", "नोट"))))}
{card(70, 830, 370, 190, two("🧠 Qwen 3.5", "open model, with Ollama", "", 27), g(2, w="क्वेन", fx="pop"), "padding:40px 28px")}{card(460, 830, 370, 190, two("📚 Wikipedia", "the free encyclopedia", "", 27), g(2, w="विकिपीडिया", fx="pop"), "padding:40px 28px")}
{tag(330, 992, "both are free", g(2, w="फ़्री", fx="pop"), "g", 36)}</section>""")

# 4 ---- setup
S.append(f"""<section class="scene" data-scene="setup">{prog()}{ch("GET READY", "Two installs, two commands")}
{card(70, 250, 560, 200, two("🐍 Python", "3.10 or newer, from python.org", "font-size:46px", 30), g(0, w="पाइथन", fx="pop"), "padding:46px 40px")}{card(70, 480, 560, 200, two("🦙 Ollama", "from ollama.com/download", "font-size:46px", 30), g(0, w="ओलामा", fx="pop"), "padding:46px 40px")}
{term(680, 250, 1170, 430, "Terminal", [tl(PS + "pip install requests", typed(0, w="कमांड", n=21)), tl("Successfully installed requests", typed(0, w="चलाइए", n=31), "ok"), tl("&nbsp;", ""), tl(PS + "ollama pull qwen3.5:4b", typed(0, w="मॉडल", n=22)), tl("success", typed(0, w="डाउनलोड", n=7), "ok")], g(0, w="कमांड", fx="pop"), 38)}
{card(70, 720, 560, 300, '<b style="font:900 104px/1 Inter Display,Inter;color:#ffd43b;letter-spacing:-4px">3.3 GB</b><p style="font-size:30px;margin-top:18px;color:#eef3fb">one download, then it works<br>with no key and no bill</p>', g(0, w="तीन जी-बी", fx="pop"), "padding:44px 40px")}
<div class="card" style="left:680px;top:720px;width:1170px;height:300px;padding:28px 44px" {g(1, fx="pop")}><h3 style="font-size:38px">Memory (RAM)</h3>{"".join(f'<div style="display:flex;align-items:center;gap:26px;margin-top:{12 if i else 16}px;white-space:nowrap" {g(1, w=w)}><span style="width:330px;font:600 31px Inter;color:#dbe6f5">{t}</span><span style="height:36px;border-radius:8px;background:{c};width:{v * 34}px"></span><b style="font:800 34px Inter">{v} GB</b></div>' for i, (t, v, c, w) in enumerate((("needed", 8, "#6aa5ff", "आठ"), ("better", 16, "#58c17c", "सोलह"), ("used by the model", 4, "#ffd43b", "चार जी-बी"))))}</div></section>""")

# 5 ---- tools
c3 = lambda i, t, sub_, w: f'<div class="card" style="left:{70 + i * 600}px;top:250px;width:580px;height:770px;padding:34px 36px" {g(i, w=w, fx="pop")}><h3 style="font:800 46px JB">{t}</h3><p style="font-size:29px;margin-top:6px">{sub_}</p></div>'
S.append(f"""<section class="scene" data-scene="tools">{prog(1)}{ch("STEP 1", "Three small Python functions")}
{c3(0, "search()", "gives the names of pages", "सर्च")}{c3(1, "read()", "gives numbered sentences", "रीड")}{c3(2, "note()", "saves a real quote", "नोट")}
{"".join(white(104, 410 + i * 96, 512, 80, f'<div style="font:700 33px/80px Inter;padding:0 26px">📄 {t}</div>', g(0, w="पाँच", fx="pop", d=i * .12)) for i, t in enumerate(("Mimic octopus", "Blue-ringed octopus", "Octopus", "Camouflage", "Cephalopod")))}{tag(104, 915, "Wikipedia’s own free API", g(0, w="विकिपीडिया", fx="pop"), "", 27)}
{white(704, 410, 512, 545, "".join(f'<div style="display:flex;gap:16px;padding:16px 20px;{"background:#fff1b8;" if n in (38, 39) else ""}" {g(1, w="नंबर")}>{num(n)}<span style="font:600 25px/1.35 Inter">{t}</span></div>' for n, t in ((38, "… octopus, squid, cuttlefish … lack the ability to determine color …"), (39, "… cells such as iridophores and leucophores that reflect light from the environment."), (41, "Evidence of color vision has been found in the sparkling enope squid …"), (58, "… skin cells … can detect light … independently of the eyes."))), g(1, w="वाक्य", fx="pop"), "overflow:hidden")}
{white(1304, 410, 512, 150, '<div style="padding:22px 26px;font:600 27px Inter;color:#5a6b85">The AI says only<div style="font:800 46px JB;color:#16243a;margin-top:8px">38, 39</div></div>', g(2, w="नंबर", fx="pop"))}<div style="position:absolute;left:1520px;top:565px;font:900 60px Inter;color:#ffd43b" {g(2, w="नंबर")}>↓</div>
{white(1304, 650, 512, 230, f'<div style="padding:22px 26px;font:600 27px/1.4 Inter"><span style="color:#5a6b85">Python copies the sentence</span><div style="margin-top:10px">“… cells such as iridophores and leucophores that reflect light from the environment.”</div></div>', g(2, w="हर नोट", fx="pop"), "box-shadow:0 0 0 6px #58c17c,0 26px 70px #0008")}{tag(1304, 915, "✓ always a real quote", g(2, w="असली", fx="pop"), "g", 32)}</section>""")

# 6 ---- loop
LOOP = ["for step in range(1, 15):", "    answer = think(messages)", "    # it chose a tool: search, read or note", "    result = do(answer)", "    messages.append(result)", "    if pages >= 2 and notes >= 5 and done:", "        break"]
S.append(f"""<section class="scene" data-scene="loop">{prog(2, (1,))}{ch("STEP 2", "The loop is the agent")}
{editor(70, 250, 1050, 480, "agent.py (shorter)", [(l, g(s, w=w)) for l, (s, w) in zip(LOOP, ((0, "चक्कर"), (0, "ए-आई"), (0, "अगला क़दम"), (0, "पाइथन"), (1, "वापस"), (1, "पाँच नोट"), (1, "रुक")))], 31)}
<div class="card" style="left:1170px;top:250px;width:680px;height:480px" {g(0, w="चक्कर", fx="pop")}>{wheel(340, 262, 150, "cwheel", ("Think", "Do", "Look"), .98)}</div>
{card(70, 770, 560, 250, two("💬 It gets everything back", "The result goes into the same talk. So the AI knows what it has seen.", "font-size:36px", 29), g(1, w="वापस", fx="pop"), "padding:38px 36px")}
{card(660, 770, 560, 250, '<div style="display:flex;gap:44px;align-items:center"><div><b style="font:900 100px/1 Inter Display,Inter;color:#58c17c">2</b><p style="font-size:29px">pages</p></div><div><b style="font:900 100px/1 Inter Display,Inter;color:#58c17c">5</b><p style="font-size:29px">notes</p></div><p style="font-size:29px;color:#eef3fb">before that,<br>it may not stop</p></div>', g(1, w="दो पन्ने", fx="pop"), "padding:44px 40px")}
{card(1250, 770, 600, 250, '<div style="display:flex;gap:34px;align-items:center"><b style="font:900 130px/1 Inter Display,Inter;color:#ff8f8f;letter-spacing:-5px">14</b><p style="font-size:32px;color:#eef3fb">rounds at most,<br>or it could run<br>for ever</p></div>', g(2, w="चौदह", fx="pop"), "padding:46px 40px;box-shadow:inset 0 0 0 4px #ef444488")}</section>""")

# 7 ---- the real run
calls = [c for st in OCT["steps"] for c in st["calls"]]
short = lambda c: {"search": lambda: c["query"], "read": lambda: c["title"], "note": lambda: f'{c["page"]}: ' + ", ".join(c["lines"].split(", ")[:4]), "finish": lambda: "I know enough"}[c["tool"]]()
CUE = [(0, "खोजा"), (0, "पन्ना"), (1, "मिमिक"), (2, "कुल"), (2, "सात"), (2, "क़दम"), (2, "नोट")]
S.append(f"""<section class="scene" data-scene="run">{prog(3, (1, 2))}{ch("STEP 3", "The real run, 29 December 2026")}
{term(70, 250, 1160, 770, "python agent.py", [tl("Octopuses are colour-blind. How do they", typed(0, w="ऑक्टोपस", n=39), ""), tl("still match the colours around them?", typed(0, w="पूछते", n=36), "")] + [tl(f'<span style="color:#ffd43b">{i + 1}</span> <span style="color:#7fb0ff">{c["tool"]:<7}</span> {html.escape(short(c))}', typed(l, w=w, n=len(short(c)) + 10), "") for i, (c, (l, w)) in enumerate(zip(calls, CUE))] + [tl("&nbsp;", ""), tl(f'Report: {len(OCT["good"])} sentences, each with its quote', typed(2, w="रिपोर्ट", n=44), "ok")], g(0, fx="pop"), 35)}
<div class="card" style="left:1270px;top:250px;width:580px;height:330px;overflow:hidden;background:linear-gradient(#1a88ab,#07445f)" {g(1, w="मिमिक", fx="pop")}><div data-live="csea" style="position:absolute;left:290px;top:180px">{octo("", .36, "#d9a35c")}</div></div>{tag(1290, 270, "We never gave it this name", g(1, w="नहीं बताया", fx="pop"), "", 28)}{tag(1290, 540, "Mimic octopus: its own choice", g(1, w="ख़ुद", fx="pop"), "g", 30)}
{"".join(card(1270 + (i % 3) * 197, 640, 186, 170, f'<b style="font:900 76px/1 Inter Display,Inter;color:#ffd43b">{n}</b><p style="font-size:27px;margin-top:8px">{t}</p>', g(2, w=w, fx="pop"), "padding:28px 22px;text-align:center") for i, (n, t, w) in enumerate(((len(calls), "steps", "सात"), (len(OCT["pages"]), "pages", "दो पन्ने"), (len(OCT["notes"]), "notes", "ग्यारह"))))}
{card(1270, 840, 580, 180, f'<b style="font:900 84px/1 Inter Display,Inter;color:#58c17c;letter-spacing:-3px">{OCT["seconds"] // 60}:{OCT["seconds"] % 60:02d} min</b><p style="font-size:28px;margin-top:8px">4 processor cores, no graphics card</p>', g(2, w="चार मिनट", fx="pop"), "padding:28px 36px")}</section>""")

# 8 ---- the answer
big = lambda i, q, w1, l1, w2, l2, y: white(70, y, 1080, 175, f'<div class="doc8" style="padding:26px 34px">{html.escape(OCT["good"][i].rsplit(" [", 1)[0])} <b>[{q}]</b>.</div>', g(l1, w=w1, fx="pop")) + white(1190, y, 660, 175, f'<div style="padding:18px 26px;font:500 24px/1.38 Inter;color:#33445e"><b style="color:#1f5fd0">[{q}]</b> “{l2}”</div>', g(1, w=w2, fx="pop"), "box-shadow:0 0 0 4px #1f5fd0,0 26px 70px #0008")
S.append(f"""<section class="scene" data-scene="answer">{prog(3, (1, 2))}{ch("THE REPORT", "What the agent found")}
{big(3, 5, "रोशनी लौटाती", 0, "नंबर", "… cells called iridophores, thin, layered protein cells that reflect light in ways that can produce colors chromatophores cannot.", 250)}
{big(1, 2, "शायद", 0, "अंत में", "… their ability to match the specific color of a background may come from cells … that reflect light from the environment.", 455)}
{big(4, 4, "आँखों के बिना", 1, "सबूत है", "… there is evidence that skin cells … can detect light and adjust to light conditions independently of the eyes.", 660)}
<div class="card" style="left:70px;top:865px;width:1780px;height:155px;padding:0 44px;display:flex;align-items:center;gap:40px" {g(0, w="शायद", fx="pop")}><b style="font:900 62px Inter Display,Inter;color:#ffd43b">“may”</b><span style="font:600 32px Inter;color:#eef3fb">Nobody knows it for sure yet, and the quote says so too.</span><span style="margin-left:auto;font:600 25px Inter;color:#9fb3cf">Quotes: Wikipedia, CC BY-SA 4.0</span></div></section>""")

# 9 ---- mistake
S.append(f"""<section class="scene" data-scene="mistake">{prog(4, (1, 2, 3))}{ch("BE CAREFUL", "The sentence that nobody said")}
<div class="card" style="left:70px;top:250px;width:1780px;height:400px;overflow:hidden;background:linear-gradient(#04202f,#010a12)" {g(0, w="ए-आई", fx="pop")}><div data-live="csea" class="dark8" style="position:absolute;left:1400px;top:220px;opacity:.55">{octo("", .5, "#27465a")}</div>
<div style="position:absolute;left:60px;top:44px;width:930px"><p style="margin:0;font-size:29px;color:#9fb3cf" {g(0, w="पुराने")}>An older version of our agent wrote:</p><div style="font:800 62px/1.18 Inter;color:#fff;margin-top:22px" {g(0, w="अँधेरे")}>“This allows them to hide perfectly <span style="background:#ff5a5a;border-radius:10px;padding:0 14px">even in the dark</span>”</div></div></div>
{"".join(white(70 + (i % 2) * 900, 690 + (i // 2) * 112, 880, 96, f'<div style="display:flex;align-items:center;gap:20px;padding:0 26px;height:96px;font:600 27px/1.25 Inter">{num(i + 1)}<span style="flex:1">{t}</span><b style="color:#c23a3a;font-size:34px" {g(1, w="नहीं था")}>✗</b></div>', g(1, w="नोट", fx="pop", d=i * .1)) for i, t in enumerate(("skin cells react to light", "light helps to choose a matching colour", "they work without the eyes", "they match colour and texture very well")))}
{tag(130, 560, "Sounds right, does it not?", g(1, w="सही लगता", fx="pop"), "", 32)}{tag(70, 935, "Its notes: nothing about the dark. The AI added it.", g(1, w="ख़ुद से", fx="pop"), "r", 38)}</section>""")

# 10 ---- check
wds = lambda words_, hit, l, w: "".join(f'<span style="display:inline-block;border-radius:12px;padding:8px 18px;margin:0 12px 12px 0;font:700 38px Inter;background:{"#58c17c" if x in hit else "#e4e9f1"};color:{"#0f2a17" if x in hit else "#7a879b"}" {g(l, w=w)}>{x}</span>' for x in words_)
row = lambda y, e, t, p, w, c: f'<div class="card" style="left:70px;top:{y}px;width:1090px;height:118px;padding:0 34px;display:flex;align-items:center;gap:30px" {g(1, w=w, fx="pop")}><span style="font-size:52px">{e}</span><div><h3 style="font-size:36px;color:{c}">{t}</h3><p style="font-size:27px;margin-top:4px">{p}</p></div></div>'
S.append(f"""<section class="scene" data-scene="check">{prog(4, (1, 2, 3))}{ch("STEP 4", "Python takes the red pen")}
{white(70, 250, 1780, 300, f'<div style="padding:28px 36px"><div style="font:600 27px Inter;color:#5a6b85;margin-bottom:14px">Sentence: its important words</div>{wds(["chromatophores", "detect", "light", "adjust", "conditions", "independently", "eyes"], ["chromatophores", "detect", "light", "adjust", "conditions", "independently", "eyes"], 0, "शब्द")}<div style="font:600 32px/1.45 Inter;color:#33445e;margin-top:8px" {g(0, w="सबूत")}>Quote [4]: “… skin cells, specifically <b>chromatophores</b>, can <b>detect light</b> and <b>adjust</b> to light <b>conditions independently</b> of the <b>eyes</b>.”</div></div>', g(0, w="पाइथन", fx="pop"))}{tag(1500, 262, "✓ in the quote", g(0, w="मिलने", fx="pop"), "g", 34)}
{row(590, "🔢", "Wrong number? Python corrects it", "right sentence, wrong [3]", "नंबर ग़लत", "#7fb0ff")}{row(728, "↻", "No proof? One more try for the AI", "write it again, closer to a quote", "एक मौक़ा", "#ffd43b")}{row(866, "✗", "Still no proof? Out!", "it does not get into the report", "बाहर", "#ff8f8f")}
{card(1200, 590, 650, 394, '<h3 style="font-size:46px;color:#ffd43b">Words, not meaning</h3><p style="font-size:33px;line-height:1.5;margin-top:20px;color:#eef3fb">A sentence can use the right words and still be wrong.</p><p style="font-size:33px;line-height:1.5;margin-top:18px;color:#eef3fb"><b>Important? Read the quote yourself.</b></p>', g(2, w="मतलब", fx="pop"), "padding:46px 44px;box-shadow:inset 0 0 0 4px #ffd43b99")}</section>""")

# 11 ---- more questions
def rep(x, e, d, w, pick):
    lines = "".join(f'<div style="margin-top:14px">{html.escape(re.sub(r" .\d+..$", "", d["good"][i]))} <b>[{re.findall(r"\d+", d["good"][i])[-1]}]</b>.</div>' for i in pick)
    return white(x, 250, 875, 480, f'<div style="padding:30px 38px"><div style="font:900 46px Inter Display,Inter">{e} {d["question"]}</div><div class="doc8" style="font-size:28px;margin-top:20px">{lines}</div></div>', g(0, w=w, fx="pop"))


S.append(f"""<section class="scene" data-scene="more">{prog(4, (1, 2, 3))}{ch("ASK MORE", "Two more real reports")}
{rep(70, "🐈", CAT, "बिल्लियाँ", (0, 2, 4))}{rep(975, "🥱", YAWN, "जम्हाई", (0, 2, 3))}
{tag(110, 655, f"{CAT['seconds'] // 60}:{CAT['seconds'] % 60:02d} min · {len(CAT['good'])} sentences", g(0, w="दोनों", fx="pop"), "", 29)}{tag(1015, 655, f"{YAWN['seconds'] // 60}:{YAWN['seconds'] % 60:02d} min · {len(YAWN['good'])} sentences", g(0, w="दोनों", fx="pop"), "", 29)}{tag(560, 655, "stopped at round 14", g(0, w="सीमा", fx="pop"), "r", 29)}{tag(1465, 655, "stopped at round 14", g(0, w="सीमा", fx="pop"), "r", 29)}
{"".join(card(70 + i * 450, 775, 430, 245, f'<div style="font-size:70px;line-height:1">{e}</div><h3 style="font-size:36px;margin-top:20px;color:{c}">{t}</h3>', g(1, w=w, fx="pop"), "padding:36px 34px" + (";box-shadow:inset 0 0 0 4px #ef444488" if i < 3 else "")) for i, (e, t, w, c) in enumerate((("📰", "Not for fresh news", "ख़बर", "#ff8f8f"), ("🩺", "Not for health advice", "सेहत", "#ff8f8f"), ("💰", "Not for money advice", "पैसों", "#ff8f8f"), ("📚", "Wikipedia can be wrong too", "विकिपीडिया", "#ffd43b"))))}</section>""")

# 12 ---- change
S.append(f"""<section class="scene" data-scene="change">{prog(4, (1, 2, 3))}{ch("MAKE IT YOURS", "Give it a new tool")}
{editor(70, 250, 1130, 420, "1 · tools.py", [(l, g(0, w=w)) for l, w in (("from pathlib import Path", "पाइथन"), ("def my_notes(word):", "फ़ंक्शन"), ("    for f in Path('my notes').glob('*.txt'):", "नोट्स"), ("        text = f.read_text('utf-8')", "फ़ोल्डर"), ("        if word.lower() in text.lower():", "खोजना"), ("            pages[f.name] = cut(text)", "खोजना"), ("            return numbered(f.name)", "खोजना"), ("    return 'Nothing found.'", "खोजना"))], 26)}
{editor(70, 695, 1130, 135, "2 · agent.py, TOOLS", [('tool("my_notes", "Search my own notes.", word="one word"),', g(1, w="बताइए"))], 28)}
{editor(70, 855, 1130, 165, "3 · agent.py, do()", [('if name == "my_notes": return tools.my_notes(args["word"])', g(1, w="एक लाइन"))], 28)}
{card(1240, 250, 610, 300, '<div style="font-size:100px;line-height:1">📁</div><h3 style="font-size:42px;margin-top:24px">my notes</h3><p style="font-size:29px;margin-top:6px">your own text files</p>', g(0, w="फ़ोल्डर", fx="pop"), "padding:40px 44px")}
<div class="card" style="left:1240px;top:580px;width:610px;height:440px" {g(1, w="कब", fx="pop")}><p style="padding:26px 36px 0;font-size:29px;color:#eef3fb">When to use it? The AI decides.</p>{wheel(305, 285, 118, "cwheel", ("Think", "Act", "Look"), .8)}</div></section>""")

# 13 ---- cinematic: out of the round window of the submarine
pn = lambda i, b: f'<div class="n8 pp8" data-i="{i}"><div class="pn8">{b}</div></div>'
S.append(f"""<section class="scene" data-scene="demo">{V2CSS}{prog(None, (1, 2, 3, 4))}{ch("THE WHOLE JOURNEY", "From a question to a proof")}
<div class="cine" data-live="ccine"><div style="position:absolute;inset:0;background:radial-gradient(1300px 900px at 50% 42%,#2fa3c0,#0c5f82 45%,#04293f 85%)"></div>{RAYS}
<div class="st3"><div class="w3">{at3(0, 560, -5200, "")}
{"".join(at3((-1 if i % 2 else 1) * (1050 + (i * 311) % 700), 640, 500 - i * 640, coral(("#c94f45", "#ee8a5c", "#d6a13d", "#7f5fc4")[i % 4], 2 + (i % 3) * .3, i)) for i in range(19))}
{"".join(at3((-1 if i % 2 else 1) * (1500 + (i * 197) % 500), 760, 100 - i * 900, weed("#2c8f5f", 900, 1.7, i)) for i in range(13))}
</div></div><div class="st3"><div class="w3">
{pn(0, '<div style="font-size:110px;line-height:1">🐙</div><h4 style="font-size:68px;margin-top:22px;line-height:1.12">How do octopuses match colours they cannot see?</h4>')}
{pn(1, "<h4>🔍 Search</h4>" + "".join(f'<div class="li8 fl8" data-i="{i}">📄 {t}</div>' for i, t in enumerate(("Mimic octopus", "Octopus", "Camouflage", "Cephalopod"))))}
{pn(2, "<h4>✏️ Notes: real sentences</h4>" + "".join(f'<div class="li8 nl8" data-i="{i}" style="font-size:32px">{num(n)}{t}</div>' for i, (n, t) in enumerate(((38, "one kind of light cell in the eye"), (39, "skin cells reflect the light around"), (58, "skin detects light without the eyes")))))}
{pn(3, '<h4>📝 Report</h4><p style="font-size:36px">Skin cells reflect light from the environment <b style="color:#1f5fd0">[5]</b>. <span style="color:#1c8a4a">✓</span></p><p style="font-size:36px;margin-top:22px;position:relative;display:inline-block">They hide even in the dark.<svg class="red8" viewBox="0 0 560 40" preserveAspectRatio="none" style="position:absolute;left:-10px;top:8px;width:calc(100% + 20px);height:40px"><path d="M4 24Q180 8 300 22T556 16" stroke="#e5342b" stroke-width="10" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="1"/></svg></p><p class="nop8" style="color:#e5342b;margin-top:26px;font-weight:800">no proof, out!</p>')}
<div class="n8 pp8" data-i="4"><div class="oc9">{octo("", 1.05)}</div></div>
{bubbles(60, 4200, 2400, 13000).replace("translateZ(", "translateZ(-5200px) translateZ(")}
</div></div><div class="ans8" style="position:absolute;left:0;right:0;bottom:64px;text-align:center;font:900 84px 'Inter Display',Inter;letter-spacing:-2px;color:#fff;z-index:31;opacity:0;text-shadow:0 6px 40px #000c">An answer, with proof.</div>
<div class="port8" style="position:absolute;inset:-60px;z-index:20;background:radial-gradient(circle at 50% 50%,transparent 0 760px,#000a 775px,#c98500 790px,#ffc21f 830px,#e8a400 880px,#5a3d00 900px,#2a1d00 960px,#1a1200)"></div>{"".join(f'<i style="position:absolute;z-index:21;left:{960 + 850 * __import__("math").cos(a / 6 * 3.14159 + .26) - 19:.0f}px;top:{540 + 850 * __import__("math").sin(a / 6 * 3.14159 + .26) - 19:.0f}px;width:38px;height:38px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffe9a0,#a86f00)"></i>' for a in range(12))}
<div class="capt" style="z-index:32"><b>01</b><span></span></div></div></section>""")

# 14 ---- repo
S.append(f"""<section class="scene" data-scene="repo">{prog(None, (1, 2, 3, 4))}{ch("THE CODE", "Free on GitHub")}
<div class="gh" style="left:70px;top:250px;width:1060px;height:440px" {g(0, fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} projects / <b>research-agent</b></div>{"".join(f'<div class="row" style="font-size:28px;padding:17px 28px" {g(0, w=w) if w else ""}><span>📄 {a}</span><span>{b}</span></div>' for a, b, w in (("agent.py", "the loop", None), ("tools.py", "search, read, note", None), ("check.py", "the red pen", None), ("tests/real_run.json", "our three runs", "तीनों"), ("README.md", "every step again", None)))}</div>
{card(1170, 250, 680, 440, '<h3 style="font-size:44px">All free</h3><p style="font-size:32px;line-height:1.75;margin-top:18px;color:#eef3fb">✓ Code: MIT licence<br>✓ Qwen 3.5: Apache 2.0<br>✓ Ollama: MIT licence<br>✓ Tests on Windows and Linux</p>', g(0, w="टेस्ट", fx="pop"), "padding:46px 48px")}
{term(70, 725, 1780, 290, "In the project folder", [tl(PS + 'python agent.py "Why do cats purr?"', typed(1, w="टर्मिनल", n=36)), tl('<span style="color:#9fb3cf"># your own question goes between the quotes</span>', typed(1, w="अपना सवाल", n=44))], g(1, fx="pop"), 44)}</section>""")

# 15 + 16 ---- challenge, outro
qs = (("🦩", "Why are flamingos pink?", "अजीब"), ("🌙", "Why does the Moon look big?", "सवाल पूछिए"), ("🧊", "Why is ice slippery?", "सबूत"))
S.append(f"""<section class="scene" data-scene="challenge">{prog(None, (1, 2, 3, 4))}{ch("YOUR TURN", "Ask it something strange")}
{"".join(card(110 + i * 580, 260, 540, 420, f'<div style="font-size:130px;line-height:1">{e}</div><h3 style="font-size:46px;margin-top:36px;line-height:1.2">{t}</h3>', g(0, w=w, fx="pop"), "padding:48px 44px") for i, (e, t, w) in enumerate(qs))}
{card(110, 720, 1120, 290, '<h3 style="font-size:44px;color:#ffd43b">Then read one quote yourself</h3><p style="font-size:33px;margin-top:16px;color:#eef3fb">Does it really say what the sentence says?</p>', g(0, w="ख़ुद पढ़िए", fx="pop"), "padding:74px 48px")}{card(1270, 720, 540, 290, '<p style="margin:0;font:600 28px Inter;color:#9fb3cf">💬 Comment</p><h3 style="font-size:58px;margin-top:22px"><span style="color:#58c17c">Pass</span> or <span style="color:#ff8f8f">fail?</span></h3>', g(1, w="पास", fx="pop"), "padding:64px 44px")}</section>""")
S.append(f"""<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:280px;width:1660px;font-size:72px" {g(0, w="जवाब")}>“Do not only ask AI for an answer.</div><div class="quote" style="left:130px;top:400px;width:1660px;color:#ffd43b;font-size:72px" {g(0, w="सबूत भी")}>Ask for the proof. <span {g(0, w="भरोसा")}>Trust grows from proof.”</span></div>
{card(130, 770, 1000, 150, '<p style="margin:0">Ideas for later</p><h3>Connect AI to Excel</h3>', g(1, w="एक्सेल", fx="pop"), "padding:22px 30px")}<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div></section>""")

JS = "(function(){" + SEAJS + """
const cl=(x)=>Math.max(0,Math.min(1,x)),eo=(x)=>1-Math.pow(1-cl(x),3),io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},sm=(a,b,x)=>cl((x-a)/(b-a));
const back=(x)=>{x=cl(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const cam=(K,t)=>{let c=K[0][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];c={};for(const k in A)c[k]=A[k]+(B[k]-A[k])*u;}if(t>=K[K.length-1][0])c=K[K.length-1][1];return c;};
const place=(w,c,t)=>{const q=Math.sin(t*.7)*.5;w.style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+q*.3}deg) rotateY(${c.yaw+q}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;};
const cap=(e,list,at,t,on)=>{let i=0;at.forEach((x,k)=>{if(t>=x)i=k});e.querySelector('b').textContent='0'+(i+1);e.querySelector('span').textContent=list[i];const q=t-at[i];e.style.opacity=on*cl(q/.35);e.style.transform=`translateX(${(1-eo(q/.5))*-30}px)`;};
const V=(x,y,z,d,yaw,pitch)=>({x,y,z,d,yaw,pitch});
const paint=(o,list,t)=>{let c=list[0][1];for(let i=1;i<list.length;i++){const u=sm(list[i][0],list[i][0]+.9,t);if(u>0)c=mixc(list[i-1][1],list[i][1],u);}o.style.color=c;};
window.LIVE.csea=function(el,t){seaLife(el,t);};
window.LIVE.cwheel=function(el,t){const u=(t*.32)%1;el.querySelector('.go8').setAttribute('transform',`rotate(${u*360-125})`);el.querySelectorAll('.nd8').forEach((n,i)=>{const d=Math.abs(((u*3-i+1.5+3)%3)-1.5),on=cl(1-d*1.7);n.style.background=mixc('#1d3a68','#ffd43b',on);n.style.color=on>.5?'#10253f':'#fff';n.style.transform=`scale(${1+on*.08})`;});};
window.LIVE.chook=function(el,t,s){
 const st=s.steps,L=s.lens,q=(x)=>el.querySelector(x),a=st[1],e=st[2];seaLife(el,t);
 // it starts as red as the coral, shows itself, and walks into the green weed and the sand
 const o=q('.oc8'),go=io(sm(L[0]*.45,L[0]*.78,t)),x=30+go*1880,svg=q('.oc8 .octo8');o.style.transform=`translate3d(${x}px,${130+Math.sin(t*1.1)*14-Math.sin(go*Math.PI)*190}px,${-160+go*60}px) rotate(${Math.sin(go*Math.PI)*9}deg)`;
 paint(svg,[[0,'#d8604f'],[L[0]*.2,'#c9b8e8'],[L[0]*.62,'#2f8d60'],[a+L[1]*.55,'#d98a4a'],[e+.3,'#b79be0']],t);
 // the submarine comes with its lamp
 const b=eo(sm(a,a+2.2,t)),S=q('.sb8');S.style.transform=`translate3d(${3900-b*1180}px,${-40+Math.sin(t*1.5)*16}px,120px) rotate(${Math.sin(t*1.2)*1.6}deg)`;q('.beam8').style.opacity=.9*sm(a+1.3,a+1.9,t);
 const w=[L[1]*.42,L[1]*.56,L[1]*.82];el.querySelectorAll('.kd8').forEach((k,i)=>{const p=back(sm(a+w[i],a+w[i]+.45,t));k.style.opacity=sm(a+w[i],a+w[i]+.2,t);k.style.transform=`translate3d(${1990+i*420}px,${-430+Math.sin(t*1.6+i)*10}px,60px) scale(${.6+.4*p})`;});
 place(q('.w3'),cam([[0,V(112,80,-160,-960,0,0)],[1.1,V(112,80,-160,-930,2,0)],[2.9,V(40,60,-160,330,-9,-2)],[L[0]*.45,V(200,40,-160,380,7,-3)],[L[0]*.8,V(1900,40,-100,330,-6,-2)],[a-.2,V(1920,40,-100,240,-9,-2)],[a+2,V(2330,-60,0,760,9,-4)],[a+L[1],V(2380,-90,0,720,-6,-3)],[e+1.6,V(2350,-60,0,900,-3,-5)],[s.dur+1,V(2350,-60,0,820,7,-3)]],t),t);
 cap(q('.hcap'),['An octopus','Now it is green','Our AI agent','Built in Python'],[2.2,L[0]*.72,a+.8,e+.2],t,1-sm(e+L[2]*.25,e+L[2]*.33,t));
 el.querySelectorAll('.hchips .chip').forEach((c,i)=>{const at=e+L[2]*[.42,.55,.72][i],v=back(sm(at,at+.4,t));c.style.opacity=sm(at,at+.2,t);c.style.transform=`translateY(${(1-v)*40}px)`;});
};
window.LIVE.ccine=function(el,t,s){
 const st=s.steps,L=s.lens,on=sm(.05,.8,t),q=(x)=>el.querySelector(x);el.style.opacity=on;seaLife(el,t);
 const X=[0,760,-620,700,0],Z=[0,-2700,-5400,-8100,-10900],A=[0,-19,17,-16,0],at=[.2,st[1]-.05,st[2]-.5,st[3]-.4,st[4]-.3],D=-190;
 const K=[[0,V(0,0,0,1500,5,0)],[.95,V(0,0,0,D,0,0)]];for(let i=1;i<5;i++){K.push([at[i]-.05,V(X[i-1],0,Z[i-1],D-60,-A[i-1],0)]);K.push([at[i]+.95,V(X[i],i===4?95:0,Z[i],i===4?230:D,-A[i],0)]);}K.push([s.dur+.5,V(0,95,Z[4],330,8,-2)]);
 {const c=cam(K,t);el.querySelectorAll('.w3').forEach(w=>place(w,c,t));}
 el.querySelectorAll('.pp8').forEach((d,i)=>{const v=sm(at[i]-.1,at[i]+.4,t)*(i<4?1-sm(at[i+1]+.02,at[i+1]+.3,t):1);d.style.transform=`translate3d(${X[i]}px,${Math.sin(t*1.3+i)*10}px,${Z[i]}px) rotateY(${A[i]}deg)`;d.style.opacity=v;d.style.display=v>0?'block':'none';});
 el.querySelectorAll('.fl8').forEach((e,i)=>{const a=at[1]+.7+i*.2;e.style.opacity=.15+.85*sm(a,a+.2,t);const hit=i===3&&t>at[1]+1.7;e.style.background=hit?'#ffd43b':'#fff';});
 el.querySelectorAll('.nl8').forEach((e,i)=>{const a=at[2]+.7+i*.35;e.style.opacity=.12+.88*sm(a,a+.2,t);e.style.transform=`translateX(${(1-eo(sm(a,a+.4,t)))*-40}px)`;});
 q('.red8 path').style.strokeDashoffset=1-sm(at[3]+1.3,at[3]+1.7,t);q('.nop8').style.opacity=sm(at[3]+1.8,at[3]+2,t);
 paint(q('.oc9 .octo8'),[[0,'#b79be0'],[at[4]+.9,'#ee8a5c'],[at[4]+2,'#ffc21f']],t);
 const y=back(sm(st[4]+L[4]*.5,st[4]+L[4]*.5+.5,t)),A8=q('.ans8');A8.style.opacity=sm(st[4]+L[4]*.5,st[4]+L[4]*.5+.2,t);A8.style.transform=`scale(${.75+.25*y})`;
 q('.port8').style.transform=`scale(${1.35-.35*io(sm(.2,1.7,t))})`;
 cap(q('.capt'),['One question','Search','Read and note','Report and red pen','The answer'],[.4,st[1],st[2],st[3],st[4]],t,on);
};})();
"""

for part_ in S:                                                            # every cue word must really be spoken in its line
    k = re.search(r'data-scene="(\w+)"', part_)[1]
    for t in re.findall(r"<[^>]*data-s=[^>]*>", part_):
        s, w = re.search(r'data-s="(\d+)"', t)[1], re.search(r'data-w="([^"]+)"', t)
        if k != "intro" and (int(s) >= len(SAY[k]) or (w and w[1] not in val(SAY[k][int(s)]))): raise SystemExit(f"{k} line {s}: '{w and w[1]}' is not spoken")
page = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}.ed .body,.term .body,.win,.card h3{{font-variant-ligatures:none;font-feature-settings:"calt" 0,"liga" 0}}</style></head><body><div class="bgfx"></div>
<div class="brand"><img src="../../assets/brand/logo_v2.png" style="height:56px">Python for <i>AI</i></div>
{"".join(S)}<script>{LIVEJS}{JS}</script></body></html>'''
(HERE / "templates" / "pfa_research_agent.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S))
