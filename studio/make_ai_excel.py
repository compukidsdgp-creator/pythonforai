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

from screens import SCRCSS, SCRJS, Player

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

P = Player("pfa_ai_excel", {k: [val(x) for x in v] for k, v in SAY.items()})
LOG = P.log
assert LOG["same_as_test"] == 80 and LOG["metro"][1] == "Phone and internet" and [r[4] for r in LOG["own"]] == ["Rent and light", "Stock", "Transport", "Rent and light", "Staff", "Stock", "Staff", "Check"]
PA = [l.split("| ")[1] for l in LOG["prompt_answer"].split("\n")]
assert PA == ["Food", "Travel", "Stationery", "Courier", "Phone and internet", "Stationery", "Phone and internet", "Repairs", "Food", "Check"]
FULL, SHEET = [0, 0, 1280], [0, 60, 830]
side = lambda y, h, t, p, a, c=YEL, q=33: card(1290, y, 560, h, f'<h3 style="font-size:46px;line-height:1.2;color:{c}">{t}</h3><p style="font-size:{q}px;line-height:1.3;margin-top:12px">{p}</p>', a, "padding:28px 38px")
W_ = dict(x=70, y=235, w=1170, h=700)
TT = "claims-sorted.xlsx · opened in LibreOffice Calc, free"

S.append(f"""<section class="scene" data-scene="live">{SCRCSS}{ch("THE REAL SHEET", "See it work")}
{P.show("live", **W_, keys=[(0, None, 0, "claims", FULL, None), (0, "तारीख़", 0, "claims", [0, 60, 560], None), (0, "रुपये भी", 0, "claims", [130, 60, 560], None), (1, "नई शीट", 0, "clean", SHEET, None), (1, "हर ख़र्च", 0, "clean", [240, 60, 600], None), (2, None, 0, "summary_before", [0, 60, 620], None), (2, "दो लाइनें", 0, "clean", [0, 60, 830], None), (2, "और एक जगह", 0, "metro", SHEET, None)], a=g(0, .05, fx="pop"), title=TT)}
{side(235, 210, "80 expenses", "5 ways to write a date, 5 ways to write rupees", g(0, w="अस्सी", fx="pop"))}
{term(1290, 470, 560, 230, "terminal", [tl(PS + "python desk.py claims.xlsx", g(1, w="एक कमांड")), tl("80 of 80 notes read", g(1, w="दो मिनट")), tl(f"{LOG['run_s']} seconds", g(1, w="दो मिनट", d=.5), "ok")], g(1, .05, fx="pop"), 28)}
{side(725, 210, "A total for each head", "by formula, not by AI", g(2, w="जोड़", fx="pop"), GRN)}{tag(90, 955, "🟡 Why are two rows yellow?", g(2, w="दो लाइनें", fx="pop"), "", 38)}{tag(700, 955, "Where is the AI wrong?", g(2, w="चुपचाप", fx="pop"), "b", 38)}</section>""")



# 4 ---- test 1
bar = lambda i, n: f'<div style="display:grid;grid-template-columns:270px 270px 330px 70px;align-items:center;height:84px;border-top:2px solid #2c4570;font:700 40px JB" {g(0 if n < 20 else 1, w={5: "पाँच नंबर", 10: "दस नंबर", 20: "अस्सी", 40: "अस्सी", 80: "छब्बीस"}[n], fx="pop", d=0 if n not in (20, 40) else .25 * (i - 2))}><span style="font-family:Inter;white-space:nowrap">{n} numbers</span><span style="color:#cfe0f5">{sum(c[3] for c in C[:n]):,}</span><span style="color:{GRN if AI[n] == sum(c[3] for c in C[:n]) else RED}">{AI[n]:,}</span><span>{"✅" if AI[n] == sum(c[3] for c in C[:n]) else "❌"}</span></div>'

