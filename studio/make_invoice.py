#!/usr/bin/env python3
"""Builds templates/pfa_gst_invoice.html. World: an evening market. Bills hang on a rope, every fourth one is wrong; a brass scale compares the lines with the total,
half coins tip it, and a stamp says PAID. Every number on the screen comes from projects/invoice-desk and from the recording."""
import html
import json
import re
import sys
import textwrap
from pathlib import Path

from bazaar import BAZJS, bill, coin, line, market, paid, scale, stamp, table
from lobby import LOBCSS, LOBJS, owner
from screens import SCRCSS, SCRJS, Player

HERE = Path(__file__).resolve().parent
PRO, VID = HERE.parent / "projects/invoice-desk", "pfa_gst_invoice"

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
import invoice as IV  # noqa: E402

RUN = json.loads((PRO / "tests/paisa_run.json").read_text(encoding="utf-8"))
assert (RUN["orders"], RUN["usual_way_does_not_add_up"], RUN["by_paise"], RUN["whole_paise_does_not_add_up"], RUN["ravi"]) == (10000, 2556, {"1": 2382, "2": 166, "3": 8}, 0, [20947.52, 20947.5])
assert 9975 * 2.5 / 100 == 249.375 and IV.items()["Cotton kurta"] == ("6211", 500, 250000, 1800)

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
    names = ["1 The order", "2 Which bill", "3 The tax", "4 The number", "5 The receipt"]
    return '<div class="prog">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


