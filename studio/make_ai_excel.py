#!/usr/bin/env python3
"""Builds templates/pfa_ai_excel.html. World: a post office at night. The owl (the AI) reads every letter well and counts badly; the brass machine (Excel) cannot read, but never adds wrong.
Every number and every formula on the screen comes from the recorded run in projects/expense-desk/tests/real_run.json."""
import html
import json
import re
import sys
from collections import Counter
from pathlib import Path

from postroom import HOLES, POS, POSTCSS, POSTJS, letter, machine, owl, room

HERE = Path(__file__).resolve().parent
PRO = HERE.parent / "projects/expense-desk"
sys.path[:0] = [str(PRO), str(PRO / "tests")]
import make_claims  # noqa: E402
from asks import MINI  # noqa: E402

src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, ch, g, typed, icon = (NS[k] for k in ("CSS", "ch", "g", "typed", "icon"))
editor = lambda x, y, w, h, name, lines, size=27: NS["editor"](x, y, w, h, name, lines).replace('class="body"', f'class="body" style="font-size:{size}px;line-height:1.62"')
INTRO, V2CSS, LIVEJS, HOOK_CSS = (NS[k] for k in ("INTRO", "V2CSS", "LIVEJS", "HOOK_CSS"))
SPEC = json.loads((HERE / "specs/pfa_ai_excel.json").read_text(encoding="utf-8"))
SAY = {s["id"]: s["say"] for s in SPEC["scenes"]}
val = lambda x: x if isinstance(x, str) else next(iter(x.values()))
D = json.loads((PRO / "tests/real_run.json").read_text(encoding="utf-8"))
C = make_claims.claims()
TOTAL = sum(c[3] for c in C)
AI = {s["n"]: s["ai"] for s in D["sums"]}
R0, R1, R2 = D["formulas"]
ok = lambda r: sum(x["ok"] for x in r)
RIGHT = 80 - len(D["wrong"])
assert (TOTAL, AI[80], AI[10], RIGHT, ok(R0), ok(R1), ok(R2)) == (63914, 26484, 7180, 77, 5, 6, 7) and all(len({s["ai"] for s in D["sums"] if s["n"] == n}) == 1 for n in AI)
assert not any(x["mini_ok"] for x in R0 if not x["ok"]) and [x["got"] for x in R0 if not x["ok"] and not str(x["got"]).startswith("#")] == [79, "Ask the manager"]
rs = lambda n: f"₹{n:,}"

card = lambda x, y, w, h, body, a, extra="": f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" {a}>{body}</div>'
tag = lambda x, y, t, a, cls="", size=27: f'<div class="tag {cls}" style="left:{x}px;top:{y}px;font-size:{size}px" {a}>{t}</div>'
two = lambda t, p, c="", q=28: f'<h3 style="font-size:38px;{c}">{t}</h3><p style="font-size:{q}px;margin-top:8px;color:#dbe6f5">{p}</p>'
term = lambda x, y, w, h, name, lines, a, size=27: f'<div class="win term" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {a}><div class="bar"><i></i><i></i><i></i><span class="nm">{name}</span></div><div class="body" style="font-size:{size}px;line-height:1.6">{"".join(lines)}</div></div>'
tl = lambda t, a, c="": f'<span class="cl {c}" {a}>{t}</span>'
PS = '<span class="ps">$</span> '
RED, GRN, YEL = "#ff8f8f", "#58c17c", "#ffd43b"


def bubble(x, y, hindi, english, a, jarvis=False, size=54):
    return f'<div class="bub{" j" if jarvis else ""}" style="left:{x}px;top:{y}px;font-size:{size}px" {a}>{hindi}<small>{english}</small></div>'


birdbox = lambda x, y, k, mode, a="": f'<div style="position:absolute;left:{x}px;top:{y}px" {a}><div data-live="aowl" data-mode="{mode}">{owl(k)}</div></div>'
fx = lambda t: f'<span style="font-family:JB;font-variant-ligatures:none">{html.escape(t)}</span>'
S = []


def prog(on=None, done=()):
    names = ["1 Add", "2 Read", "3 Formulas", "4 Check"]
    return '<div class="prog">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


def grid(x, y, w, cols, rows, a="", size=29, rh=58, head="#214a36"):
    """A small sheet with column letters and row numbers. rows = lists of cells, or (cells, extra attributes, style)."""
    tpl = "64px " + " ".join(f"{c}fr" for c in cols)
    line = lambda cells, extra="", st="", num="": f'<div {extra} style="display:grid;grid-template-columns:{tpl};height:{rh}px;align-items:stretch;{st}"><span class="rn">{num}</span>' + "".join(f"<span>{c}</span>" for c in cells) + "</div>"
    body = line("ABCDEFGH"[:len(cols)], st=f"background:{head};color:#cfe8da;font-weight:700")
    for i, r in enumerate(rows, 1):
        r = r if isinstance(r, tuple) else (r, "", "")
        body += line(r[0], r[1], r[2] + (";font-weight:800" if i == 1 else ""), i)
    return f'<div class="grid" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px" {a}>{body}</div>'