S.append(f"""<section class="scene" data-scene="sum">{ch("A REAL MISTAKE", "“Add up these amounts”")}
{card(70, 250, 1060, 540, '<div style="display:grid;grid-template-columns:270px 270px 330px 70px;font:700 28px Inter;color:#9fb3cf;height:56px"><span>We gave</span><span>Real total</span><span>The AI said</span><span></span></div>' + "".join(bar(i, n) for i, n in enumerate((5, 10, 20, 40, 80))), g(0, fx="pop"), "padding:34px 48px")}
{birdbox(1500, 545, .95, "count", g(0, .2, fx="pop"))}<div class="bub" style="left:1190px;top:812px;font-size:52px;padding:20px 40px;color:#b3261e" {g(1, w="आधे से", fx="pop")}>“{rs(AI[80])}”<small>less than half of {rs(TOTAL)}</small></div>{tag(1190, 250, "Model: " + D["model"], g(0, .3, fx="pop"), "", 32)}
{card(70, 820, 520, 200, two("It does not count", "it picks the next likely word", "font-size:42px", 31), g(2, w="गिनता नहीं", fx="pop"), "padding:44px 40px")}{card(610, 820, 520, 200, two("🐍 Code can add", f'<span {g(2, w="पूछिए", fx="pop")}>Ask the app: “With code?”</span>', f"font-size:42px;color:{YEL}", 32), g(2, w="पाइथन", fx="pop"), "padding:44px 40px")}</section>""")
why = lambda i, s, ic, t, p, bad, w, w2, c: card(70 + i * 455, 250, 415, 640, f'<div style="display:flex;justify-content:space-between;align-items:center"><div style="width:86px;height:86px;border-radius:50%;background:{c};color:#10253f;font:900 50px/86px Inter;text-align:center">{i + 1}</div><span style="font-size:76px">{ic}</span></div><h3 style="font-size:48px;line-height:1.15;margin-top:26px">{t}</h3><p style="font-size:34px;line-height:1.35;margin-top:16px;color:#dbe6f5">{p}</p><div style="position:absolute;left:30px;right:30px;bottom:34px;border-radius:14px;background:#17304f;color:#eef3fb;font:600 30px/1.35 Inter;padding:22px 24px;box-shadow:inset 0 0 0 2px {c}" {g(s, w=w2, fx="pop")}><b>Why:</b> {bad}</div>', g(s, w=w, fx="pop"), "padding:40px 34px")
S.append(f"""<section class="scene" data-scene="split">{ch("THE WORKFLOW", "Four steps, and why")}
{why(0, 0, "🦉", "AI reads", "the note, and picks a head", "this takes a person the most time", "ए-आई सिर्फ़", "सबसे ज़्यादा", "#7ee7ff")}{why(1, 1, "🐍", "Python cleans", "dates and rupees", "fixed rules, the same every time", "दूसरा", "पक्के नियमों", GRN)}{why(2, 1, "🧮", "Excel adds", "with SUMIFS", "a formula never guesses", "तीसरा", "अंदाज़ा", YEL)}{why(3, 2, "👀", "You check", "the yellow rows first, then the rest", "the AI can also be wrong quietly", "चौथा", "बाक़ी पर", "#ff9ec4")}
{tag(70, 935, "🟡 Yellow = “I am not sure”", g(2, w="पक्का नहीं", fx="pop"), "", 40)}</section>""")