at = lambda x, y, z, body, cls="", more="": f'<div class="h12 {cls}" {more} style="transform:translate3d({x}px,{y}px,{z}px)">{body}</div>'
put = lambda x, y, body: f'<div style="position:absolute;left:{x}px;top:{y}px">{body}</div>'
say3 = lambda cls, t, s="", b="": f'<div class="h12 {cls}"><div class="say3 {b}">{t}{f"<small>{s}</small>" if s else ""}</div></div>'
room = lambda x, y, w, h, body, a, d=0: f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:22px;overflow:hidden;background:linear-gradient(#3b2a6b,#a45d86 62%,#e88a6a 78%,#8a5f77 78%)" {a}><div data-live="zidle" data-d="{d}" style="position:absolute;inset:0">{body}</div></div>'

# ---- cold open
ROPE = "".join(at(-3160 + i * 300, -300, -200, bill(1.0, "bil", i % 4 != 3, f"{i + 1:03d}", "₹" + t)) for i, t in enumerate(("26,460", "2,772", "1,921.50", "20,947", "5,040", "1,386", "9,450", "3,307", "4,725", "2,016")))
WORLD = f'''{market()}{at(-3300, -300, -205, line(3200))}{ROPE}{at(480, 300, -260, scale(1.0))}{at(1330, 300, -240, table(620, 200))}{at(1700, 300, -330, owner(1.05))}
<div class="h12 c1">{coin(1.0)}</div><div class="h12 c2">{coin(1.0)}</div><div class="h12 c3">{coin(1.0)}</div><div class="h12 c4">{coin(1.0)}</div>
<div class="h12 b0">{bill(.94, "bil", True, "001", "₹26,460")}</div><div class="h12 p0">{paid(1.0)}</div><div class="h12 s0">{stamp(1.05)}</div>'''
S.append(f"""<section class="scene" data-scene="hook">{LOBCSS}{V2CSS}{HOOK_CSS}
<div class="hk" data-live="zhook" style="background:#3b2a6b"><div class="st3"><div class="w3">{WORLD}{say3("b1", "2 paise too much", "on one of the bills")}{say3("b2", "2,556 of 10,000 bills", "in our own test", "b")}{say3("b3", "Now it fits", "to the last paisa", "b")}</div></div>
<div class="hcap"><b>01</b><span></span></div>
<div class="hchips"><div class="chip y"><span class="ic">🐍</span>Python</div><div class="chip"><span class="ic">🧾</span>GST invoice PDF</div><div class="chip y"><span class="ic">🙅</span>No AI today</div></div></div></section>""")
S.append(INTRO)

P = Player(VID, {k: [val(x) for x in v] for k, v in SAY.items()})
LOG = P.log
PL, SAW, WIDE = LOG["places"], LOG["saw"], (1280, 900)
mid = lambda k: [PL[k][0] + PL[k][2] / 2, PL[k][1] + PL[k][3] / 2]
show = lambda scene, x, y, w, h, keys, a, title="localhost:8501 · invented shop, invented people": P.show(scene, x, y, w, h, keys, a, title=title, wide=WIDE)
PW, PH = 794, round(794 * LOG["sizes"]["pdf_joya"][1] / LOG["sizes"]["pdf_joya"][0])
page_ = lambda scene, x, y, w, h, keys, a, title: P.show(scene, x, y, w, h, keys, a, title=title, wide=(PW, PH))
assert SAW["joya"] == ["₹25,200 at 5%: CGST ₹630 + SGST ₹630", "Total ₹26,460"] and SAW["closed"] and "paid" in SAW["paid"][0] and SAW["ravi"][1] == "Total ₹20,947.50"
assert "SGST ₹66" in SAW["kabir_home"][0] and "IGST ₹132" in SAW["kabir_state"][0] and SAW["tailor"] == ["Total ₹1,830"]
CLICKS = LOG["five_clicks"]
assert len(CLICKS) == 5 and sum("new invoice" in c for c in CLICKS) == 1

# ---- see it work
S.append(f"""<section class="scene" data-scene="live">{SCRCSS}{ch("THE REAL PROGRAM", "From an order to a paid bill")}
{show("live", 70, 225, 1240, 800, [(0, None, 0, "orders", [30, 80, 1230], None), (0, "जोया का", 0, "orders", None, mid("open_joya")), (0, "साठ", -.3, "joya", [330, 220, 900], None), (0, "जी-एस-टी", 0, "joya", [380, 440, 840], None), (0, "एक बटन", 0, "joya", None, mid("make")), (0, "बिल तैयार", 0, "joya_made", [30, 80, 1230], None), (1, None, 0, "joya_invoice", [420, 470, 760], None), (1, "चीज़ का", 0, "joya_invoice", [420, 640, 760], None), (1, "अब सेंड", 0, "joya_invoice", [330, 210, 900], mid("mail")), (1, "अभी मेल", 0, "joya_sent", [30, 170, 1230], None), (2, None, 0, "half_typed", [330, 200, 900], None), (2, "रक़म", .4, "half_typed", None, mid("half")), (2, "रसीद", 0, "half", [370, 300, 850], None), (2, "बाक़ी कितना", 0, "half", [370, 300, 850], None), (2, "फिर बाक़ी", 0, "paid_typed", [330, 200, 900], mid("paid")), (2, "बिल पर", 0, "paid", [370, 300, 850], None)], g(0, .05, fx="pop"))}
{card(1360, 225, 490, 230, two("🧾 A tax invoice", "₹25,200 + 5% = ₹26,460", f"font-size:44px;color:{YEL}", 36), g(0, w="बिल तैयार", fx="pop"), "padding:42px 42px")}{card(1360, 485, 490, 240, two("✉️ PDF by email", "practice: into the folder outbox", f"font-size:44px;color:{CYA}", 36), g(1, w="अब सेंड", fx="pop"), "padding:42px 42px")}{card(1360, 755, 490, 270, two("💰 A receipt", "₹13,230 came, ₹13,230 is open", f"font-size:44px;color:{GRN}", 36), g(2, w="रसीद", fx="pop"), "padding:42px 42px")}</section>""")

# ---- five steps, as a street with five stalls
W5 = 344


def step(i, s, t, p, w, w2, c, who):
    return f'<div style="position:absolute;left:{70 + i * 361}px;top:250px;width:{W5}px;height:600px;border-radius:0 0 22px 22px;background:#192c4b;box-shadow:inset 0 0 0 3px {c}" {g(s, w=w, fx="pop")}><div style="height:92px;border-radius:14px 14px 34px 34px;background:repeating-linear-gradient(90deg,{c} 0 43px,#fff3df 43px 86px)"></div><div style="padding:24px 26px"><div style="font-size:74px;line-height:1">{who}</div><h3 style="font-size:42px;line-height:1.15;margin-top:18px;color:{c}">{i + 1} · {t}</h3><p style="font-size:33px;line-height:1.35;margin-top:14px;color:#dbe6f5" {g(s, w=w2, fx="pop")}>{p}</p></div></div>'


S.append(f"""<section class="scene" data-scene="way">{ch("THE WORKFLOW", "Five steps, and why in this order")}
{step(0, 0, "Read", "the order. Nothing is typed again", "पहला", "दोबारा", YEL, "📦")}{step(1, 0, "Which bill?", "with GST or without: it depends on the shop", "दूसरा", "किस तरह", CYA, "🏪")}{step(2, 1, "The tax", "rates from your own file, never a guess", "तीसरा", "रेट", CYA, "🧮")}{step(3, 1, "Number, lock", "the next number. Then nothing changes", "चौथा", "लॉक", RED, "🔒")}{step(4, 2, "Receipt", "for every payment", "पाँचवाँ", "रसीद", GRN, "💰")}
{tag(70, 900, "Why so late? First check everything, then give the number", g(2, w="पहले सब", fx="pop"), "", 40)}{tag(70, 980, "001 · 002 · 003 · 004: no number is wasted", g(2, w="बेकार", fx="pop"), "b", 40)}</section>""")

# ---- install
cmd = lambda x, y, w, n, c, t, a, size=36: f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px" {a}><div style="position:absolute;left:-14px;top:-22px;width:74px;height:74px;border-radius:50%;background:{YEL};color:#10253f;font:900 42px/74px Inter;text-align:center;z-index:9">{n}</div><div class="win term" style="position:relative;left:0;top:0;width:{w}px;height:112px"><div class="body" style="font-size:{size}px;line-height:1.5;padding:28px 12px 0 84px;white-space:nowrap">{PS}{c}</div></div><div style="font:600 31px Inter;color:#cfe0f5;margin:6px 0 0 88px">{t}</div></div>'
S.append(f"""<section class="scene" data-scene="install">{ch("SET IT UP", "Three commands, no AI model")}
{card(70, 240, 560, 230, two("🐍 Python 3.11 or newer", "python.org · free", "font-size:42px", 36), g(0, w="पाइथन", fx="pop"), "padding:52px 42px")}
<div class="gh" style="left:670px;top:240px;width:1180px;height:230px" {g(0, w="गिटहब", fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} pythonforai / projects / <b>invoice-desk</b></div><div style="padding:22px 34px;font:700 34px/1.9 Inter;color:#e6edf3"><span style="background:#238636;border-radius:10px;padding:12px 26px">Code ▾ Download ZIP</span> <span {g(0, w="ज़िप", fx="pop")}>&nbsp;→ unzip</span><br><span {g(0, w="इनवॉइस", fx="pop")}>→ <b style="color:{YEL}">projects / invoice-desk</b></span> <span {g(0, w="सी-एम-डी", fx="pop")}>→ type <b style="color:{YEL}">cmd</b> in the address bar, Enter</span></div></div>
{cmd(84, 525, 1766, 1, "pip install -r requirements.txt", "the libraries: ready-made code", g(1, w="पहली", fx="pop"), 42)}{cmd(84, 700, 1766, 2, "python practice.py", "four invented orders", g(1, w="दूसरी", fx="pop"), 42)}{cmd(84, 875, 1766, 3, "streamlit run desk.py --server.address localhost", "the desk opens in the browser · Email? Just press Enter", g(1, w="तीसरी", fx="pop"), 42)}</section>""")

# ---- which bill
fork = lambda y, q, r, p, c, a: f'<div style="position:absolute;left:70px;top:{y}px;width:820px;height:170px;border-radius:20px;background:#192c4b;box-shadow:inset 0 0 0 4px {c};display:flex;align-items:center;gap:34px;padding:0 40px;box-sizing:border-box" {a}><span style="font:700 34px/1.25 Inter;width:300px">{q}</span><div><b style="font:900 44px Inter;color:{c}">{r}</b><div style="font:600 31px Inter;color:#dbe6f5;margin-top:4px">{p}</div></div></div>'
S.append(f"""<section class="scene" data-scene="kind">{prog(2, (1,))}{ch("STEP 2", "Is the shop registered for GST?")}
{fork(240, "✅ Registered", "TAX INVOICE", "with GST", GRN, g(0, w="रजिस्टर्ड", fx="pop"))}{fork(430, "❌ Not registered", "BILL", "it must not take GST", RED, g(0, w="अगर नहीं", fx="pop"))}{fork(620, "Composition", "BILL OF SUPPLY", "a third way, also built in", CYA, g(0, w="ले ही", d=.6, fx="pop"))}
{editor(70, 825, 820, 200, "client.toml", [('shop = "Demo Tailor"', g(1, w="दर्ज़ी")), ('gst = "no"', g(1, w="नो"))], 40)}
{page_("kind", 930, 240, 920, 785, [(0, None, 0, "pdf_joya", [30, 20, 740], None), (0, "रजिस्टर्ड", .3, "pdf_joya", [330, 20, 440], None), (1, None, 0, "pdf_joya", [30, 20, 740], None), (1, "देखिए", 0, "pdf_tailor", [30, 20, 740], None), (1, "ऊपर", 0, "pdf_tailor", [330, 20, 440], None)], g(0, .2, fx="pop"), "the PDF")}</section>""")

# ---- the list
def gstbox():
    """The invented GST number in 15 boxes: one digit changes, and the last character does not fit any more."""
    out = ""
    for i, c in enumerate("20BBBBB0000B1Z7"):
        b = lambda ch_, col, a, ink="#10253f": f'<div style="position:absolute;left:{70 + i * 119}px;top:845px;width:107px;height:118px;border-radius:16px;background:{col};color:{ink};font:900 74px/118px JB;text-align:center" {a}>{ch_}</div>'
        out += b(c, "#fffaf0" if i < 14 else YEL, g(1, w="जी-एस-टी नंबर", d=round(.05 * i, 2), fx="pop"))
        if i == 10:
            out += b("9", RED, g(1, w="अंक ग़लत", fx="pop"))
        if i == 14:
            out += b(c, "#c2322a", g(1, w="पाइथन ने", fx="pop"), "#fff")
    return out + tag(70, 985, "14 characters", g(1, w="जी-एस-टी नंबर", d=.9, fx="pop"), "b", 38) + tag(1130, 985, "→ the last one is calculated from them", g(1, w="पाइथन ने", fx="pop"), "", 38)


ROWS = (PRO / "items.csv").read_text(encoding="utf-8").strip().split("\n")
S.append(f"""<section class="scene" data-scene="rates">{prog(3, (1, 2))}{ch("STEP 3", "Your list, your rates")}
<div style="position:absolute;inset:0" {g(0, .05, until=1)}>{editor(70, 240, 1080, 480, "items.csv", [(l, g(0, w="फ़ाइल", d=round(.14 * i, 2))) for i, l in enumerate(ROWS)], 40)}
{card(1200, 240, 650, 220, f'<div style="font:900 100px/1 Inter Display,Inter;color:{YEL}">5%</div><p style="font-size:36px;margin-top:14px">our sample</p>', g(0, w="पाँच परसेंट", fx="pop"), "padding:36px 44px")}{card(1200, 500, 650, 220, f'<div style="font:900 100px/1 Inter Display,Inter;color:{RED}">18%</div><p style="font-size:36px;margin-top:14px">clothing above ₹2,500 a piece</p>', g(0, w="अठारह", fx="pop"), "padding:36px 44px")}
{tag(70, 790, "Rates change. These are from December 2026", g(0, w="बदलते", fx="pop"), "", 46)}{tag(70, 890, "Ask an accountant, then fill in the file", g(0, w="अकाउंटेंट", fx="pop"), "b", 46)}</div>
<div style="position:absolute;inset:0" {g(1, .05)}>{show("rates", 70, 240, 1190, 545, [(1, None, 0, "kabir_home", [380, 220, 840], None), (1, "दो बराबर", 0, "kabir_home", [380, 300, 840], None), (1, "कबीर", 0, "kabir_state", [380, 300, 840], None), (1, "जी-एस-टी नंबर", 0, "kabir_wrong", [380, 220, 840], mid("gst")), (1, "पाइथन ने", 0, "kabir_wrong", [380, 420, 840], None)], g(1, .05, fx="pop"))}
{card(1300, 240, 550, 230, two("Same state", "CGST ₹66 + SGST ₹66", f"font-size:46px;color:{GRN}", 38), g(1, w="दो बराबर", fx="pop"), "padding:44px 42px")}{card(1300, 500, 550, 230, two("Another state", "IGST ₹132", f"font-size:46px;color:{CYA}", 38), g(1, w="एक ही हिस्सा", fx="pop"), "padding:44px 42px")}{gstbox()}</div></section>""")

# ---- the two paise
ln = lambda l, r, a, c="#33230f": f'<div style="display:flex;justify-content:space-between;border-top:2px solid #e4d6bd;padding:15px 0;color:{c}" {a}><span>{l}</span><b>{r}</b></div>'
S.append(f"""<section class="scene" data-scene="paisa">{prog(3, (1, 2))}{ch("THE MISTAKE", "Why the bill does not add up")}
<div style="position:absolute;inset:0" {g(0, .05, until=2)}>{paper(70, 240, 860, 560, f'<div style="font:800 34px Inter;color:#8a6a3a;margin-bottom:12px">🧾 Ravi, 100 T-shirts, two lines</div>{ln("50 × ₹199.50", "9,975.00", g(0, w="दो लाइनों"))}{ln("CGST 249.375 →", f"<span {g(0, w='अड़तीस', fx='pop')}>249.38</span>", g(0, w="दो सौ उनचास"), "#c2322a")}{ln("SGST 249.375 →", "249.38", g(0, w="ऐसा"), "#c2322a")}{ln("50 × ₹199.50", "9,975.00", g(0, w="दो लाइनों", d=.3))}{ln("CGST 249.375 →", "249.38", g(0, w="ऐसा", d=.35), "#c2322a")}{ln("SGST 249.375 →", "249.38", g(0, w="ऐसा", d=.7), "#c2322a")}', g(0, .1, fx="pop"), 37)}
{room(980, 240, 870, 560, put(435, 530, scale(.82)) + "".join(put(150 + i * 60, 70 + (i % 2) * 26, coin(.62)) for i in range(4)), g(0, w="अड़तीस", fx="pop"), -7)}
{tag(70, 830, "4 × half a paisa = 2 paise, and the total was made apart", g(0, w="चार बार", fx="pop", until=1), "", 44)}</div>
{tag(70, 830, "Printed numbers added: 20,947.52", g(1, w="बावन", fx="pop", until=2), "", 44)}{tag(980, 830, "Total, made apart: 20,947.50", g(1, w="पचास पैसे", fx="pop", until=2), "b", 44)}
{tag(70, 925, "2,556 of 10,000 bills do not add up", g(1, w="दस हज़ार", fx="pop", until=2), "b", 56)}
<div style="position:absolute;inset:0" {g(2, .05)}>{editor(70, 240, 1060, 560, "invoice.py · short version", [("# 1  whole paise", g(2, w="पूरे अंकों")), ("price = 19950", g(2, w="पूरे अंकों", d=.3)), ("", ""), ("# 2  round every tax only once", g(2, w="हर टैक्स")), ("cgst = (goods * 250 + 5000) // 10000", g(2, w="हर टैक्स", d=.3)), ("", ""), ("# 3  the total = the printed numbers", g(2, w="और कुल")), ("total = goods + cgst + sgst", g(2, w="और कुल", d=.3))], 38)}
{room(1180, 240, 670, 560, put(335, 530, scale(.66, "scl", ("LINES", "20,947.50"), good=True)), g(2, w="छपे हुए", fx="pop"), 0)}
{tag(70, 840, "The same 10,000 bills again: 0 wrong", g(2, w="सब मिल", fx="pop"), "b", 64)}</div></section>""")

# ---- the number
CSVR = [l.split(",") for l in LOG["csv"][1:5]]
assert [r[3] for r in CSVR] == ["paid", "open", "cancelled", "open"], CSVR
S.append(f"""<section class="scene" data-scene="number">{prog(4, (1, 2, 3))}{ch("STEP 4", "No number may be missing")}
<div style="position:absolute;inset:0" {g(0, .05, until=1)}>{room(70, 240, 820, 460, "".join(put(120 + i * 195, 80, bill(.95, "bil", True, f"00{i + 1}", "₹" + t)) for i, t in enumerate(("26,460", "2,772", "1,921", "20,947"))), g(0, .1, fx="pop"))}
{editor(940, 240, 910, 460, "invoice.py · short version", [("with con:            # all or nothing", g(0, w="एक साथ")), ("    n = next_number()", g(0, w="एक साथ", d=.3)), ("    save_invoice(n, tax)", g(0, w="एक साथ", d=.6)), ("", ""), ("UNIQUE (order_id)    # one bill", g(0, w="बिल एक ही")), ("", "")], 38)}
{term(70, 735, 1780, 300, "our test: five clicks at the same moment", [tl(esc(CLICKS[0]), g(0, w="पाँच क्लिक"), "ok"), tl(esc(CLICKS[1]) + "&nbsp;&nbsp;× 4", g(0, w="पाँच क्लिक", d=.5))], g(0, w="पाँच क्लिक", fx="pop"), 46)}</div>
<div style="position:absolute;inset:0" {g(1, .05)}>{show("number", 70, 240, 1080, 780, [(1, None, 0, "cancel_why", [330, 170, 900], None), (1, "कारण", 0, "cancel_why", None, mid("cancel_yes")), (1, "कैंसल", .5, "cancelled", [330, 220, 900], None), (1, "नंबर लिस्ट", 0, "list", [30, 170, 760], None)], g(1, .05, fx="pop"))}
{card(1190, 240, 660, 780, f'<h3 style="font-size:44px;color:{YEL}">📋 For the accountant</h3>' + "".join(f'<div style="display:flex;justify-content:space-between;align-items:center;border-top:2px solid #35507c;padding:26px 0;font:700 33px JB;color:{RED if r[3] == "cancelled" else "#dbe6f5"}"><span>{r[0]}</span><b>{r[3]}</b></div>' for r in CSVR) + '<p style="font-size:36px;line-height:1.35;margin-top:30px">Every month as one file for Excel, also the cancelled bills</p>', g(1, w="महीने", fx="pop"), "padding:44px 46px")}</div></section>""")

# ---- a client
S.append(f"""<section class="scene" data-scene="client">{ch("FOR YOUR CLIENT", "Two files, then the proof")}
{editor(70, 240, 860, 400, "client.toml", [('shop = "..."', g(0, w="नाम, पता")), ('address = "..."', g(0, w="नाम, पता", d=.2)), ('state = "West Bengal"', g(0, w="नाम, पता", d=.4)), ('gst = "regular"', g(0, w="रजिस्ट्रेशन")), ('gstin = "..."', g(0, w="रजिस्ट्रेशन", d=.3))], 38)}{editor(990, 240, 860, 400, "items.csv", [("product,hsn,rate,above,rate_above", g(0, w="आइटम्स")), ("...", g(0, w="कोड और")), ("...", g(0, w="कोड और", d=.2))], 38)}
{card(70, 680, 540, 340, f'<div style="font-size:84px;line-height:1">🧾</div><h3 style="font-size:42px;margin-top:20px">An old bill of the client</h3>', g(1, w="पुराना बिल", fx="pop"), "padding:44px 44px")}<div style="position:absolute;left:636px;top:780px;font:900 110px Inter;color:{YEL}" {g(1, w="दोनों साथ", fx="pop")}>=</div>{card(750, 680, 540, 340, f'<div style="font-size:84px;line-height:1">🖥️</div><h3 style="font-size:42px;margin-top:20px">The same order in the desk</h3>', g(1, w="दोबारा", fx="pop"), "padding:44px 44px")}{card(1350, 680, 500, 340, f'<div style="font-size:84px;line-height:1">✅</div><h3 style="font-size:42px;margin-top:20px;color:{GRN}">The accountant says yes</h3>', g(1, w="अकाउंटेंट", fx="pop"), "padding:44px 44px")}</section>""")

# ---- limits
lim = lambda i, ic, t, p, w: f'<div style="position:absolute;left:{70 + (i % 3) * 603}px;top:{240 + (i // 3) * 400}px;width:574px;height:370px;border-radius:22px;background:#192c4b;padding:40px 42px;box-sizing:border-box" {g(0, w=w, fx="pop")}><div style="font-size:78px;line-height:1">{ic}</div><h3 style="font-size:43px;margin-top:20px;color:{RED}">{t}</h3><p style="font-size:34px;line-height:1.35;margin-top:10px;color:#dbe6f5">{p}</p></div>'
S.append(f"""<section class="scene" data-scene="agree">{ch("BE HONEST", "What this desk does not do")}
{lim(0, "⚖️", "No tax advice", "the accountant decides", "सलाह")}{lim(1, "🏛️", "Sends nothing", "to the government, no return", "सरकार")}{lim(2, "✍️", "No signature", "ask the accountant how to sign", "दस्तख़त")}{lim(3, "↩️", "No credit note", "for goods that come back", "क्रेडिट")}{lim(4, "🏢", "No e-invoice", "needed above ₹5 crore turnover", "पाँच करोड़")}
{room(1276, 640, 574, 370, put(287, 350, scale(.5, "scl", ("LINES", "20,947.50"), good=True)), g(0, .1, fx="pop", until=1))}{card(1276, 640, 574, 370, f'<div style="font-size:78px;line-height:1">📖</div><h3 style="font-size:43px;margin-top:20px;color:{GRN}">Before real use</h3><p style="font-size:34px;line-height:1.35;margin-top:10px;color:#dbe6f5">README: mailbox and backup</p>', g(0, w="रीडमी", fx="pop"), "padding:40px 42px")}</section>""")

# ---- recap
S.append(f"""<section class="scene" data-scene="recap">{ch("WHAT YOU CAN DO NOW", "From an order to a receipt")}
{show("recap", 70, 240, 900, 640, [(0, None, 0, "paid", [370, 300, 850], None)], g(0, .05, fx="pop"), "your desk, running")}
{"".join(f'<div style="position:absolute;left:1030px;top:{240 + i * 163}px;width:820px;height:148px;border-radius:20px;background:#192c4b;box-shadow:inset 0 0 0 4px {c};display:flex;align-items:center;gap:32px;padding:0 40px;box-sizing:border-box" {g(0, w=w, fx="pop")}><span style="font-size:66px">{ic}</span><b style="font:900 46px Inter;color:{c}">{t}</b></div>' for i, (ic, t, w, c) in enumerate((("🧾", "Order → bill", "बिल, और", YEL), ("💰", "Bill → receipt", "रसीद", GRN), ("1️⃣", "Round only once", "गोल एक", CYA), ("➕", "Total = printed numbers", "कुल वही", RED))))}
{tag(70, 920, "Also for fees, salary and rent", g(0, w="फ़ीस", fx="pop"), "b", 44)}</section>""")
S.append(f"""<section class="scene" data-scene="repo">{ch("FREE CODE", "Take it from GitHub")}
<div class="gh" style="left:70px;top:250px;width:1060px;height:560px" {g(0, fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} projects / <b>invoice-desk</b></div>{"".join(f'<div class="row" style="display:flex;justify-content:space-between;padding:17px 28px;border-top:1px solid #30363d;font:600 32px JB;color:#e6edf3" {g(0, w=w, fx="pop")}><span>📄 {n}</span><span style="font:500 29px Inter;color:#9fb3cf">{t}</span></div>' for n, t, w in (("client.toml", "name, state, GST or not", "पूरा"), ("items.csv", "codes and rates", "कोड"), ("invoice.py", "tax, numbers, payments", "फ़्री"), ("pdf.py", "invoice and receipt", "गिटहब"), ("desk.py", "orders and invoices", "दस हज़ार"), ("tests/paisa_run.py", "10,000 bills", "टेस्ट")))}</div>
{card(1180, 250, 670, 260, two("🧩 Part 5: quotations", "its orders can appear here", f"font-size:46px;color:{GRN}", 36), g(0, w="कोटेशन", fx="pop"), "padding:70px 46px")}{card(1180, 550, 670, 260, two("🗂️ One shop.db for both", "the README shows how", f"font-size:44px;color:{YEL}", 36), g(0, w="जुड़", fx="pop"), "padding:70px 46px")}</section>""")
S.append(f"""<section class="scene" data-scene="challenge">{ch("YOUR TURN", "Check an old bill from home")}
{room(70, 250, 760, 700, put(380, 110, bill(1.9, "bil", True, "?", "₹ ?")), g(0, w="पुराना", fx="pop"))}
{editor(890, 250, 960, 420, "check.py", [("goods = 9975_00      # paise", g(0, w="टैक्स")), ("rate = 5", g(0, w="टैक्स", d=.3)), ("tax = (goods * rate + 50) // 100", g(0, w="पाइथन")), ("print((goods + tax) / 100)", g(0, w="पाइथन", d=.4))], 40)}
{tag(890, 720, "Does it fit to the last paisa?", g(1, w="पैसे-पैसे", fx="pop"), "", 46)}{tag(890, 815, "Write only the difference", g(1, w="बस", fx="pop"), "b", 46)}{tag(890, 905, "No names, no numbers of the bill", g(1, w="नाम", fx="pop"), "b", 38)}</section>""")
S.append(f"""<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:270px;width:1660px;font-size:84px" {g(0, w="काग़ज़")}>“Where money is written,</div><div class="quote" style="left:130px;top:410px;width:1660px;color:#ffd43b;font-size:84px" {g(0, w="अंदाज़ा")}>do not guess.”</div>
{card(130, 770, 960, 150, '<p style="margin:0">Ideas for later</p><h3>An alert before the stock runs out</h3>', g(1, .1, fx="pop"), "padding:22px 30px")}<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div></section>""")

JS = SCRJS + "(function(){" + LOBJS + BAZJS + r"""
const cl=(x)=>Math.max(0,Math.min(1,x)),eo=(x)=>1-Math.pow(1-cl(x),3),io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},sm=(a,b,x)=>cl((x-a)/(b-a));
const back=(x)=>{x=cl(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const cam=(K,t)=>{let c=K[0][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];c={};for(const k in A)c[k]=A[k]+(B[k]-A[k])*u;}if(t>=K[K.length-1][0])c=K[K.length-1][1];return c;};
const place=(w,c,t)=>{const q=Math.sin(t*.7)*.5;w.style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+q*.3}deg) rotateY(${c.yaw+q}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;};
const cap=(e,list,at,t,on)=>{let i=0;at.forEach((x,k)=>{if(t>=x)i=k});e.querySelector('b').textContent='0'+(i+1);e.querySelector('span').textContent=list[i];const q=t-at[i];e.style.opacity=on*cl(q/.35);e.style.transform=`translateX(${(1-eo(q/.5))*-30}px)`;};
const V=(x,y,z,d,yaw,pitch)=>({x,y,z,d,yaw,pitch});
const pin=(e,x,y,z,on,off,t)=>{const v=back(sm(on,on+.4,t));e.style.transform=`translate3d(${x}px,${y}px,${z}px)`;e.style.opacity=sm(on,on+.15,t)*(1-sm(off,off+.25,t));e.firstElementChild.style.transform=`translate(-50%,-100%) scale(${.7+.3*v})`;};
const way=(K,t)=>{let p=K[0][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0]));p=K[i][1]+(K[i+1][1]-K[i][1])*u;}return p;};
const put=(e,x,y,z,o,r,k)=>{e.style.transform=`translate3d(${x}px,${y}px,${z}px) rotateZ(${r||0}deg) scale(${k||1})`;e.style.opacity=o;};
window.LIVE.zidle=function(el,t){tilt(el,(+el.dataset.d||0)+Math.sin(t*1.7)*.8);el.querySelectorAll('.bil').forEach((e,i)=>{e.style.transformOrigin='50% 0';e.style.transform=`rotate(${Math.sin(t*1.5+i)*2}deg)`;});};
window.LIVE.zhook=function(el,t,s){
 const st=s.steps,L=s.lens,q=(x)=>el.querySelector(x),a=st[0],b=st[1],c=st[2],d0=a+.35,bk=b+L[1]*.62,fix=c+L[2]*.28,sm1=c+L[2]*.45;
 el.querySelectorAll('.b0 .bil,.w3 .bil').forEach((e,i)=>{e.style.transformOrigin='50% 0';e.style.transform=`rotate(${Math.sin(t*1.4+i)*2.4}deg)`;});
 // the four half coins fall into the left pan, one after the other
 let load=0;[0,1,2,3].forEach(i=>{const x=d0+i*.36,u=sm(x,x+.34,t),e=q('.c'+(i+1)),out=sm(fix,fix+.5,t);load+=sm(x+.3,x+.45,t);put(e,105+i*46,-560+u*u*(470+load*12.8),-215,(t>x-.02?1:0)*(1-out),u*200,.72);});
 const wob=Math.exp(-Math.max(0,t-d0-1.4)*1.6)*Math.sin((t-d0-1.4)*7)*2.4*(t>d0+1.4?1:0),lvl=io(sm(fix,fix+.9,t)),swing=Math.exp(-Math.max(0,t-fix-.9)*1.8)*Math.sin((t-fix-.9)*7)*2*(t>fix+.9?1:0);
 tilt(el.querySelector('.scl').parentNode,(-2.4*load+wob)*(1-lvl)+swing);
 const lab=q('.scl .pl text:last-child');if(lab){lab.textContent=t>fix+.4?'20,947.50':'20,947.52';lab.setAttribute('fill',t>fix+.4?'#2c9a5b':'#d8433b');}
 el.querySelectorAll('.w3 .mrk').forEach((e,i)=>{const n=i,at=b+.25+n*.16;const v=t<b?0:back(sm(at,at+.35,t));e.style.opacity=n<10?sm(at,at+.1,t):1;});
 const hit=sm1+.55,dn=sm(sm1+.2,hit,t)*(1-sm(hit+.2,hit+.6,t));put(q('.b0'),1330,-190,-230,1);put(q('.s0'),1330,-190+dn*180+(1-sm(sm1-.4,sm1,t))*-60,-215,sm(sm1-.4,sm1-.1,t)*(1-sm(hit+.6,hit+1,t)));put(q('.p0'),1330,-25,-222,t>hit?1:0,0,1+.5*(1-sm(hit,hit+.18,t)));
 pin(q('.b1'),190,-330,-120,d0+1.5,b-.25,t);pin(q('.b2'),-1450,-430,-120,b+L[1]*.3,bk+.4,t);pin(q('.b3'),480,-370,-120,fix+.7,sm1+.1,t);
 place(q('.w3'),cam([[0,V(250,-110,-250,380,8,-2)],[d0+1.4,V(300,-90,-250,520,4,-3)],[b-.15,V(400,-60,-250,760,-3,-3)],[b+.7,V(-1000,-140,-250,640,-7,-1)],[bk,V(-2350,-140,-250,620,4,-1)],[c-.1,V(-1500,-110,-250,1500,3,-3)],[fix,V(430,-110,-250,600,-5,-3)],[sm1-.3,V(520,-90,-250,640,2,-3)],[hit,V(1300,-110,-230,470,6,-2)],[hit+1.1,V(1260,-90,-240,620,3,-3)],[c+L[2]*.86,V(500,-190,-250,1900,-4,-5)],[s.dur+1,V(300,-200,-250,1700,3,-4)]],t),t);
 cap(q('.hcap'),['Four half paise tip the scale','10,000 bills: every fourth one is wrong','Now every paisa fits','PDF, email and receipt'],[.3,b+.2,fix-.2,sm1-.1],t,1-sm(c+L[2]*.7,c+L[2]*.74,t));
 el.querySelectorAll('.hchips .chip').forEach((x,i)=>{const at=c+L[2]*[.75,.79,.83][i],v=back(sm(at,at+.4,t));x.style.opacity=sm(at,at+.2,t);x.style.transform=`translateY(${(1-v)*40}px)`;});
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