LET = [(c[2], HOLES.index(h)) for c, h in zip(C, D["heads"])]
pick = lambda words: [next(x for x in LET if x[0].startswith(w)) for w in words]
FLY = pick(["chai samosa", "rickshaw bank", "door lock", "courier to client", "A4 paper", "ola to client", "office wifi", "landline bill", "AC service", "pizza", "bus ticket", "printer ink"])
STAMPS = ["#e2574c", "#3f8fd2", "#58a05c", "#b06bc4"]
WORLD = f'''{room()}<div class="p10 ow">{owl(1.5)}</div><div class="p10 mc">{machine(1.0)}</div>
{"".join(f'<div class="p10 lt" data-i="{i}" data-h="{h}">{letter(t, 330, STAMPS[i % 4], size=30)}</div>' for i, (t, h) in enumerate(FLY))}
{"".join(f'<div class="p10 pl" style="transform:translate3d({-1250 + i * 37 % 300}px,{530 - i * 13}px,{120 + i * 23 % 120}px) rotateX(72deg) rotate({i * 47 % 50 - 25}deg)">{letter("", 300, STAMPS[i % 4])}</div>' for i in range(12))}'''

# 1 ---- cold open
S.append(f"""<section class="scene" data-scene="hook">{POSTCSS}{V2CSS}{HOOK_CSS}
<div class="hk" data-live="ahook" style="background:radial-gradient(1500px 800px at 50% 34%,#2f8078,#1c5753 50%,#0d2f30)"><div class="st3"><div class="w3">{WORLD}</div></div>
<div class="abub" style="position:absolute;right:90px;top:150px;opacity:0"><div class="bub" style="position:relative;color:#b3261e">“{rs(AI[80])}”<small>A small free AI adds 80 expenses</small></div></div>
<div class="tru" style="position:absolute;right:90px;top:390px;opacity:0"><div class="bub j" style="position:relative">{rs(TOTAL)}<small>The real total</small></div></div>
<div class="scr" style="position:absolute;right:90px;top:64px;opacity:0"><div class="bub j" style="position:relative;font-size:84px;padding:26px 54px"><span class="sn">0</span> / 80<small>notes sorted right</small></div></div>
<div class="hcap"><b>01</b><span></span></div>
<div class="hchips"><div class="chip y"><span class="ic">🦉</span>AI reads</div><div class="chip"><span class="ic">🧮</span>Excel adds</div><div class="chip y"><span class="ic">0</span>Free</div></div></div></section>""")
S.append(INTRO)

# 2 ---- what is free
plan_ = lambda y, t, p, w: card(70, y, 760, 150, f'<div style="display:flex;justify-content:space-between;align-items:center"><div><h3 style="font-size:40px">{t}</h3><p style="font-size:29px;margin-top:6px;color:#dbe6f5">{p}</p></div><span style="background:#3a2430;color:{RED};border-radius:14px;padding:14px 22px;font:800 29px Inter;white-space:nowrap">needs a plan</span></div>', g(0, w=w, fx="pop"), "padding:28px 36px")
way = lambda y, n, t, p, a: card(890, y, 960, 226, f'<div style="display:flex;gap:34px;align-items:center"><span style="flex:none;width:96px;height:96px;border-radius:50%;background:{GRN};color:#0c2a17;font:900 56px/96px Inter;text-align:center">{n}</span><div><h3 style="font-size:46px">{t}</h3><p style="font-size:32px;line-height:1.4;margin-top:10px;color:#eef3fb">{p}</p></div></div>', a, "padding:46px 44px")
S.append(f"""<section class="scene" data-scene="free">{prog()}{ch("FIRST, THE MONEY", "What is free?")}
{plan_(250, "Copilot in Excel", "Microsoft 365", "को-पायलट")}{plan_(420, "Gemini in Google Sheets", "Google AI or Workspace", "जेमिनाई")}{plan_(590, "Claude for Excel", "Claude Pro and higher", "क्लॉड का")}
<p style="position:absolute;left:70px;top:768px;width:760px;margin:0;font:500 29px/1.45 Inter;color:#b9c9e0" {g(0, w="प्लान", fx="pop", d=.3)}>Some office plans include Copilot in Excel. Ask your office.</p>{tag(70, 900, "Checked: 29 December 2026", g(0, w="प्लान", fx="pop"), "", 34)}
{way(250, 1, "ChatGPT for Excel", "An add-in, also for Google Sheets. Free plan: yes, with limits", g(1, w="ऐड-इन", fx="pop"))}{way(500, 2, "The file in a chat app", "ChatGPT or Claude, free plan, with limits", g(1, w="चैट ऐप", fx="pop"))}
{way(750, 3, "A model on your laptop", f"<span {g(2, w='बाहर', fx='pop')}>The file stays with you.</span> <span {g(2, w='टेस्ट', fx='pop')}>Our test: {fx(D['model'])}</span>", g(2, fx="pop"))}</section>""")