cmd = lambda x, y, w, n, c, t, a, size=36: f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px" {a}><div style="position:absolute;left:-14px;top:-22px;width:74px;height:74px;border-radius:50%;background:{YEL};color:#10253f;font:900 42px/74px Inter;text-align:center;z-index:9">{n}</div><div class="win term" style="position:relative;left:0;top:0;width:{w}px;height:112px"><div class="body" style="font-size:{size}px;line-height:1.5;padding:28px 12px 0 84px;white-space:nowrap">{PS}{c}</div></div><div style="font:600 31px Inter;color:#cfe0f5;margin:8px 0 0 24px">{t}</div></div>'
S.append(f"""<section class="scene" data-scene="install">{ch("SET IT UP", "Four commands")}
{card(70, 240, 860, 180, two("🐍 Python 3.10 or newer", "python.org · free", "font-size:44px", 34), g(0, w="पाइथन", fx="pop"), "padding:38px 46px")}{card(990, 240, 860, 180, two("🦙 Ollama", f"<span>ollama.com · free</span> <span {g(0, w='बाहर', fx='pop')}>· 🔒 local</span> <span {g(0, w='खुला', fx='pop')}>· keep it open</span>", "font-size:44px", 33), g(0, w="ओलामा", fx="pop"), "padding:38px 46px")}
<div class="gh" style="left:70px;top:450px;width:1780px;height:160px" {g(1, .1, fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} pythonforai / projects / <b>expense-desk</b></div><div style="display:flex;gap:36px;align-items:center;padding:16px 34px;font:700 34px Inter;color:#e6edf3"><span style="background:#238636;border-radius:10px;padding:12px 26px">Code ▾ Download ZIP</span><span {g(1, w="ज़िप", fx="pop")}>→ unzip → <b style="color:{YEL}">projects / expense-desk</b> → open a terminal there</span></div></div>
{cmd(84, 670, 820, 1, "pip install -r requirements.txt", "libraries = ready-made code", g(2, w="पहली", fx="pop"), 34)}{cmd(1004, 670, 846, 2, "ollama pull qwen3.5:4b", "the AI model, 3.3 GB", g(2, w="दूसरी", fx="pop"))}{cmd(84, 870, 820, 3, "python make_claims.py", "the practice sheet, 80 rows", g(2, w="तीसरी", fx="pop"))}{cmd(1004, 870, 846, 4, "python desk.py claims.xlsx", "→ open claims-sorted.xlsx", g(2, w="चौथी", fx="pop"))}{tag(1480, 985, "📂 open this one", g(2, w="सॉर्टेड", fx="pop"), "", 32)}</section>""")

PT = (PRO / "prompt.md").read_text(encoding="utf-8").strip().split("\n")
pl = lambda i: "background:#ffd43b33;border-radius:6px" if i else ""
rows_ = "".join(f'<div style="display:grid;grid-template-columns:1fr 330px;gap:20px;font:600 30px/52px Inter;border-top:2px solid #2c4570" {g(1, w="छोटे मॉडल", fx="pop", d=round(.18 * i, 2))}><span style="color:#cfe0f5">{n}</span><b style="color:{YEL if a == "Check" else GRN}">{a}{" 🟡" if a == "Check" else ""}</b></div>' for i, (n, a) in enumerate(zip(LOG["prompt_notes"], PA)))
S.append(f"""<section class="scene" data-scene="prompt">{ch("NO PYTHON? NO PROBLEM", "The prompt to copy")}
<div class="win term" style="left:70px;top:240px;width:950px;height:690px" {g(0, .05, fx="pop")}><div class="bar"><i></i><i></i><i></i><span class="nm">prompt.md · in the free code</span></div><div class="body" style="font:500 25px/1.52 Inter;white-space:pre-wrap;padding:20px 30px">{html.escape(PT[0])}
<span style="display:block;{pl(1)}" {g(0, w="छह मदें", fx="mark")}>{html.escape(chr(10).join(PT[2:9]))}</span><span style="display:block;margin-top:14px" {g(0, w="पक्का न हो", fx="mark")}><b style="color:{YEL}">{html.escape(PT[10])}</b></span><span style="display:block" {g(0, w="जोड़ना मना", fx="mark")}><b style="color:{RED}">{html.escape(PT[11])}</b></span>
{html.escape(PT[13])}
<b style="color:#7ee7ff" {g(1, w="नोट चिपकाइए", fx="pop")}>1. pizza, project night
2. cab airport drop late night …</b></div></div>
{tag(1080, 260, "Works in any free chat app", g(0, w="फ़्री चैट", fx="pop", until=1), "b", 44)}{tag(1080, 360, "3 things make it safe", g(0, w="तीन बातें", fx="pop", until=1), "", 44)}
{card(1060, 240, 790, 690, '<h3 style="font-size:40px;margin-bottom:14px">Our run, ten notes</h3>' + rows_, g(1, .1, fx="pop", until=2), "padding:34px 40px")}
{tag(90, 955, "🔒 Only the notes. No names, no amounts", g(1, w="नाम और", fx="pop"), "b", 38)}{tag(1560, 955, "🟡 You decide", g(1, w="ख़ुद कहा", fx="pop", until=2), "b", 34)}{tag(1080, 955, "Tested with our small model", g(1, w="नौ सही", fx="pop", until=2), "", 34)}
{card(1060, 240, 790, 330, f'<p style="margin:0;font:700 32px Inter;color:#9fb3cf">Now Excel adds: the total for Food</p><div style="font:800 44px JB;margin-top:26px;white-space:nowrap">=SUMIF(<span style="color:#7ee7ff" {g(2, w="पहले मद", fx="mark")}>E:E</span>,<span style="color:{YEL}" {g(2, w="मद का नाम", fx="mark")}>"Food"</span>,<span style="color:{GRN}" {g(2, w="आख़िर में", fx="mark")}>D:D</span>)</div><p style="font-size:31px;margin-top:26px;color:#dbe6f5"><b style="color:#7ee7ff">heads</b> · <b style="color:{YEL}">name</b> · <b style="color:{GRN}">amounts as numbers</b></p>', g(2, w="फ़ॉर्मूला", fx="pop"), "padding:44px 46px")}
{card(1060, 600, 790, 330, f'<p style="margin:0;font:700 32px Inter;color:#9fb3cf">AI inside the sheet?</p><p style="font-size:35px;line-height:1.55;margin-top:16px"><b style="color:{GRN}">✅ ChatGPT for Excel</b>: Free plan, with limits<br><b style="color:{RED}">Copilot</b>, <b style="color:{RED}">Gemini in Sheets</b>: need a plan</p>', g(2, w="आख़िर में", d=1.2, fx="pop"), "padding:44px 46px")}{tag(1080, 955, "Checked on 29 December 2026", g(2, w="आख़िर में", d=1.6, fx="pop"), "", 34)}</section>""")

