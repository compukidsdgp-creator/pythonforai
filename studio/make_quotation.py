#!/usr/bin/env python3
"""Builds templates/pfa_quotation.html. World: a bright little workshop with a belt. The letter is the request, the robot reads it, the price machine is the price list,
the glass case is the lock, the big button is the customer's yes, and the box with four lamps is the order. Every number on the screen comes from projects/quotation-desk and from the recording."""
import csv
import html
import json
import re
import sys
import textwrap
from pathlib import Path

from lobby import LOBCSS, LOBJS, owner, robot
from screens import SCRCSS, SCRJS, Player
from workshop import WORJS, belt, box, button, case, hall, letter, pricer, sheet

HERE = Path(__file__).resolve().parent
PRO, VID = HERE.parent / "projects/quotation-desk", "pfa_quotation"

src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, ch, g, icon = (NS[k] for k in ("CSS", "ch", "g", "icon"))
editor = lambda x, y, w, h, name, lines, size=27: NS["editor"](x, y, w, h, name, lines).replace('class="body"', f'class="body" style="font-size:{size}px;line-height:1.62"')
INTRO, V2CSS, LIVEJS, HOOK_CSS = (NS[k] for k in ("INTRO", "V2CSS", "LIVEJS", "HOOK_CSS"))
SPEC = json.loads((HERE / f"specs/{VID}.json").read_text(encoding="utf-8"))
SAY = {s["id"]: s["say"] for s in SPEC["scenes"]}
val = lambda x: x if isinstance(x, str) else next(iter(x.values()))

sys.path.insert(0, str(PRO))
import quote as QD  # noqa: E402

FIRST, SECOND, LAST = (json.loads((PRO / f"tests/{n}_run.json").read_text(encoding="utf-8"))["rows"] for n in ("first", "second", "real"))
hundred = lambda rows: next(r for r in rows if r["text"].startswith("Can you make 100"))
H1, H2, H3 = map(hundred, (FIRST, SECOND, LAST))
RIGHT = [r for r in LAST if r["right"]]
assert ([i["qty"] for i in H1["ai"]["items"]], H1["warnings"], [i["qty"] for i in H2["ai"]["items"]], [(i["qty"], i["detail"][0]) for i in H3["ai"]["items"]]) == ([100, 50, 50], [], [100, 50], [(50, "M"), (50, "L")])
assert (len(LAST), len(RIGHT), all(r["warnings"] for r in LAST if not r["right"])) == (25, 20, True)
KUR = QD.price_list()["Cotton kurta"]
assert KUR == [(1, 49000), (5, 45000), (50, 42000)] and 60 * 45000 - 60 * 42000 == 180000 and QD.C["valid_days"] == 10

card = lambda x, y, w, h, body, a, extra="": f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" {a}>{body}</div>'
tag = lambda x, y, t, a, cls="", size=34: f'<div class="tag {cls}" style="left:{x}px;top:{y}px;font-size:{size}px" {a}>{t}</div>'
two = lambda t, p, c="", q=28: f'<h3 style="font-size:38px;{c}">{t}</h3><p style="font-size:{q}px;margin-top:8px;color:#dbe6f5">{p}</p>'
term = lambda x, y, w, h, name, lines, a, size=27: f'<div class="win term" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {a}><div class="bar"><i></i><i></i><i></i><span class="nm">{name}</span></div><div class="body" style="font-size:{size}px;line-height:1.6">{"".join(lines)}</div></div>'
tl = lambda t, a, c="": f'<span class="cl {c}" {a}>{t}</span>'
PS = '<span class="ps">$</span> '
RED, GRN, YEL, CYA = "#ff8f8f", "#58c17c", "#ffd43b", "#7ee7ff"
esc = html.escape
arrow = lambda x, y, a, w=90: f'<svg style="position:absolute;left:{x}px;top:{y}px" width="{w}" height="70" viewBox="0 0 {w} 70" {a}><path d="M6 35H{w - 14}M{w - 42} 9L{w - 10} 35L{w - 42} 61" stroke="#ffd43b" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
paper = lambda x, y, w, h, body, a, size=38, more="": f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:18px;background:#fffaf0;color:#33230f;box-shadow:0 24px 60px #0008;padding:36px 44px;box-sizing:border-box;font:600 {size}px/1.42 Inter;{more}" {a}>{body}</div>'
S = []


def prog(on=None, done=()):
    names = ["1 The price", "2 The mistake", "3 The check", "4 The lock", "5 The order"]
    return '<div class="prog">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