# 3 ---- the sheet
cell = lambda i: ["01/10/2026", "02 Oct 2026", "03/10/2026", "04-10-26", "05.10.2026", "06/10/2026"][i]
from openpyxl import load_workbook  # noqa: E402
raw = [[x if isinstance(x, str) else (f"{x:%d/%m/%Y}" if hasattr(x, "year") else x) for x in r] for r in load_workbook(PRO / "claims.xlsx").active.iter_rows(min_row=1, max_row=8, values_only=True)]
rows = [(raw[0], "", "background:#1f3b33")] + [([f'<b style="color:#ffcf6b;font-weight:700">{r[0]}</b>', r[1], f'<b style="color:#8ce0ff;font-weight:600">{r[2]}</b>', f'<b style="color:#ffcf6b;font-weight:700">{r[3]}</b>'], g(0, .1 + .12 * i, fx="pop"), "") for i, r in enumerate(raw[1:])]
S.append(f"""<section class="scene" data-scene="sheet">{prog()}{ch("THE JOB", "80 untidy expenses")}
{grid(70, 250, 1240, (1.3, .8, 2.75, 1.15), rows, "", 32, 66)}
{card(1350, 250, 500, 200, two("80 rows", "Oct to Dec, invented", "font-size:58px"), g(0, w="अस्सी", fx="pop"), "padding:40px 44px")}{card(1350, 480, 500, 170, two("5 ways", "to write a date", f"font-size:52px;color:#ffcf6b", 31), g(0, w="तारीख़", fx="pop"), "padding:30px 44px")}{card(1350, 680, 500, 170, two("5 ways", "to write rupees", f"font-size:52px;color:#ffcf6b", 31), g(0, w="रुपये", fx="pop"), "padding:30px 44px")}
{tag(70, 880, "Hindi and English mixed", g(1, w="हिंदी", fx="pop"), "b", 38)}<div class="bub" style="left:640px;top:862px;font-size:46px;padding:22px 40px" {g(1, w="बॉस", fx="pop")}>“How much did we spend on what?”<small>The boss</small></div></section>""")

# 4 ---- test 1
bar = lambda i, n: f'<div style="display:grid;grid-template-columns:270px 270px 330px 70px;align-items:center;height:84px;border-top:2px solid #2c4570;font:700 40px JB" {g(0 if n < 20 else 1, w={5: "पाँच नंबर", 10: "दस नंबर", 20: "अस्सी", 40: "अस्सी", 80: "छब्बीस"}[n], fx="pop", d=0 if n not in (20, 40) else .25 * (i - 2))}><span style="font-family:Inter;white-space:nowrap">{n} numbers</span><span style="color:#cfe0f5">{sum(c[3] for c in C[:n]):,}</span><span style="color:{GRN if AI[n] == sum(c[3] for c in C[:n]) else RED}">{AI[n]:,}</span><span>{"✅" if AI[n] == sum(c[3] for c in C[:n]) else "❌"}</span></div>'
S.append(f"""<section class="scene" data-scene="sum">{prog(1)}{ch("TEST 1", "“Add up these amounts”")}
{card(70, 250, 1060, 540, '<div style="display:grid;grid-template-columns:270px 270px 330px 70px;font:700 28px Inter;color:#9fb3cf;height:56px"><span>We gave</span><span>Real total</span><span>The AI said</span><span></span></div>' + "".join(bar(i, n) for i, n in enumerate((5, 10, 20, 40, 80))), g(0, fx="pop"), "padding:34px 48px")}
{birdbox(1500, 545, .95, "count", g(0, .2, fx="pop"))}<div class="bub" style="left:1190px;top:812px;font-size:52px;padding:20px 40px;color:#b3261e" {g(1, w="आधे से", fx="pop")}>“{rs(AI[80])}”<small>less than half of {rs(TOTAL)}</small></div>{tag(1190, 250, "Model: " + D["model"], g(0, .3, fx="pop"), "", 32)}
{card(70, 820, 520, 200, two("It does not count", "it picks the next likely word", "font-size:42px", 31), g(2, w="गिनता नहीं", fx="pop"), "padding:44px 40px")}{card(610, 820, 520, 200, two("🐍 Code can add", f'<span {g(2, w="पूछिए", fx="pop")}>Ask the app: “With code?”</span>', f"font-size:42px;color:{YEL}", 32), g(2, w="पाइथन", fx="pop"), "padding:44px 40px")}</section>""")

# 5 ---- who does what
arrow = lambda x, y, a, w=150: f'<svg style="position:absolute;left:{x}px;top:{y}px" width="{w}" height="70" viewBox="0 0 {w} 70" {a}><path d="M6 35H{w - 14}M{w - 42} 9L{w - 10} 35L{w - 42} 61" stroke="#ffd43b" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
S.append(f"""<section class="scene" data-scene="split">{prog()}{ch("THE PLAN", "Reading and counting are two jobs")}
<div style="position:absolute;left:250px;top:400px" {g(0, w="नोट", fx="pop")}>{letter("chai samosa, team meeting", 360, size=33)}</div>{arrow(470, 365, g(0, w="पढ़ेगा", fx="pop"))}{birdbox(830, 400, .62, "read", g(0, .1, fx="pop"))}{arrow(1030, 365, g(0, w="बताएगा", fx="pop"))}{card(1230, 320, 620, 160, two("Food", "one of 6 heads", f"font-size:56px;color:{GRN}", 31), g(0, w="खाना", fx="pop"), "padding:28px 44px")}
{card(70, 640, 360, 160, two("Rs. 1,250/-", "as typed", "font-family:JB;font-size:42px", 30), g(1, w="रुपये", fx="pop"), "padding:34px 40px")}{arrow(470, 685, g(1, w="साफ़", fx="pop"))}{card(660, 640, 360, 160, two("🐍 1250", "Python, fixed rules", "font-family:JB;font-size:46px", 30), g(1, w="साफ़", fx="pop"), "padding:32px 40px")}{arrow(1050, 685, g(1, w="जोड़", fx="pop"))}{card(1230, 640, 620, 160, two("=SUMIFS( … )", "Excel adds, live", f"font-family:JB;font-size:46px;color:{YEL}", 30), g(1, w="एक्सेल", fx="pop"), "padding:32px 44px")}
<div style="position:absolute;left:0;right:0;top:880px;text-align:center;font:900 62px 'Inter Display',Inter;letter-spacing:-1.5px" {g(1, w="फ़ॉर्मूले", fx="pop")}>AI reads. Python cleans. <span style="color:{YEL}">Excel counts.</span></div></section>""")