S.append(f"""<section class="scene" data-scene="sort">{ch("THE RESULT", "77 of 80, and one trap")}
{P.show("sort", **W_, keys=[(0, None, 0, "clean", SHEET, None), (0, "दो पर", 0, "clean", [0, 60, 830], None), (0, "पीली", 0, "clean", [150, 100, 660], None), (1, None, 0, "metro", SHEET, None), (1, "मेट्रो", 0, "metro", [140, 110, 520], None), (2, "यहाँ सही", .2, "metro", None, [709, 243]), (2, "ट्रैवल", .1, "metro_fixed", None, None), (2, "अब जोड़", 0, "summary_before", [0, 60, 560], None), (2, "ट्रैवल बढ़", .2, "summary", None, None), (2, "इसीलिए", 0, "summary_formula", [0, 40, 660], None)], a=g(0, .05, fx="pop"), title=TT)}
{card(1290, 235, 560, 210, f'<div style="font:900 100px/1 Inter Display,Inter;letter-spacing:-4px;color:{GRN}">{RIGHT} / 80</div><p style="font-size:33px;margin-top:14px">heads right</p>', g(0, w="सतहत्तर", fx="pop"), "padding:32px 40px")}{side(470, 200, "🟡 2 × Check", "“I am not sure.” A good answer", g(0, w="अच्छी बात", fx="pop"))}{side(695, 240, "metro card recharge", "the AI: Phone and internet ✗", g(1, w="फ़ोन के", fx="pop", until=2), RED)}
{card(1290, 695, 560, 240, f'<div style="font:700 37px/1.7 JB"><span {g(2, w="ट्रैवल बढ़", fx="pop")}>Travel <s style="opacity:.6">13,650</s> <b style="color:{GRN}">13,821</b></span><br><span {g(2, w="घट गया", fx="pop")}>Phone  <s style="opacity:.6">5,609</s> <b style="color:{YEL}">5,438</b></span></div>', g(2, w="अब जोड़", fx="pop"), "padding:44px 38px")}{tag(90, 955, "Not yellow, and still wrong", g(1, w="चुपचाप", fx="pop", until=2), "", 42)}{tag(90, 955, "Correct one cell, and every total follows", g(2, w="अपने आप", fx="pop"), "b", 38)}</section>""")