at = lambda x, y, z, body, cls="", more="": f'<div class="h12 {cls}" {more} style="transform:translate3d({x}px,{y}px,{z}px)">{body}</div>'
put = lambda x, y, body: f'<div style="position:absolute;left:{x}px;top:{y}px">{body}</div>'
say3 = lambda cls, t, s="", b="": f'<div class="h12 {cls}"><div class="say3 {b}">{t}{f"<small>{s}</small>" if s else ""}</div></div>'
room = lambda x, y, w, h, body, a: f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:22px;overflow:hidden;background:linear-gradient(#ffe9c7,#ffd9a3 76%,#8ecfc2 76%)" {a}><div data-live="widle" style="position:absolute;inset:0">{body}</div></div>'

# ---- cold open
WORLD = f'''{hall()}{at(-1000, 118, -430, robot(1.12))}{at(-250, 112, -440, pricer(1.32))}{at(300, 110, -300, belt())}{at(430, 112, -330, case(1.12), "cs1")}{at(1080, 300, -150, owner(1.05))}{at(840, 300, -40, button(1.15), "bt1")}
<div class="h12 s1">{sheet(.92, "sht", "Q-001", "₹25,200")}</div><div class="h12 s2">{sheet(.92, "sht", "Q-001", "₹25,200")}</div><div class="h12 l1">{letter(1.0)}</div><div class="h12 o1">{box(1.0, "obx", "ORDER 001")}</div>'''
S.append(f"""<section class="scene" data-scene="hook">{LOBCSS}{V2CSS}{HOOK_CSS}
<div class="hk" data-live="whook" style="background:#ffe0b0"><div class="st3"><div class="w3">{WORLD}{say3("b1", "Yes, please!", "the customer")}{say3("b2", "60 pieces → ₹420 each", "from the price list", "b")}</div></div>
<div style="position:absolute;left:34px;top:26px;width:296px;height:70px;border-radius:18px;background:#10253f"></div><div class="hcap"><b>01</b><span></span></div>
<div class="hchips"><div class="chip y"><span class="ic">🐍</span>Python</div><div class="chip"><span class="ic">🧾</span>PDF quotation</div><div class="chip y"><span class="ic">🤖</span>Free AI</div></div></div></section>""")
S.append(INTRO)

P = Player(VID, {k: [val(x) for x in v] for k, v in SAY.items()})
LOG = P.log
PL, SAW, WIDE = LOG["places"], LOG["saw"], (1280, 900)
mid = lambda k: [PL[k][0] + PL[k][2] / 2, PL[k][1] + PL[k][3] / 2]
show = lambda scene, x, y, w, h, keys, a, title="localhost:8501 · invented shop, invented people": P.show(scene, x, y, w, h, keys, a, title=title, wide=WIDE)
page_ = lambda scene, x, y, w, h, keys, a, title="Q-2026-001.pdf": P.show(scene, x, y, w, h, keys, a, title=title, wide=tuple(LOG["pdf_size"]))
assert SAW["joya"]["total"] == "Total ₹25,200" and not SAW["joya"]["warnings"] and "₹25,200" in SAW["after_new_price"], SAW
assert any("35" in w for w in SAW["lata"]["warnings"]) and any("10 ×" in w for w in SAW["lata"]["warnings"]) and "logo" in SAW["ravi"]["warnings"][0], SAW
assert SAW["send_closed"] and SAW["lata_after"] == ["Total ₹21,750", True]
CLICKS = LOG["five_clicks"]
assert len(CLICKS) == 5 and sum("new order" in c for c in CLICKS) == 1

# ---- see it work
S.append(f"""<section class="scene" data-scene="live">{SCRCSS}{ch("THE REAL PROGRAM", "From a message to an order")}
{show("live", 70, 225, 1240, 800, [(0, None, 0, "drafts", [30, 80, 1230], None), (0, "ऊपर जोया", -.5, "drafts", None, mid("open_joya")), (0, "ऊपर जोया", .3, "joya", [330, 220, 900], None), (0, "नीचे", 0, "joya", [380, 360, 840], None), (1, None, 0, "joya", [380, 560, 840], None), (2, None, 0, "sent", [30, 80, 1230], None), (2, "एक क्लिक", 0, "sent", [40, 170, 1210], mid("yes")), (2, "यह रहा", .2, "orders_new", [30, 80, 1230], None), (2, "बटन", 0, "orders_new", None, mid("to_in_work")), (2, "काम शुरू", 0, "orders_in_work", [40, 200, 1200], None), (2, "तैयार", 0, "orders_ready", None, None), (2, "डिलीवर", 0, "orders_delivered", [40, 330, 1200], None)], g(0, .05, fx="pop"))}
<div style="position:absolute;inset:0" {g(1, w="पी-डी-एफ़", fx="pop", until=2)}>{page_("live", 70, 225, 1240, 800, [(1, "पी-डी-एफ़", 0, "pdf_page", [0, 0, LOG["pdf_size"][0]], None), (1, "सब ठीक", 0, "pdf_page", [0, LOG["pdf_size"][1] * .2, LOG["pdf_size"][0]], None)], "")}</div>
{card(1360, 225, 490, 230, two("🤖 The AI reads", "message → table, no price", f"font-size:46px;color:{YEL}", 36), g(0, w="ए-आई", fx="pop"), "padding:42px 42px")}{card(1360, 485, 490, 240, two("📄 PDF", "₹420 each, total ₹25,200", f"font-size:46px;color:{CYA}", 36), g(1, w="पच्चीस", fx="pop"), "padding:42px 42px")}{card(1360, 755, 490, 270, two("👆 One click", "the same lines, the same prices: an order", f"font-size:46px;color:{GRN}", 36), g(2, w="एक क्लिक", fx="pop"), "padding:42px 42px")}</section>""")

# ---- five steps
W5 = 344


def step(i, s, t, p, w, w2, c, who):
    return card(70 + i * 361, 250, W5, 620, f'<div style="font-size:78px;line-height:1">{who}</div><div style="width:76px;height:76px;border-radius:50%;background:{c};color:#10253f;font:900 46px/76px Inter;text-align:center;margin-top:22px">{i + 1}</div><h3 style="font-size:44px;line-height:1.15;margin-top:22px">{t}</h3><p style="font-size:33px;line-height:1.35;margin-top:16px;color:#dbe6f5" {g(s, w=w2, fx="pop")}>{p}</p>', g(s, w=w, fx="pop"), "padding:36px 30px")


S.append(f"""<section class="scene" data-scene="way">{ch("THE WORKFLOW", "Five steps, and why in this order")}
{step(0, 0, "Read", "what is wanted. It never sees a price", "पहला", "दाम उसे", YEL, "🤖")}{step(1, 0, "Compare", "the table with the customer’s words", "दूसरा", "मिलाए", CYA, "🐍")}{step(2, 1, "The price", "only from the price list", "तीसरा", "लिस्ट", CYA, "🏷️")}{step(3, 1, "Send, lock", "a person looks. Then the price cannot change", "चौथा", "लॉक", GRN, "🧑")}{step(4, 2, "Order", "one click, nothing is typed again", "पाँचवाँ", "दोबारा", GRN, "📦")}
{tag(70, 915, "🟡 the AI &nbsp; 🔵 plain Python &nbsp; 🟢 a person", g(2, w="वही दाम", fx="pop"), "b", 38)}</section>""")

# ---- install
cmd = lambda x, y, w, n, c, t, a, size=36: f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px" {a}><div style="position:absolute;left:-14px;top:-22px;width:74px;height:74px;border-radius:50%;background:{YEL};color:#10253f;font:900 42px/74px Inter;text-align:center;z-index:9">{n}</div><div class="win term" style="position:relative;left:0;top:0;width:{w}px;height:112px"><div class="body" style="font-size:{size}px;line-height:1.5;padding:28px 12px 0 84px;white-space:nowrap">{PS}{c}</div></div><div style="font:600 31px Inter;color:#cfe0f5;margin:8px 0 0 24px">{t}</div></div>'
S.append(f"""<section class="scene" data-scene="install">{ch("SET IT UP", "Four commands")}
{card(70, 240, 860, 180, two("🐍 Python 3.11 or newer", "python.org · free", "font-size:44px", 34), g(0, w="पाइथन", fx="pop"), "padding:38px 46px")}{card(990, 240, 860, 180, two("🦙 Ollama", "ollama.com · free, the AI stays on your computer", "font-size:44px", 33), g(0, w="ओलामा", fx="pop"), "padding:38px 46px")}
<div class="gh" style="left:70px;top:440px;width:1780px;height:160px" {g(1, .1, fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} pythonforai / projects / <b>quotation-desk</b></div><div style="display:flex;gap:36px;align-items:center;padding:16px 34px;font:700 34px Inter;color:#e6edf3"><span style="background:#238636;border-radius:10px;padding:12px 26px">Code ▾ Download ZIP</span><span {g(1, w="ज़िप", fx="pop")}>→ unzip</span><span {g(1, w="कोटेशन", fx="pop")}>→ <b style="color:{YEL}">projects / quotation-desk</b></span><span {g(1, w="टर्मिनल", fx="pop")}>→ open a terminal there</span></div></div>
{cmd(84, 645, 820, 1, "pip install -r requirements.txt", "the libraries", g(2, w="पहली", fx="pop"), 34)}{cmd(1004, 645, 846, 2, "ollama pull qwen3.5:4b", "the AI, 3.3 GB · keep Ollama running", g(2, w="दूसरी", fx="pop"))}{cmd(84, 845, 820, 3, "python practice.py", "5 invented messages, a few minutes", g(3, w="तीसरी", fx="pop"))}{cmd(1004, 845, 846, 4, "streamlit run desk.py --server.address localhost", "the desk opens in the browser", g(3, w="चौथी", fx="pop"), 25)}{tag(84, 1008, "Email? Just press Enter", g(3, w="ईमेल", fx="pop"), "", 32)}{tag(1004, 1008, "New request: paste your own message", g(3, w="न्यू", fx="pop"), "b", 32)}</section>""")

# ---- the price list
bar = lambda y, t, r, c, a: f'<div style="position:absolute;left:990px;top:{y}px;width:860px;height:150px;border-radius:20px;background:#192c4b;box-shadow:inset 0 0 0 4px {c};display:flex;align-items:center;justify-content:space-between;padding:0 44px;box-sizing:border-box" {a}><span style="font:700 38px/1.25 Inter">{t}</span><b style="font:900 62px Inter Display,Inter;color:{c}">{r}</b></div>'
S.append(f"""<section class="scene" data-scene="prices">{prog(1)}{ch("STEP 3", "The price list decides, not the AI")}
{editor(70, 240, 860, 380, "prices.csv", [("product,from,price", g(0, w="प्राइसेस")), ("Cotton kurta,1,490", g(0, w="चार सौ नब्बे")), ("Cotton kurta,5,450", g(0, w="पाँच या")), ("Cotton kurta,50,420", g(0, w="पचास या"))], 40)}
{tag(70, 650, "Open it with Excel. Save it as CSV UTF-8", g(0, w="पचास या", d=.6, fx="pop"), "b", 38)}
{room(70, 740, 860, 290, put(190, 262, letter(.86)) + put(600, 268, pricer(.62)), g(0, .1, fx="pop"))}
{bar(240, "20 M + 25 L + 15 XL", "60", CYA, g(1, w="जोड़ता", fx="pop"))}{bar(420, "each size alone<br>₹450 × 60", QD.money(60 * 45000), RED, g(1, w="साढ़े चार सौ", fx="pop"))}{bar(600, "all sizes together<br>₹420 × 60", QD.money(60 * 42000), GRN, g(1, w="फिर दाम", fx="pop"))}
{card(990, 800, 860, 230, f'<div style="font:900 110px/1 Inter Display,Inter;color:{YEL}">₹1,800</div><p style="font-size:38px;margin-top:16px">too much, if each size counts alone</p>', g(1, w="अठारह सौ", fx="pop"), "padding:36px 44px")}</section>""")

# ---- the mistake
ln = lambda q, d, a, c="#33230f": f'<div style="display:flex;justify-content:space-between;border-top:2px solid #e4d6bd;padding:16px 0;color:{c}" {a}><span>{d}</span><b>{q}</b></div>'
D = [i["detail"] or "–" for i in H1["ai"]["items"]]
S.append(f"""<section class="scene" data-scene="test">{prog(2, (1,))}{ch("AN HONEST TEST", "100 T-shirts became 200")}
{card(70, 240, 860, 560, f'<div style="font:900 200px/1 Inter Display,Inter;color:{YEL}">25</div><p style="font-size:46px;line-height:1.35;margin-top:30px">messages, and our own answers written down first</p>', g(0, w="पच्चीस", fx="pop", until=1), "padding:90px 70px")}{room(990, 240, 860, 560, put(260, 500, letter(1.35, "ltr", ("100 T-shirts", "50 M", "50 L"))) + put(620, 440, robot(1.05)), g(0, w="यह हुआ", fx="pop", until=1))}
{paper(70, 240, 560, 560, f'<div style="font:800 34px Inter;color:#8a6a3a;margin-bottom:22px">🙂 The message</div>{esc(H1["text"])}', g(1, w="ग्राहक", fx="pop"), 46)}
{paper(660, 240, 600, 560, f'<div style="font:800 34px Inter;color:#8a6a3a;margin-bottom:12px">🤖 The first test</div>{ln(100, "T-shirt, logo", g(1, w="सौ, पचास"))}{ln(50, "T-shirt, " + D[1], g(1, w="सौ, पचास", d=.5))}{ln(50, "T-shirt, " + D[2], g(1, w="सौ, पचास", d=1))}<div style="margin-top:26px;font:900 84px/1 Inter;color:#c2322a" {g(1, w="दो सौ", fx="pop")}>= 200</div>', g(1, w="ए-आई ने", fx="pop"), 40)}
{paper(1290, 240, 560, 560, f'<div style="font:800 34px Inter;color:#8a6a3a;margin-bottom:12px">🤖 “Never count the total again”</div>{ln(100, "T-shirt, logo", g(2, w="डेढ़"))}{ln(50, "T-shirt", g(2, w="डेढ़", d=.3))}<div style="margin-top:26px;font:900 84px/1 Inter;color:#c2322a" {g(2, w="डेढ़", d=.6, fx="pop")}>= 150</div>', g(2, .1, fx="pop"), 40)}
{paper(1290, 240, 560, 560, f'<div style="font:800 34px Inter;color:#8a6a3a;margin-bottom:12px">🤖 Size: a field of its own</div>{ln(50, "T-shirt · <b>M</b>", g(2, w="अब ठीक"))}{ln(50, "T-shirt · <b>L</b>", g(2, w="अब ठीक", d=.4))}<div style="margin-top:26px;font:900 84px/1 Inter;color:#1a7a44" {g(2, w="अब ठीक", d=.8, fx="pop")}>= 100 ✓</div>', g(2, w="साइज़", fx="pop"), 40)}
{tag(70, 840, "Double the price, and no warning", g(1, w="चेतावनी", fx="pop"), "", 50)}{tag(70, 940, "✓ The size got its own field: 50 M + 50 L", g(2, w="अब ठीक", fx="pop"), "b", 46)}</section>""")

# ---- the check
q3 = lambda i, t, p, w, c: card(70 + i * 603, 235, 574, 150, f'<h3 style="font-size:42px;color:{c}">{t}</h3><p style="font-size:32px;margin-top:8px;color:#dbe6f5">{p}</p>', g(0, w=w, fx="pop"), "padding:28px 34px")
num = lambda x, n, t, c, a: card(x, 420, 574, 330, f'<div style="font:900 170px/1 Inter Display,Inter;color:{c}">{n}</div><p style="font-size:40px;margin-top:22px">{t}</p>', a, "padding:44px 46px")
S.append(f"""<section class="scene" data-scene="check">{prog(3, (1, 2))}{ch("STEP 2", "Plain Python counts the numbers")}
{q3(0, "➡️ Table → message", "does every number stand there?", "टेबल का", CYA)}{q3(1, "⬅️ Message → table", "is a number or a size missing?", "छूटा", YEL)}{q3(2, "➕ The total", "was it counted twice?", "दो बार", RED)}
<div style="position:absolute;inset:0" {g(0, .1, until=1)}>{editor(70, 420, 1780, 590, "quote.py · check()", [('if qty not in numbers(message):', g(0, w="टेबल का")), ('    warn(f"{qty} is not in the message")', g(0, w="टेबल का", d=.3)), ("", ""), ('if table.count(n) < numbers(message).count(n):', g(0, w="छूटा")), ('    warn(f"{n} is missing in the table")', g(0, w="छूटा", d=.3)), ("", ""), ('if largest == sum(others):', g(0, w="दो बार")), ('    warn("Counted twice?")', g(0, w="दो बार", d=.3))], 38)}{tag(1350, 445, "short version of the real code", g(0, w="दो बार", d=.6, fx="pop"), "", 30)}</div>
<div style="position:absolute;inset:0" {g(1, .05, fx="pop", until=2)}>{show("check", 70, 420, 1190, 600, [(1, None, 0, "lata", [330, 220, 900], None), (1, "पैंतीस", 0, "lata", [380, 240, 840], None), (1, "टेबल में", 0, "lata", [380, 480, 840], None), (1, "पीली", 0, "lata", [380, 330, 840], None), (1, "सेंड का", -.2, "lata_closed", [380, 362, 840], None), (1, "इंसान टेबल", 0, "lata_typing", [380, 480, 840], [PL["cell"][0] + 60, PL["cell"][1] + 18]), (1, "इंसान टेबल", 1.0, "lata_35", [380, 480, 840], None), (1, "टिक", 0, "lata_open", [380, 362, 840], [PL["tick"][0] + 9, PL["tick"][1] + 10])], "")}
{card(1300, 420, 550, 280, two("35 → 10", "the customer wrote 35, the table says 10", f"font-size:64px;color:{RED}", 36), g(1, w="टेबल में", fx="pop"), "padding:50px 42px")}{card(1300, 730, 550, 290, two("🔒 Send is closed", "until a person has checked every point", f"font-size:46px;color:{YEL}", 36), g(1, w="सेंड का", fx="pop"), "padding:50px 42px")}{card(1300, 730, 550, 290, two("✅ Send is open", "35 is in the table, the total is ₹21,750", f"font-size:46px;color:{GRN}", 36), g(1, w="तब सेंड", fx="pop"), "padding:50px 42px")}</div>
{num(70, len(RIGHT), "of 25 tables as expected", GRN, g(2, w="बीस", fx="pop"))}{num(673, 5, "were not", RED, g(2, w="पाँचों", fx="pop"))}{num(1276, 5, "of these 5 got a warning", YEL, g(2, w="चेतावनी", fx="pop"))}{tag(70, 800, "The rules come from these 25 messages: test again with your own", g(2, w="अपने मैसेज", fx="pop"), "b", 42)}</section>""")

# ---- the lock
S.append(f"""<section class="scene" data-scene="lock">{prog(4, (1, 2, 3))}{ch("STEP 4", "What you have sent does not change")}
{editor(70, 240, 860, 230, "prices.csv · today", [("Cotton kurta,5,450", g(0, w="लिस्ट")), ("Cotton kurta,50,460", g(0, w="बढ़ा"))], 40)}{tag(690, 372, "420 → 460", g(0, w="बढ़ा", d=.4, fx="pop"), "", 38)}
{card(990, 240, 860, 230, two("A new draft for 60 kurtas", f'<b style="font:900 64px Inter;color:{RED}">{QD.money(60 * 46000)}</b>', "font-size:40px", 34), g(0, w="नए ड्राफ़्ट", fx="pop"), "padding:34px 44px")}
{show("lock", 70, 500, 1190, 530, [(0, "पर जोया", 0, "sent_after_new_price", [30, 170, 1230], None), (0, "पच्चीस", 0, "sent_after_new_price", [60, 220, 620], None), (1, "नया वर्शन", 0, "sent_after_new_price", [600, 200, 640], None), (1, "दस दिन", 0, "sent_after_new_price", [60, 220, 620], None)], g(0, w="पर जोया", fx="pop"))}
{room(1300, 500, 550, 280, put(275, 266, sheet(.55)) + put(275, 270, case(.7)), g(0, w="वही रहा", fx="pop"))}{card(1300, 805, 550, 225, two("Q-2026-001-2", "a new version closes the old one", f"font:900 46px JB;color:{YEL}", 34), g(1, w="पुराना बंद", fx="pop"), "padding:34px 38px")}</section>""")

# ---- five clicks
S.append(f"""<section class="scene" data-scene="clicks">{prog(5, (1, 2, 3, 4))}{ch("STEP 5", "Five clicks, one order")}
{room(70, 240, 700, 560, put(350, 480, button(1.9)), g(0, .1, fx="pop"))}{"".join(f'<div style="position:absolute;left:{190 + i * 100}px;top:{270 + (i % 2) * 34}px;font-size:86px" {g(0, w="पाँच क्लिक", d=round(.12 * i, 2), fx="pop")}>👆</div>' for i in range(5))}
{term(820, 240, 1030, 400, "our test: five clicks at the same moment", [tl(esc(c.replace("click: ", "")), g(0, w="पाँच क्लिक", d=round(.5 + .18 * i, 2)), "ok" if "new" in c else "") for i, c in enumerate(CLICKS)], g(0, w="पाँच क्लिक", fx="pop"), 38)}
{editor(820, 660, 1030, 160, "quote.py", [("quotation_id INTEGER UNIQUE", g(0, w="डेटाबेस"))], 38)}{tag(70, 860, "UNIQUE = the database says no to the second one", g(0, w="एक ही ऑर्डर", fx="pop"), "b", 46)}</section>""")

# ---- a new client
PR = LOG["print_prices"].strip().split("\n")
OUT = [l for l in LOG["print"][2:] if l.strip() and "open the desk" not in l]
assert any("Visiting cards" in l for l in OUT) and any("Poster" in l for l in OUT), OUT
S.append(f"""<section class="scene" data-scene="client">{ch("MAKE IT YOUR OWN", "A print shop: other prices, same code")}
{editor(70, 240, 800, 330, "prices.csv", [(l, g(0, w="प्राइस लिस्ट", d=round(.15 * i, 2))) for i, l in enumerate(PR)], 33)}{editor(70, 595, 800, 310, "client.toml", [('shop = "Demo Print Shop"', g(0, w="नाम, पता")), ('kind = "print shop"', g(0, w="नाम, पता", d=.3)), ('terms = ["We print after ..."]', g(0, w="शर्तें")), ('extra = ["design", "lamination"]', g(0, w="लैमिनेशन"))], 34)}
{tag(70, 935, "📁 a clean copy of the folder for each client", g(0, w="साफ़ कॉपी", fx="pop"), "b", 38)}
{paper(930, 240, 920, 215, '<span style="font:700 30px Inter;color:#8a6a3a">The message</span><br>500 visiting cards on thick paper and 25 posters in A3', g(1, .05, fx="pop"), 35)}
{term(930, 485, 920, 420, "python practice.py", [tl(esc(re.sub(r" {3,}", "  ", l.strip())), g(1, w="दाम उनके", d=round(.2 * i, 2))) for i, l in enumerate(OUT)], g(1, w="पच्चीस", fx="pop"), 31)}{tag(930, 935, "✓ their prices", g(1, w="कोड वही", fx="pop"), "b", 42)}</section>""")

# ---- show, limits
lim = lambda i, ic, t, p, w: card(70 + i * 603, 640, 574, 380, f'<div style="font-size:84px;line-height:1">{ic}</div><h3 style="font-size:44px;margin-top:22px;color:{RED}">{t}</h3><p style="font-size:34px;line-height:1.35;margin-top:12px;color:#dbe6f5">{p}</p>', g(1, w=w, fx="pop"), "padding:40px 42px")
S.append(f"""<section class="scene" data-scene="agree">{ch("FOR FREELANCERS", "Show it, and say the limits first")}
{card(70, 240, 860, 350, f'<div style="display:flex;gap:44px;align-items:center"><span style="font-size:150px">✍️</span><div><h3 style="font-size:50px">By hand</h3><p style="font:900 90px Inter;color:{RED};margin-top:14px">? min</p></div></div>', g(0, w="हाथ से", fx="pop"), "padding:74px 60px")}{card(990, 240, 860, 350, f'<div style="display:flex;gap:44px;align-items:center"><span style="font-size:150px">🧾</span><div><h3 style="font-size:50px">With this desk</h3><p style="font:900 90px Inter;color:{GRN};margin-top:14px">? min</p></div></div>', g(0, w="एक इससे", fx="pop"), "padding:74px 60px")}
{lim(0, "🏛️", "No tax", "it stands on the invoice, not here", "टैक्स")}{lim(1, "🔀", "M and L mixed up?", "no number is missing, only a person sees it", "रंग")}{lim(2, "🔓", "No login", "keep it on one computer", "लॉगिन")}</section>""")

# ---- recap
S.append(f"""<section class="scene" data-scene="recap">{ch("WHAT YOU HAVE BUILT", "From a message to an order")}
{show("recap", 70, 240, 900, 640, [(0, None, 0, "orders_ready", [30, 80, 1230], None)], g(0, .05, fx="pop"), "your desk, running")}
{"".join(f'<div style="position:absolute;left:1030px;top:{240 + i * 163}px;width:820px;height:148px;border-radius:20px;background:#192c4b;box-shadow:inset 0 0 0 4px {c};display:flex;align-items:center;gap:32px;padding:0 40px;box-sizing:border-box" {g(0, w=w, fx="pop")}><span style="font-size:66px">{ic}</span><b style="font:900 46px Inter;color:{c}">{t}</b></div>' for i, (ic, t, w, c) in enumerate((("🤖", "The AI reads", "ए-आई पढ़े", YEL), ("🏷️", "The list gives the price", "लिस्ट दाम", CYA), ("🧑", "A person sends", "इंसान भेजे", GRN), ("🔒", "Then nothing changes", "कुछ न बदले", RED))))}
{tag(70, 920, "Also for bills and receipts", g(0, w="बिल और", fx="pop"), "b", 44)}</section>""")
S.append(f"""<section class="scene" data-scene="repo">{ch("FREE CODE", "Take it from GitHub")}
<div class="gh" style="left:70px;top:250px;width:1060px;height:560px" {g(0, fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} projects / <b>quotation-desk</b></div>{"".join(f'<div class="row" style="display:flex;justify-content:space-between;padding:17px 28px;border-top:1px solid #30363d;font:600 32px JB;color:#e6edf3" {g(0, w=w, fx="pop")}><span>📄 {n}</span><span style="font:500 29px Inter;color:#9fb3cf">{t}</span></div>' for n, t, w in (("prices.csv", "products and price steps", "पूरा"), ("client.toml", "name, days, terms", "कोड"), ("quote.py", "the five steps", "फ़्री"), ("pdf.py", "the page with the ₹ sign", "गिटहब"), ("desk.py", "drafts, sent, orders", "साथ"), ("tests/", "25 messages, all answers", "टेस्ट मैसेज")))}</div>
{card(1180, 250, 670, 260, two("Parts 1 to 4", "lead form, CRM, WhatsApp, support", f"font-size:46px;color:{GRN}", 35), g(0, w="लिंक", fx="pop"), "padding:70px 46px")}{card(1180, 550, 670, 260, two("One shop, one file", "all parts can share one shop.db", f"font-size:44px;color:{YEL}", 36), g(0, w="डिस्क्रिप्शन", fx="pop"), "padding:70px 46px")}</section>""")
S.append(f"""<section class="scene" data-scene="challenge">{ch("YOUR TURN", "Write a message that is hard to count")}
{editor(70, 250, 860, 420, "prices.csv", [("product,from,price", g(0, w="पाँच चीज़ों")), ("Notebook,1,45", g(0, w="पाँच चीज़ों", d=.2)), ("Notebook,24,38", g(0, w="पाँच चीज़ों", d=.4)), ("Pen,1,10", g(0, w="पाँच चीज़ों", d=.6)), ("...", g(0, w="पाँच चीज़ों", d=.8))], 38)}
{room(990, 250, 860, 420, put(430, 372, letter(1.3, "ltr", ("2 dozen", "half red", "rest blue"))), g(0, w="उलझा", fx="pop"))}
{tag(70, 730, "1 · Five products, two price steps", g(0, w="प्राइस लिस्ट", fx="pop"), "b", 44)}{tag(70, 825, "2 · “Two dozen, half red, the rest blue”", g(0, w="दो दर्जन", fx="pop"), "b", 44)}{tag(70, 920, "3 · Where did the AI go wrong? Tell us", g(1, w="चूका", fx="pop"), "b", 44)}</section>""")
S.append(f"""<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:270px;width:1660px;font-size:84px" {g(0, w="दाम")}>“Send only a price</div><div class="quote" style="left:130px;top:410px;width:1660px;color:#ffd43b;font-size:84px" {g(0, w="निभा")}>that you can keep tomorrow.”</div>
{card(130, 770, 960, 150, '<p style="margin:0">Ideas for later</p><h3>An invoice from this order</h3>', g(1, .1, fx="pop"), "padding:22px 30px")}<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div></section>""")

JS = SCRJS + "(function(){" + LOBJS + WORJS + r"""
const cl=(x)=>Math.max(0,Math.min(1,x)),eo=(x)=>1-Math.pow(1-cl(x),3),io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},sm=(a,b,x)=>cl((x-a)/(b-a));
const back=(x)=>{x=cl(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const cam=(K,t)=>{let c=K[0][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];c={};for(const k in A)c[k]=A[k]+(B[k]-A[k])*u;}if(t>=K[K.length-1][0])c=K[K.length-1][1];return c;};
const place=(w,c,t)=>{const q=Math.sin(t*.7)*.5;w.style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+q*.3}deg) rotateY(${c.yaw+q}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;};
const cap=(e,list,at,t,on)=>{let i=0;at.forEach((x,k)=>{if(t>=x)i=k});e.querySelector('b').textContent='0'+(i+1);e.querySelector('span').textContent=list[i];const q=t-at[i];e.style.opacity=on*cl(q/.35);e.style.transform=`translateX(${(1-eo(q/.5))*-30}px)`;};
const V=(x,y,z,d,yaw,pitch)=>({x,y,z,d,yaw,pitch});
const pin=(e,x,y,z,on,off,t)=>{const v=back(sm(on,on+.4,t));e.style.transform=`translate3d(${x}px,${y}px,${z}px)`;e.style.opacity=sm(on,on+.15,t)*(1-sm(off,off+.25,t));e.firstElementChild.style.transform=`translate(-50%,-100%) scale(${.7+.3*v})`;};
const way=(K,t)=>{let p=K[0][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0]));p=K[i][1]+(K[i+1][1]-K[i][1])*u;}return p;};
const put=(e,x,y,z,o,r,k)=>{e.style.transform=`translate3d(${x}px,${y}px,${z}px) rotateZ(${r||0}deg) scale(${k||1})`;e.style.opacity=o;};
window.LIVE.widle=function(el,t){el.querySelectorAll('.rob').forEach(e=>rob(e,t,.1));el.querySelectorAll('.prc').forEach(e=>reels(e,(t%5)/2));el.querySelectorAll('.btn .cap').forEach(e=>e.setAttribute('transform',`translate(0 ${Math.max(0,Math.sin(t*5))*16})`));};
window.LIVE.whook=function(el,t,s){
 const st=s.steps,L=s.lens,q=(x)=>el.querySelector(x),a=st[0],b=st[1],c=st[2],pr=a+.55,rd=b+L[1]*.3,go=b+L[1]*.44,pc=b+L[1]*.56,sh=b+L[1]*.7,ca=b+L[1]*.9,p2=c+.5;
 const Xl=way([[b-.6,-2300],[rd,-1000],[go,-1000],[pc,-250],[sh,-250],[ca,430]],t),moving=(t>b-.6&&t<rd)||(t>go&&t<pc)||(t>sh&&t<ca)||t>p2+.7;
 roll(el,moving?t*300:0);rob(q('.rob'),t,sm(rd,rd+.4,t)*(1-sm(go-.2,go+.2,t)));reels(el,sm(pc,pc+1.1,t));
 const dn=(x)=>sm(x,x+.12,t)*(1-sm(x+.25,x+.5,t)),press=dn(pr)+dn(p2);el.querySelectorAll('.bt1 .cap').forEach(e=>e.setAttribute('transform',`translate(0 ${26*press})`));
 const second=t>b,x=second?p2:pr,open=sm(x+.1,x+.5,t);el.querySelectorAll('.lk').forEach(e=>e.setAttribute('transform',`translate(0 ${second?-90*(1-sm(ca,ca+.3,t))*(t<p2?1:0)-90*(t>=p2?open:0):-90*open})`));
 q('.cs1').style.opacity=1-.75*sm(x+.3,x+.7,t)*(second?1:1-sm(b-.3,b,t));
 put(q('.s1'),430,102-240*sm(pr+.35,pr+.8,t),-318,(t<b?1:0)*(1-sm(pr+.45,pr+.8,t)));
 const fall=(p)=>{const u=sm(p+.7,p+1.15,t);return 110-420*(1-u*u)-(u>=1?Math.abs(Math.sin(sm(p+1.15,p+1.7,t)*Math.PI))*26:0);};
 if(!second){put(q('.o1'),430,fall(pr),-300,sm(pr+.7,pr+.8,t)*(1-sm(b-.05,b+.05,t)));lamps(el,sm(pr+1.4,pr+1.7,t));}
 else{const m=430+1500*io(sm(p2+1.7,s.dur+.5,t));put(q('.o1'),m,fall(p2),-300,sm(p2+.7,p2+.8,t));lamps(el,4*sm(p2+1.4,p2+4.6,t));}
 put(q('.l1'),Xl,108,-298,(t>b-.8?1:0)*(1-sm(pc+1.0,sh,t)),0,1-.12*sm(pc+1.0,sh,t));put(q('.s2'),Xl,t<p2?104:104-240*sm(p2+.35,p2+.8,t),-296,sm(pc+1.0,sh,t)*(1-sm(p2+.45,p2+.8,t)),0,.8+.2*back(sm(pc+1.0,sh,t)));
 pin(q('.b1'),700,-250,-100,a+.1,b-.2,t);pin(q('.b2'),70,-500,-420,pc+.7,ca,t);
 place(q('.w3'),cam([[0,V(620,-90,-250,520,-10,-3)],[pr+.7,V(560,-90,-260,560,-4,-4)],[b-.1,V(520,-100,-260,680,5,-4)],[rd-.2,V(-900,-90,-300,520,-8,-3)],[go,V(-820,-100,-300,470,3,-3)],[pc+.4,V(-180,-130,-340,560,6,-2)],[ca,V(420,-90,-300,560,-5,-3)],[p2+1.2,V(560,-100,-280,700,-9,-4)],[c+L[2]*.5,V(420,-130,-300,1650,6,-5)],[s.dur+1,V(700,-150,-300,1450,-5,-4)]],t),t);
 cap(q('.hcap'),['The customer says yes: one click','The AI reads the message','The price comes from the list','A person sends, the price is locked','Yes: the order is made'],[.3,b+.2,pc-.2,ca-.2,p2+.2],t,1-sm(c+L[2]*.42,c+L[2]*.46,t));
 el.querySelectorAll('.hchips .chip').forEach((x,i)=>{const at=c+L[2]*[.46,.52,.58][i],v=back(sm(at,at+.4,t));x.style.opacity=sm(at,at+.2,t);x.style.transform=`translateY(${(1-v)*40}px)`;});
};})();
"""

for part_ in S:                                                            # every cue word must really be spoken in its line
    k = re.search(r'data-scene="(\w+)"', part_)[1]
    for t in re.findall(r"<[^>]*data-s=[^>]*>", part_):
        s, w = re.search(r'data-s="(\d+)"', t)[1], re.search(r'data-w="([^"]+)"', t)
        if k != "intro" and (int(s) >= len(SAY[k]) or (w and w[1] not in val(SAY[k][int(s)]))): raise SystemExit(f"{k} line {s}: '{w and w[1]}' is not spoken")
page = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}.brand{{z-index:40}}.ed .body,.term .body,.win,.card h3{{font-variant-ligatures:none;font-feature-settings:"calt" 0,"liga" 0}}.hcap,.capt{{background:#0b1a2dd9;border-radius:16px;padding:14px 24px!important}}.ed .body,.term .body{{font-family:JB,'Noto Sans Devanagari'}}</style></head><body><div class="bgfx"></div>
<div class="brand"><img src="../../assets/brand/logo_v2.png" style="height:56px">Python for <i>AI</i></div>
{"".join(S)}<script>{LIVEJS}{JS}</script></body></html>'''
(HERE / "templates" / f"{VID}.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S))