# 6 ---- python cleans
pair = lambda y, a, b, w, s=0, c=GRN: f'<div style="position:absolute;left:70px;top:{y}px;width:860px;display:grid;grid-template-columns:400px 90px 1fr;align-items:center;font:700 46px JB" {g(s, w=w, fx="pop")}><span style="background:#fdf3dc;color:#3a2a16;border-radius:12px;padding:16px 26px;text-align:center">{a}</span><span style="text-align:center;color:{YEL}">→</span><span style="color:{c}">{b}</span></div>'
S.append(f"""<section class="scene" data-scene="clean">{prog()}{ch("NO AI NEEDED", "Python cleans dates and rupees")}
{pair(250, "₹1,250", "1250", "निशान")}{pair(362, "Rs. 1,250/-", "1250", "कॉमा")}{pair(474, "1250/-", "1250", "स्लैश")}{pair(610, "03-10-26", "3 Oct 2026", "तारीख़")}{pair(722, "03.10.2026", "3 Oct 2026", "महीना")}{tag(990, 885, "an example", g(1, w="थ्री", fx="pop"), "b", 32)}
{editor(990, 250, 860, 345, "desk.py", [('m = re.fullmatch(', g(0)), ('    r"(₹|rs\\.?)?\\s*(\\d[\\d,]*)\\s*(/-)?",', g(0)), ('    text, re.I)', g(0)), ('if not m:', g(1, w="समझ न")), ('    return None   # do not guess', g(1, w="अंदाज़े"))], 31)}
<div style="position:absolute;left:990px;top:640px;width:860px;border-radius:18px;background:#fff2b3;color:#3a2a16;padding:38px 44px;box-sizing:border-box" {g(1, w="पीली", fx="pop")}><div style="display:grid;grid-template-columns:1fr 1fr 1fr;font:700 40px JB"><span>tea</span><span>about 300</span><span style="font-family:Inter;font-weight:900">Check</span></div></div>
{tag(990, 800, "You look at the yellow rows", g(1, w="आप देख", fx="pop"), "", 40)}{tag(70, 862, "Day first, the Indian way", g(0, w="भारत", fx="pop"), "b", 40)}</section>""")

# 7 ---- test 2
sorted_ = lambda i, t, h, w: f'<div style="position:absolute;left:70px;top:{250 + i * 180}px;width:1090px;height:170px" {g(0, w=w, fx="pop")}><div style="position:absolute;left:180px;top:85px">{letter(t, 300, STAMPS[i], size=29)}</div>{arrow(370, 50, "")}<div class="hole" style="left:570px;top:0;width:520px;height:156px"><b style="height:58px;font:800 40px/58px Inter">{h}</b><span style="position:absolute;right:26px;top:14px;font-size:56px">✅</span></div></div>'
S.append(f"""<section class="scene" data-scene="sort">{prog(2, (1,))}{ch("TEST 2", "“Which head is this note?”")}
{sorted_(0, "chai samosa, team meeting", "Food", "चाय समोसा")}{sorted_(1, "rickshaw bank gaya tha", "Travel", "रिक्शा")}{sorted_(2, "door lock new", "Repairs", "ताला")}
{birdbox(1500, 480, .8, "read", g(0, .1, fx="pop"))}
<div style="position:absolute;left:70px;top:812px;display:flex;gap:10px;font:800 25px Inter;white-space:nowrap" {g(1, w="छह ख़ाने", fx="pop")}>{"".join(f'<span style="background:#e7c069;color:#2d1a0a;border-radius:10px;padding:14px 15px">{h}</span>' for h in HOLES[:6])}<span style="background:{YEL};color:#10253f;border-radius:10px;padding:14px 15px;box-shadow:0 0 0 5px #fff" {g(1, w="चेक", fx="pop")}>Check?</span></div>
{card(1230, 700, 620, 320, f'<div style="font:900 128px/1 Inter Display,Inter;letter-spacing:-6px;color:{GRN}">{RIGHT} / 80</div><p style="font-size:36px;margin-top:22px;color:#eef3fb">notes sorted right</p>', g(1, w="सतहत्तर", fx="pop"), "padding:62px 48px;background:#17304f;z-index:3")}{tag(70, 930, "🔒 The AI gets only the Note column", g(1, w="भेजे", fx="pop"), "b", 40)}</section>""")