# 9 ---- test 3
short = ["Total for Travel", "Claims above 1000", "Average for Food", "Food claimed by Kabir", "Travel in November", "Asha's biggest claim", "Who made the biggest claim", "How many different people", "Total on weekends", "Above 2000: ask the manager"]
silent = lambda x: not str(x["got"]).startswith("#")
def row10(i, x):
    a = g(0, w="पाँच सही", fx="pop", d=.12 * i) if x["ok"] else g(1, w="बाक़ी दो", fx="pop") if silent(x) else g(1, w="एरर", fx="pop", d=.12 * i)
    m = f'<b style="color:{GRN}">✅ right</b>' if x["ok"] else f'<b style="color:{RED}">❌ no error!</b>' if silent(x) else f'<b style="color:#ffcf6b">⚠️ {x["got"]}</b>'
    return f'<div style="display:grid;grid-template-columns:52px 1fr 230px;height:72px;align-items:center;border-top:2px solid #2c4570;font:600 32px Inter"><span style="color:#9fb3cf">{i + 1}</span><span>{short[i]}</span><span {a}>{m}</span></div>'

S.append(f"""<section class="scene" data-scene="formula">{ch("THE SECOND TRAP", "“Write me the formula”")}
{card(70, 250, 860, 770, "".join(row10(i, x) for i, x in enumerate(R0)), g(0, fx="pop"), "padding:22px 40px")}
{card(970, 250, 880, 190, f'<div style="display:flex;align-items:center;gap:34px"><div style="font:900 110px/1 Inter Display,Inter;letter-spacing:-5px;color:{YEL}">5 / 10</div><p style="margin:0;font-size:34px;line-height:1.35;color:#eef3fb">right at the first try</p></div>', g(0, w="पाँच सही", fx="pop"), "padding:38px 44px")}
{card(970, 470, 880, 262, f'<p style="margin:0;font:700 31px Inter;color:#9fb3cf">How many different people?</p><div style="font:700 42px JB;margin-top:12px;color:#fff">{html.escape(R0[7]["raw"])}</div><p style="font-size:40px;margin-top:18px"><b style="color:{RED}">79</b> &nbsp; <span style="color:#cfe0f5" {g(2, w="सिर्फ़ पाँच", fx="pop")}>real answer: <b style="color:{GRN}">5</b></span></p>', g(2, w="कितने", fx="pop"), "padding:34px 44px")}
{card(970, 758, 880, 262, f'<p style="margin:0;font:700 31px Inter;color:#9fb3cf">Above 2000: ask the manager</p><div style="font:700 36px JB;margin-top:14px;color:#fff;white-space:nowrap">=IF(<b style="color:{RED}">B2</b>&gt;2000,"Ask the manager","OK")</div><p style="font-size:36px;margin-top:20px" {g(2, w="रक़म की जगह", fx="pop")}><b style="color:{RED}">B</b> is the name. The amount is in <b style="color:{GRN}">D</b></p>', g(2, w="दो हज़ार", fx="pop"), "padding:34px 44px")}</section>""")
S.append(f"""<section class="scene" data-scene="six">{ch("THE CHECK", "The 6-row test")}
{P.show("six", **W_, keys=[(0, None, 0, "six", [0, 60, 860], None), (0, "फ़ॉर्मूला चलाया", 0, "six_wrong_typed", [0, 60, 860], None), (0, "आया पाँच", 0, "six_wrong", None, None), (1, None, .4, "six_wrong", [380, 60, 520], None), (1, "फिर ए-आई", 0, "six_wrong", [0, 60, 860], None), (2, "दो शर्तें", 0, "six_sumifs_typed", [0, 60, 860], None), (2, "रक़म वाला", 0, "six_sumifs_typed", [430, 60, 480], None), (2, "कबीर", 0, "six_sumifs", [0, 60, 860], None)], a=g(0, .05, fx="pop"), title=TT)}
{card(1290, 235, 560, 220, f'<p style="margin:0;font:700 31px Inter;color:#9fb3cf">How many different people?</p><p style="font-size:44px;line-height:1.45;margin-top:12px"><span {g(0, w="तीन लोग", fx="pop")}>In your head: <b style="color:{GRN}">3</b></span><br><span {g(0, w="आया पाँच", fx="pop")}>The formula: <b style="color:{RED}">5</b> ❌</span></p>', g(0, w="मन में", fx="pop"), "padding:28px 40px")}
{card(1290, 480, 560, 190, f'<div style="font:900 84px/1 Inter Display,Inter;color:{GRN}">5 / 5</div><p style="font-size:32px;margin-top:12px">wrong formulas caught</p>', g(1, w="पाँचों", fx="pop"), "padding:30px 40px")}{card(1290, 695, 560, 240, f'<p style="margin:0;font:700 36px/1.4 Inter">“It shows 5.<br>The right answer is 3.”</p><p style="font-size:33px;margin-top:16px;color:{YEL}" {g(1, w="दो बार", fx="pop")}>Right: 5 → 6 → 7 of 10</p>', g(1, w="यह आया", fx="pop", until=2), "padding:34px 40px")}
{card(1290, 695, 560, 240, f'<p style="margin:0;font:700 33px/1.6 JB">SUMIF &nbsp;1 condition<br><b style="color:{YEL}">SUMIFS</b> 2 or more</p><p style="font-size:33px;margin-top:14px" {g(2, w="रक़म वाला", fx="pop")}>First: the column to add</p>', g(2, w="दो शर्तें", fx="pop"), "padding:34px 40px")}{tag(90, 955, "100 + 300 = 400 ✅", g(2, w="मन में जोड़िए", fx="pop"), "b", 42)}</section>""")

S.append(f"""<section class="scene" data-scene="client">{ch("MAKE IT YOUR OWN", "From an office to a shop")}
{editor(70, 235, 1170, 310, "desk.py", [('HEADS = {"Stock": "goods bought to sell",', g(0, w="माल")), ('         "Rent and light": "rent, electricity",', g(0, w="किराया")), ('         "Staff": "salary, advance, tea",', g(0, w="स्टाफ़")), ('         "Transport": "auto, tempo, delivery"}', g(0, w="ट्रांसपोर्ट"))], 36)}{tag(90, 580, "✏️ The only place to change", g(0, w="हेड्स", fx="pop", until=1), "", 42)}
{P.show("client", 70, 235, 1170, 700, [(1, None, 0, "own", SHEET, None), (1, "दुकान", 0, "own", [120, 60, 560], None), (1, "सातों", 0, "own", [260, 60, 560], None), (2, None, .3, "own", [0, 90, 830], None), (2, "जोड़ वाले", 0, "own_summary", [0, 60, 620], None)], g(1, .05, fx="pop"), title="shop-sorted.xlsx")}
{side(235, 210, "Date · Name · Note · Amount", "the first row needs these four", g(1, w="चार नाम", fx="pop"), YEL, 32).replace("font-size:46px", "font-size:36px")}{tag(700, 955, "python desk.py shop.xlsx", g(1, w="चलाई", fx="pop"), "", 34)}{side(470, 210, "7 / 7", "clear rows in the right head", g(1, w="सही जगह", fx="pop"), GRN)}{side(705, 230, "“about 120”", "not a number: yellow, and the total says CHECK", g(2, w="लगभग", fx="pop"), RED)}{tag(90, 955, "No guess with money", g(2, w="भरोसा", fx="pop"), "b", 42)}</section>""")

S.append(f"""<section class="scene" data-scene="agree">{ch("BE HONEST", "Before you use real data")}
{card(70, 250, 860, 250, two("🔒 A new file", "claims-sorted.xlsx. Yours stays as it was", "font-size:52px", 35), g(0, w="नई फ़ाइल", fx="pop"), "padding:62px 50px")}{card(990, 250, 860, 250, two("⛔ Office data in a chat app", "only with permission", f"font-size:48px;color:{RED}", 35), g(0, w="इजाज़त", fx="pop"), "padding:62px 50px")}
{card(70, 540, 860, 250, two("One small model", f"{D['model']}, 29 December 2026. Another AI gives other numbers", "font-size:52px", 34), g(1, w="छोटे मॉडल", fx="pop"), "padding:48px 50px")}{card(990, 540, 860, 250, two("LibreOffice, not Excel", "there we calculated the formulas", "font-size:52px", 35), g(1, w="लिब्रे", fx="pop"), "padding:62px 50px")}
{tag(70, 860, "👀 Look at every head", g(1, w="हर मद", fx="pop"), "", 52)}{tag(760, 860, "🧾 Match the bills yourself", g(1, w="बिल से", fx="pop"), "b", 52)}</section>""")