# 8 ---- three misses
W = {w[1]: w for w in D["wrong"]}
METRO = next(c for c in C if c[2] == "metro card recharge")
assert W["metro card recharge"][3] == "Phone and internet" and W["landline bill"][3] == W["calculator for accounts"][3] == "Check"
S.append(f"""<section class="scene" data-scene="miss">{prog(2, (1,))}{ch("TEST 2", "The three misses")}
<div style="position:absolute;left:250px;top:350px" {g(0, w="दो में", fx="pop")}>{letter("landline bill", 340, STAMPS[1], size=36)}</div><div style="position:absolute;left:250px;top:570px" {g(0, w="दो में", fx="pop", d=.3)}>{letter("calculator for accounts", 340, STAMPS[2], size=32)}</div>
{card(490, 300, 440, 330, f'<h3 style="font-size:66px;color:{YEL}">Check</h3><p style="font-size:34px;line-height:1.4;margin-top:18px;color:#eef3fb">“I am not sure.”<br>A good answer.</p>', g(0, w="चेक", fx="pop"), "padding:64px 46px")}
<div style="position:absolute;left:1220px;top:360px" {g(1, w="मेट्रो", fx="pop")}>{letter("metro card <u style=\'text-decoration-thickness:5px;text-decoration-color:#e2574c\'>recharge</u>", 460, STAMPS[0], size=44)}</div>{birdbox(1660, 395, .6, "count", g(1, .1, fx="pop"))}
<div class="bub" style="left:990px;top:528px;font-size:46px;padding:22px 40px;color:#b3261e" {g(1, w="फ़ोन के", fx="pop")}>“Phone and internet”<small>maybe one word fooled it</small></div>
{grid(70, 740, 1120, (1.15, .75, 2.1, .95, 1.2), [(["Date", "Name", "Note", "Amount", "Head"], "", "background:#1f3b33"), ([f"{METRO[0]:%d/%m/%Y}", METRO[1], METRO[2], METRO[3], f'<b {g(1, w="सही मद", fx="mark")} style="font-weight:800">Travel ▾</b>'], "", "")], g(1, w="शीट में", fx="pop"), 32, 72)}
{card(1230, 740, 620, 216, two("The total follows", "new head, new sum in Excel", f"font-size:46px;color:{GRN}", 33), g(1, w="अपने आप", fx="pop"), "padding:52px 44px")}</section>""")

# 9 ---- test 3
short = ["Total for Travel", "Claims above 1000", "Average for Food", "Food claimed by Kabir", "Travel in November", "Asha's biggest claim", "Who made the biggest claim", "How many different people", "Total on weekends", "Above 2000: ask the manager"]
silent = lambda x: not str(x["got"]).startswith("#")
def row10(i, x):
    a = g(0, w="पाँच सही", fx="pop", d=.12 * i) if x["ok"] else g(1, w="बाक़ी दो", fx="pop") if silent(x) else g(1, w="एरर", fx="pop", d=.12 * i)
    m = f'<b style="color:{GRN}">✅ right</b>' if x["ok"] else f'<b style="color:{RED}">❌ no error!</b>' if silent(x) else f'<b style="color:#ffcf6b">⚠️ {x["got"]}</b>'
    return f'<div style="display:grid;grid-template-columns:52px 1fr 230px;height:72px;align-items:center;border-top:2px solid #2c4570;font:600 32px Inter"><span style="color:#9fb3cf">{i + 1}</span><span>{short[i]}</span><span {a}>{m}</span></div>'
S.append(f"""<section class="scene" data-scene="formula">{prog(3, (1, 2))}{ch("TEST 3", "“Write me the formula”")}
{card(70, 250, 860, 770, "".join(row10(i, x) for i, x in enumerate(R0)), g(0, fx="pop"), "padding:22px 40px")}
{card(970, 250, 880, 190, f'<div style="display:flex;align-items:center;gap:34px"><div style="font:900 110px/1 Inter Display,Inter;letter-spacing:-5px;color:{YEL}">5 / 10</div><p style="margin:0;font-size:34px;line-height:1.35;color:#eef3fb">right at the first try</p></div>', g(0, w="पाँच सही", fx="pop"), "padding:38px 44px")}
{card(970, 470, 880, 262, f'<p style="margin:0;font:700 31px Inter;color:#9fb3cf">How many different people?</p><div style="font:700 42px JB;margin-top:12px;color:#fff">{html.escape(R0[7]["raw"])}</div><p style="font-size:40px;margin-top:18px"><b style="color:{RED}">79</b> &nbsp; <span style="color:#cfe0f5" {g(2, w="सिर्फ़ पाँच", fx="pop")}>real answer: <b style="color:{GRN}">5</b></span></p>', g(2, w="कितने", fx="pop"), "padding:34px 44px")}
{card(970, 758, 880, 262, f'<p style="margin:0;font:700 31px Inter;color:#9fb3cf">Above 2000: ask the manager</p><div style="font:700 36px JB;margin-top:14px;color:#fff;white-space:nowrap">=IF(<b style="color:{RED}">B2</b>&gt;2000,"Ask the manager","OK")</div><p style="font-size:36px;margin-top:20px" {g(2, w="रक़म की जगह", fx="pop")}><b style="color:{RED}">B</b> is the name. The amount is in <b style="color:{GRN}">D</b></p>', g(2, w="दो हज़ार", fx="pop"), "padding:34px 44px")}</section>""")

# 10 ---- the 6-row test
mini = [(["Date", "Name", "Note", "Amount", "Head"], "", "background:#1f3b33")] + [([f"{r[0]:%d/%m/%Y}", r[1], r[2], r[3], r[4]], g(0, w="छोटी शीट", fx="pop", d=.12 * i), "") for i, r in enumerate(MINI)]
step = lambda x, n, t, a, c=GRN: card(x, 734, 270, 156, f'<div style="font:900 62px/1 Inter Display,Inter;color:{c}">{n}</div><p style="font-size:27px;margin-top:10px;color:#dbe6f5">{t}</p>', a, "padding:20px 32px")
S.append(f"""<section class="scene" data-scene="six">{prog(4, (1, 2, 3))}{ch("THE CHECK", "The 6-row test")}
{grid(70, 250, 1010, (1.35, .9, .9, 1, 1), mini, "", 32, 58)}
{card(1120, 250, 730, 214, f'<p style="margin:0;font:700 31px Inter;color:#9fb3cf">How many different people?</p><p style="font-size:44px;margin-top:16px"><span {g(0, w="मन में", fx="pop")}>In your head: <b style="color:{GRN}">3</b></span><br><span {g(0, w="पहले वहाँ", fx="pop")}>The formula: <b style="color:{RED}">{R0[7]["mini"]}</b> ❌</span></p>', g(0, w="जिसका", fx="pop"), "padding:30px 44px")}
{card(1120, 490, 730, 224, f'<div style="display:flex;align-items:center;gap:32px"><div style="font:900 118px/1 Inter Display,Inter;letter-spacing:-5px;white-space:nowrap;color:{GRN}">5 / 5</div><p style="margin:0;font-size:35px;line-height:1.35;color:#eef3fb">wrong formulas caught in our test</p></div>', g(1, w="पाँचों", fx="pop"), "padding:52px 44px")}
{step(70, "5", "first try", g(1, w="ए-आई को", fx="pop"), YEL)}{arrow(352, 770, g(1, w="यह आया", fx="pop"), 86)}{step(440, "6", "told once", g(1, w="सही जवाब", fx="pop"), YEL)}{arrow(722, 770, g(1, w="दो बार", fx="pop"), 86)}{step(810, "7", "told twice", g(1, w="सात", fx="pop"))}
<div class="bub" style="left:1120px;top:738px;font-size:36px;padding:20px 36px" {g(1, w="यह आया", fx="pop")}>“It shows 5. The right answer is 3.”<small>send this back to the AI</small></div>
<div style="position:absolute;left:70px;top:912px;display:flex;align-items:center;gap:22px;font:800 40px JB;white-space:nowrap"><span style="background:#17304f;border-radius:14px;padding:22px 30px" {g(2, w="सम-इफ़ लिखा", fx="pop")}>SUMIF <em style="font:600 30px Inter;color:#b9c9e0">1 condition</em></span><span style="background:#17304f;border-radius:14px;padding:22px 30px;box-shadow:0 0 0 4px {YEL}" {g(2, w="दो शर्तें", fx="pop")}>SUMIF<b style="color:{YEL}">S</b> <em style="font:600 30px Inter;color:#b9c9e0">2 or more</em></span><span style="font-size:31px;color:#cfe0f5" {g(2, w="रक़म वाला", fx="pop")}>=SUMIFS(<b style="color:{YEL}">D2:D81</b>,B2:B81,"Kabir",E2:E81,"Food")</span></div></section>""")

# 11 ---- the finished sheet (after the three notes were put right by hand)
tot = {h: sum(c[3] for c in C if c[4] == h) for h in HOLES[:6]}
cnt = Counter(c[4] for c in C)
res = [(["Head", "Total", "Claims"], "", "background:#1f3b33")] + [([h, f"{tot[h]:,}", cnt[h]], g(0, w="हर मद", fx="pop", d=.12 * i), "") for i, h in enumerate(HOLES[:6])] + [(["Check", "0", "0"], g(0, w="हर मद", fx="pop", d=.8), "color:#ffe08a"), (["All heads", f"{TOTAL:,}", "80"], g(0, w="सब मदों", fx="pop"), "font-weight:800"), (["All rows", f"{TOTAL:,}", "80"], g(0, w="सब लाइनों", fx="pop"), "font-weight:800"), (["Not a number", "0", "amounts"], g(0, w="सब लाइनों", fx="pop", d=.4), "color:#ffe08a"), (["Same?", '<b style="color:#58c17c;font-weight:900">OK</b>', '<b style="color:#58c17c;font-weight:900">OK</b>'], g(1, w="ओके", fx="pop"), "")]
S.append(f"""<section class="scene" data-scene="result">{prog(4, (1, 2, 3))}{ch("THE RESULT", "Every rupee has a head")}
{grid(70, 250, 900, (1.7, 1, .8), res, "", 33, 60)}
<div data-live="amach" style="position:absolute;left:1430px;top:470px" {g(0, .1, fx="pop")}>{machine(.7)}</div>
{card(1010, 850, 410, 170, two("OK or CHECK", "CHECK = unread amount", f"font-size:42px;color:{GRN}", 28), g(1, w="चेक लिखा", fx="pop"), "padding:36px 40px")}{card(1440, 850, 410, 170, two("🔒 A new file", "yours stays as it was", "font-size:44px", 32), g(1, w="असली फ़ाइल", fx="pop"), "padding:36px 40px")}</section>""")

# 12 ---- cinematic
S.append(f"""<section class="scene" data-scene="demo">{V2CSS}{prog(None, (1, 2, 3, 4))}{ch("ONE NIGHT", "At the post office")}
<div class="cine" data-live="acine" style="background:radial-gradient(1500px 800px at 50% 34%,#2f8078,#1c5753 50%,#0d2f30)"><div class="st3"><div class="w3">{WORLD}</div></div><div class="capt" style="z-index:32"><b>01</b><span></span></div></div></section>""")