S.append(f"""<section class="scene" data-scene="recap">{ch("WHAT YOU HAVE LEARNT", "You can do this now")}
{"".join(f'<div style="position:absolute;left:{70 + i * 455}px;top:250px;width:415px;height:200px;border-radius:20px;background:#192c4b;padding:30px 34px;box-sizing:border-box" {g(0, w=w, fx="pop")}><div style="font-size:64px;line-height:1.1">{e}</div><div style="font:800 40px Inter;margin-top:14px">{t}</div></div>' for i, (e, t, w) in enumerate((("🦉", "AI reads", "ए-आई पढ़े"), ("🐍", "Python cleans", "पाइथन"), ("🧮", "Excel adds", "एक्सेल"), ("👀", "You check", "जाँचें"))))}
{P.show("recap", 70, 490, 870, 510, [(0, None, 0, "clean", SHEET, None), (0, "यही तरीक़ा", 0, "summary", [0, 60, 620], None)], g(0, .1, fx="pop"), title="your clean sheet")}
{"".join(f'<div style="position:absolute;left:990px;top:{490 + i * 173}px;width:860px;height:150px;border-radius:20px;background:#192c4b;box-shadow:inset 0 0 0 3px {YEL};font:800 46px/150px Inter;padding-left:44px;box-sizing:border-box" {g(0, w=w, fx="pop")}>{t}</div>' for i, (t, w) in enumerate((("🏦 a bank statement", "बैंक"), ("🛍️ a list of sales", "बिक्री"), ("📋 complaints of customers", "शिकायतों"))))}</section>""")

S.append(f"""<section class="scene" data-scene="repo">{ch("THE CODE", "Free on GitHub")}
<div class="gh" style="left:70px;top:250px;width:1780px;height:560px" {g(0, fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} projects / <b>expense-desk</b></div>{"".join(f'<div class="row" style="display:flex;justify-content:space-between;padding:22px 34px;border-top:1px solid #30363d;font:600 38px JB;color:#e6edf3" {g(0, w=w, fx="pop")}><span>📄 {a}</span><span style="font:500 34px Inter;color:#9fb3cf">{b}</span></div>' for a, b, w in (("make_claims.py", "the sheet with 80 expenses", "शीट"), ("prompt.md", "the prompt to copy", "प्रॉम्प्ट"), ("desk.py", "AI reads, Excel adds", "पाइथन टूल"), ("tests/real_run.json", "every answer of the AI", "रिकॉर्ड"), ("README.md", "every step in words", "लिंक")))}</div></section>""")

S.append(f"""<section class="scene" data-scene="challenge">{ch("YOUR TURN", "Twenty expenses of your own")}
{card(70, 250, 1140, 330, f'<p style="margin:0;font:800 34px Inter;color:#9fb3cf">1</p><h3 style="font-size:56px;margin-top:10px">20 expenses + the prompt</h3><p style="font-size:44px;margin-top:22px;color:#eef3fb" {g(0, w="जोड़ एक्सेल", fx="pop")}>Excel does the adding</p>', g(0, w="बीस", fx="pop"), "padding:44px 54px")}
{card(70, 620, 1140, 330, f'<p style="margin:0;font:800 34px Inter;color:#9fb3cf">2</p><h3 style="font-size:56px;margin-top:10px">How many of 20 were right?</h3><p style="font-size:44px;margin-top:22px;color:#eef3fb" {g(1, w="मज़ेदार", fx="pop")}>💬 And the funniest mistake?</p>', g(1, .1, fx="pop"), "padding:44px 54px")}{birdbox(1540, 600, 1.15, "look", g(0, .1, fx="pop"))}</section>""")
S.append(f"""<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:280px;width:1660px;font-size:74px" {g(0, w="भरोसे से")}>“A sure answer is not always a right answer.</div><div class="quote" style="left:130px;top:470px;width:1660px;color:#ffd43b;font-size:74px" {g(0, w="जाँच के बाद")}>Trust it after you check it.”</div>
{card(130, 770, 1000, 150, '<p style="margin:0">Ideas for later</p><h3>Business automation for freelancers</h3>', g(1, .1, fx="pop"), "padding:22px 30px")}<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div></section>""")

JS = SCRJS + "(function(){" + POSTJS + "const POS=" + json.dumps(POS) + ",TOTAL=" + str(TOTAL) + ",WRONG=" + str(AI[80]) + ";" + r"""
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