# 13 ---- repo
S.append(f"""<section class="scene" data-scene="repo">{prog(None, (1, 2, 3, 4))}{ch("THE CODE", "Free on GitHub")}
<div class="gh" style="left:70px;top:250px;width:1060px;height:440px" {g(0, fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} projects / <b>expense-desk</b></div>{"".join(f'<div class="row" style="font-size:28px;padding:17px 28px" {g(0, w=w) if w else ""}><span>📄 {a}</span><span>{b}</span></div>' for a, b, w in (("make_claims.py", "the 80 expenses", "शीट"), ("desk.py", "AI reads, Excel adds", "पाइथन टूल"), ("tests/asks.py", "10 questions, 6 test rows", "सवाल"), ("tests/real_run.json", "every answer of the AI", "रिकॉर्ड"), ("README.md", "step by step", None)))}</div>
{card(1170, 250, 680, 440, f'<h3 style="font-size:44px">Our test</h3><p style="font-size:33px;line-height:1.7;margin-top:18px;color:#eef3fb">29 December 2026<br>{fx(D["model"])}, 3.3 GB<br>no graphics card<br>formulas run in LibreOffice</p>', g(1, w="नतीजे", fx="pop"), "padding:46px 48px")}
{term(70, 725, 1060, 290, "Terminal", [tl(PS + "ollama pull " + D["model"], typed(0, w="गिटहब", n=26)), tl(PS + "python make_claims.py", typed(0, w="फ़्री है", n=22)), tl(PS + "python desk.py claims.xlsx", typed(0, w="लिंक", n=26))], g(0, w="गिटहब", fx="pop"), 38)}{card(1170, 725, 680, 290, two("Another AI,<br>other numbers", "The 6-row test stays the same", f"font-size:48px;line-height:1.2;color:{YEL}", 34), g(1, w="दूसरा", fx="pop"), "padding:52px 48px")}</section>""")

# 14 + 15 ---- challenge, outro
S.append(f"""<section class="scene" data-scene="challenge">{prog(None, (1, 2, 3, 4))}{ch("YOUR TURN", "Test your own AI")}
{card(70, 250, 1140, 330, f'<p style="margin:0;font:800 34px Inter;color:#9fb3cf">1</p><h3 style="font-size:56px;margin-top:10px">Give it the 80 numbers</h3><p style="font-size:44px;margin-top:22px;color:#eef3fb" {g(0, w="असली जोड़", fx="pop")}>The real total: <b style="font-family:JB;color:{GRN}">{TOTAL}</b></p>', g(0, w="अस्सी", fx="pop"), "padding:44px 54px")}
{card(70, 620, 1140, 330, f'<p style="margin:0;font:800 34px Inter;color:#9fb3cf">2</p><h3 style="font-size:56px;margin-top:10px">Ask for the 10 formulas</h3><p style="font-size:44px;margin-top:22px;color:#eef3fb" {g(1, w="कमेंट", fx="pop")}>💬 How many of 10 were right?</p>', g(1, w="दस सवालों", fx="pop"), "padding:44px 54px")}{birdbox(1540, 600, 1.15, "look", g(0, .1, fx="pop"))}</section>""")
S.append(f"""<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:280px;width:1660px;font-size:74px" {g(0, w="भरोसे से")}>“A sure answer is not always a right answer.</div><div class="quote" style="left:130px;top:470px;width:1660px;color:#ffd43b;font-size:74px" {g(0, w="जाँच के बाद")}>Trust it after you check it.”</div>
{card(130, 770, 1000, 150, '<p style="margin:0">Ideas for later</p><h3>Business automation for freelancers</h3>', g(1, .1, fx="pop"), "padding:22px 30px")}<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div></section>""")

JS = "(function(){" + POSTJS + "const POS=" + json.dumps(POS) + ",TOTAL=" + str(TOTAL) + ",WRONG=" + str(AI[80]) + ";" + r"""
const cl=(x)=>Math.max(0,Math.min(1,x)),eo=(x)=>1-Math.pow(1-cl(x),3),io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},sm=(a,b,x)=>cl((x-a)/(b-a));
const back=(x)=>{x=cl(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const cam=(K,t)=>{let c=K[0][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];c={};for(const k in A)c[k]=A[k]+(B[k]-A[k])*u;}if(t>=K[K.length-1][0])c=K[K.length-1][1];return c;};
const place=(w,c,t)=>{const q=Math.sin(t*.7)*.5;w.style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+q*.3}deg) rotateY(${c.yaw+q}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;};
const cap=(e,list,at,t,on)=>{let i=0;at.forEach((x,k)=>{if(t>=x)i=k});e.querySelector('b').textContent='0'+(i+1);e.querySelector('span').textContent=list[i];const q=t-at[i];e.style.opacity=on*cl(q/.35);e.style.transform=`translateX(${(1-eo(q/.5))*-30}px)`;};
const V=(x,y,z,d,yaw,pitch)=>({x,y,z,d,yaw,pitch}),OX=-1150,MX=1190;
// n letters have left, one every "every" seconds after t0. They rise from the pile, pass the owl's beak and land in their hole.
function world(el,t,t0,every,mode,num,roll,amt){
 const o=el.querySelector('.ow');o.style.transform=`translate3d(${OX}px,${235+Math.sin(t*1.6)*8}px,60px)`;owlLife(el,t,mode);
 const m=el.querySelector('.mc');m.style.transform=`translate3d(${MX}px,170px,40px)`;show(m,num,roll,t);m.querySelector('.lev').style.transform=`rotate(${roll?Math.abs(Math.sin(t*5))*70:0}deg)`;
 let got=[0,0,0,0,0,0,0];
 el.querySelectorAll('.lt').forEach((l,i)=>{const h=+l.dataset.h,u=(t-t0-i*every)/1.5;if(u>=1)got[h]++;if(u<=0||u>=1){l.style.opacity=0;return;}
  const a=io(cl(u/.42)),b=io(cl((u-.42)/.58)),[hx,hy]=POS[h],x0=OX+140,y0=400,x1=OX+430,y1=40,x=u<.42?x0+(x1-x0)*a:x1+(hx-x1)*b,y=u<.42?y0+(y1-y0)*a:y1+(hy+10-y1)*b-Math.sin(b*Math.PI)*170,z=u<.42?330:330-750*b;
  l.style.opacity=u>.95?(1-u)/.05:1;l.style.transform=`translate3d(${x}px,${y}px,${z}px) rotate(${Math.sin(u*7+i)*9*(1-b)}deg) scale(${1-.45*b})`;});
 el.querySelectorAll('.hole').forEach((x,i)=>{const n=i===6?Math.min(2,got[i]*2):got[i]*4+(amt||0);const k=x.querySelector('.in');if(k.dataset.n!=n){k.dataset.n=n;let s='';for(let j=0;j<Math.min(n,9);j++)s+=`<i style="left:${j*30}px;height:${120+(j*37+i*23)%60}px;transform:rotate(${(j*13+i*7)%9-4}deg)"></i>`;k.innerHTML=s;}
  if(i===6)x.style.filter=mode==='check'?`brightness(${1.3+.5*Math.sin(t*7)})`:'none';});
 el.querySelectorAll('.pl').forEach((l,i)=>{l.style.opacity=1-sm(t0+(11-i)*every,t0+(11-i)*every+.2,t);});
 const hm=el.querySelector('.hm'),hh=el.querySelector('.hh');hm.style.transform=`rotate(${t*60}deg)`;hh.style.transform=`rotate(${300+t*5}deg)`;}
window.LIVE.aowl=function(el,t){owlLife(el,t,el.dataset.mode);};
window.LIVE.amach=function(el,t,s){const a=s.steps[0]+.4,b=s.steps[0]+s.lens[0]*.45,r=t<b;show(el,r?0:TOTAL,r&&t>a,t);el.querySelector('.lev').style.transform=`rotate(${r&&t>a?Math.abs(Math.sin(t*5))*70:0}deg)`;};
window.LIVE.ahook=function(el,t,s){
 const st=s.steps,L=s.lens,q=(x)=>el.querySelector(x),b=st[1],e=st[2],hit=st[0]+L[0]*.42,out=b-.25;
 const n=t<hit?WRONG*eo(t/hit):WRONG,mode=t<b?'count':t<e?'read':'look',sorted=Math.round(77*eo(sm(b+.5,b+L[1]*.86,t)));
 world(el,t,b+.1,.34,mode,t<e?0:TOTAL,t>e+.2&&t<e+1.6,t>e?5:0);
 const pop=(x,on,off)=>{const v=back(sm(on,on+.45,t));x.style.opacity=sm(on,on+.15,t)*(1-sm(off,off+.25,t));x.style.transform=`scale(${.7+.3*v})`;};
 pop(q('.abub'),.25,out);pop(q('.tru'),hit,out);pop(q('.scr'),b+.25,e-.1);q('.sn').textContent=sorted;q('.abub .bub').firstChild.textContent='“₹'+Math.round(n).toLocaleString('en-IN')+'”';
 place(q('.w3'),cam([[0,V(OX+380,150,0,-90,-16,-2)],[hit,V(OX+430,140,0,-230,-9,-1)],[b-.2,V(OX+440,150,0,-260,-6,-1)],[b+1,V(-240,-20,-200,420,9,3)],[e-.2,V(60,-60,-200,240,-5,2)],[e+1.4,V(20,40,-100,1180,-9,-3)],[s.dur+1,V(20,30,-100,980,7,-4)]],t),t);
 cap(q('.hcap'),['The AI counts','The AI reads','Two jobs, two workers'],[.3,b+.1,e+.2],t,1-sm(e+3.6,e+4,t));
 el.querySelectorAll('.hchips .chip').forEach((c,i)=>{const at=e+L[2]*[.12,.2,.86][i],v=back(sm(at,at+.4,t));c.style.opacity=sm(at,at+.2,t);c.style.transform=`translateY(${(1-v)*40}px)`;});
};
window.LIVE.acine=function(el,t,s){
 const st=s.steps,L=s.lens,on=sm(.05,.7,t),q=(x)=>el.querySelector(x),a=st[1],b=st[2],c=st[3],d=st[4];el.style.opacity=on;
 const roll=t>c+.4&&t<c+L[3]*.85;world(el,t,a-.5,.3,t<a?'look':t<b?'read':t<c?'check':'look',t<c+L[3]*.85?0:TOTAL,roll,t>c?4:0);if(t>=b&&t<c)owlLife(el,t,'count');
 place(q('.w3'),cam([[0,V(OX-60,470,120,-420,22,10)],[a-.3,V(OX+60,380,120,-260,8,4)],[a+.8,V(OX+420,130,40,-160,-14,0)],[b-.2,V(-330,-120,-250,60,-6,2)],[b+.7,V(180,40,-420,-330,8,0)],[c-.15,V(180,50,-420,-420,-3,0)],[c+.8,V(MX-20,20,40,-160,16,2)],[d-.1,V(MX-40,0,40,-260,7,1)],[d+1.3,V(20,40,-100,1150,-8,-3)],[s.dur+.5,V(20,30,-100,940,4,-3)]],t),t);
 cap(q('.capt'),['80 letters on the desk','The owl reads','Not sure? The yellow hole','The machine adds','You check'],[.3,a,b,c,d+.2],t,on);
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
(HERE / "templates" / "pfa_ai_excel.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S))
