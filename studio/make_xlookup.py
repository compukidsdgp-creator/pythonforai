#!/usr/bin/env python3
"""Builds templates/pfa_xlookup.html: VLOOKUP, INDEX-MATCH and XLOOKUP on one bill. World: a wooden shop shelf that IS the table. A robot counts its columns, a team of two shares the work, a drone flies straight.
Every number on the screen comes from projects/lookup-doctor/tests/calc_run.json, the real run in LibreOffice of 29 December 2026."""
import html
import json
import re
import sys
from pathlib import Path

from shop import SHOPCSS, drone, icon as pic, kid, robot, wall

HERE = Path(__file__).resolve().parent
PRO = HERE.parent / "projects/lookup-doctor"
sys.path.insert(0, str(PRO))
import doctor  # noqa: E402
import make_workbook as wb  # noqa: E402

src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, ch, g, typed, icon = (NS[k] for k in ("CSS", "ch", "g", "typed", "icon"))
INTRO, V2CSS, LIVEJS, HOOK_CSS = (NS[k] for k in ("INTRO", "V2CSS", "LIVEJS", "HOOK_CSS"))
SPEC = json.loads((HERE / "specs/pfa_xlookup.json").read_text(encoding="utf-8"))
SAY = {s["id"]: s["say"] for s in SPEC["scenes"]}
val = lambda x: x if isinstance(x, str) else next(iter(x.values()))
RUN = json.loads((PRO / "tests/calc_run.json").read_text(encoding="utf-8"))
P = {p[0]: p[1:] for p in wb.PRICES}
rs = lambda n: f"₹{int(n):,}"
OLD, NEW = int(RUN["before"]["Bill"][-1][5]), int(RUN["after"]["Bill"][-1][5])
COST = sum(q * P[c][2] for c, q in wb.BILL)
assert NEW == COST and RUN["after"]["Bill"][-1][6:] == [str(OLD)] * 2
NOF = RUN["before"]["Without FALSE"][1:]
MORE = {r[0]: r[1] for r in RUN["before"]["More"][1:]}

card = lambda x, y, w, h, body, a, extra="": f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" {a}>{body}</div>'
tag = lambda x, y, t, a, cls="", size=27: f'<div class="tag {cls}" style="left:{x}px;top:{y}px;font-size:{size}px" {a}>{t}</div>'
two = lambda t, p, c="", q=28: f'<h3 style="font-size:38px;{c}">{t}</h3><p style="font-size:{q}px;margin-top:8px;color:#dbe6f5">{p}</p>'
term = lambda x, y, w, h, name, lines, a, size=27: f'<div class="win term" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {a}><div class="bar"><i></i><i></i><i></i><span class="nm">{name}</span></div><div class="body" style="font-size:{size}px;line-height:1.6">{"".join(lines)}</div></div>'
tl = lambda t, a, c="": f'<span class="cl {c}" {a}>{t}</span>'
PS = '<span class="ps">$</span> '
A, B, C, D = "#7fb0ff", "#ffb36b", "#ff8fb1", "#8ce0a8"          # the parts of a formula keep one colour everywhere

XCSS = """<style>
.sh{position:absolute;background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 24px 60px #0007;font-family:Inter}
.sh .c{position:absolute;box-sizing:border-box;border-right:1px solid #d5dce6;border-bottom:1px solid #d5dce6;color:#1c2a40;font-weight:600;display:flex;align-items:center;padding:0 14px;white-space:nowrap}
.sh .c.h{background:#e8eef6;color:#5a6b85;font-weight:700;justify-content:center;padding:0}.sh .c.t{background:#13213a;color:#fff;font-weight:800}
.mk{position:absolute;border:5px solid #ffd43b;border-radius:8px;box-sizing:border-box;box-shadow:0 0 0 4px #ffd43b44}
.fx{position:absolute;background:#0f1b30;border:2px solid #2c4570;border-radius:20px;font:800 44px/1 JB;color:#fff;white-space:nowrap;display:flex;align-items:center;padding:0 34px;box-sizing:border-box;font-variant-ligatures:none}
.fx .p{position:relative;display:inline-block;padding:14px 2px;border-radius:10px}.lb{position:absolute;font:700 27px/1.25 Inter;text-align:center;white-space:nowrap}
.bigg{font:900 92px/1 'Inter Display',Inter;letter-spacing:-4px}
</style>"""
S = []


def prog(on=None, done=()):
    names = ["1 VLOOKUP", "2 INDEX-MATCH", "3 XLOOKUP", "4 Your files"]
    return '<div class="prog">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


def sheet(x, y, widths, head, rows, rh, size, a, name="", at=None, first=1, letters=True):
    """A plain spreadsheet of our own drawing. at(r, c) may give attributes for one cell."""
    h0, w0 = (rh * .74 if letters else 0), 54
    out, top = [], 0
    if letters:
        cx = w0
        out.append(f'<div class="c h" style="left:0;top:0;width:{w0}px;height:{h0}px"></div>')
        for i, w in enumerate(widths):
            out.append(f'<div class="c h" style="left:{cx}px;top:0;width:{w}px;height:{h0}px;font-size:{size * .8:.0f}px">{chr(65 + i)}</div>')
            cx += w
        top = h0
    for r, row in enumerate([head] + rows):
        cx = w0
        out.append(f'<div class="c h" style="left:0;top:{top}px;width:{w0}px;height:{rh}px;font-size:{size * .8:.0f}px">{first + r}</div>')
        for c, (v, w) in enumerate(zip(row, widths)):
            z = (at(r, c) if at else "") or ""
            out.append(f'<div class="c{" t" if r == 0 else ""}" style="left:{cx}px;top:{top}px;width:{w}px;height:{rh}px;font-size:{size}px"><span {z}>{v}</span></div>')
            cx += w
        top += rh
    return f'<div class="sh" style="left:{x}px;top:{y}px;width:{w0 + sum(widths)}px;height:{top:.0f}px" {a}>{"".join(out)}</div>'


def cellbox(x, y, widths, rh, r, c, n=1, letters=True, m=1):
    """Where a frame must sit to go round cell (r, c), n rows high and m columns wide."""
    return f'left:{x + 54 + sum(widths[:c])}px;top:{y + (rh * .74 if letters else 0) + r * rh:.0f}px;width:{sum(widths[c:c + m])}px;height:{rh * n}px'


mark = lambda box, a, col="#ffd43b": f'<div class="mk" style="{box};border-color:{col};box-shadow:0 0 0 4px {col}44" {a}></div>'
mono = .6                                                         # width of one JetBrains Mono letter


def formula(x, y, w, parts, size=44, h=104):
    """parts: (text, colour, attributes, label). The label stands under its part."""
    n = sum(len(p[0]) for p in parts) * size * mono
    px, out, lab = x + (w - n) / 2, [], []
    for t, c, a, l in parts:
        out.append(f'<span class="p" style="color:{c or "#fff"}" {a}>{html.escape(t).replace(" ", "&nbsp;")}</span>')
        if l: lab.append(f'<div class="lb" style="left:{px + len(t) * size * mono / 2 - 200:.0f}px;top:{y + h + 14}px;width:400px;color:{c}" {a}>{l}</div>')
        px += len(t) * size * mono
    return f'<div class="fx" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;font-size:{size}px;justify-content:center;gap:0;padding:0">{"".join(out)}</div>{"".join(lab)}'


SHOW = ["K103", "K112", "K101", "K107", "K104"]
WALL = wall([(c, *P[c]) for c in SHOW])
paper = lambda x, y, w, h, body, a="", extra="": f'<div class="ppr" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" {a}>{body}</div>'
ROOM = '<div style="position:absolute;inset:0;background:radial-gradient(1300px 800px at 50% 20%,#ffd58a,#d98a3d 38%,#7a3f1c 70%,#331809)"></div>'
LAMPS = "".join(f'<div class="n9" style="transform:translate3d({x}px,-980px,{z}px)"><div style="position:absolute;left:-3px;top:-600px;width:6px;height:640px;background:#2a1608"></div><div style="position:absolute;left:-90px;top:30px;width:180px;height:90px;border-radius:90px 90px 10px 10px;background:#2f6f63"></div><div style="position:absolute;left:-330px;top:-190px;width:660px;height:660px;border-radius:50%;background:radial-gradient(circle,#fff0b8dd,#ffd57a44 35%,transparent 68%)"></div></div>' for x, z in ((-900, 260), (260, 320), (1420, 260)))
FLOOR = '<div class="n9" style="transform:translate3d(-3200px,690px,-900px)"><div style="position:absolute;width:7000px;height:900px;background:repeating-linear-gradient(90deg,#4a2712 0 180px,#542d15 180px 360px)"></div></div>'
BACK = '<div class="n9" style="transform:translate3d(-3400px,-2100px,-420px)"><div style="position:absolute;width:7400px;height:2800px;background:repeating-linear-gradient(90deg,#24695e 0 150px,#2a7568 150px 300px)"></div></div>'

# 1 ---- cold open
S.append(f"""<section class="scene" data-scene="hook">{XCSS}{SHOPCSS}{V2CSS}{HOOK_CSS}
<div class="hk" data-live="xhook">{ROOM}<div class="st3"><div class="w3">{BACK}{FLOOR}<div class="n9 wl">{WALL}</div>
<div class="n9 frm" style="width:318px;height:224px;border:14px solid #ffd43b;border-radius:16px;box-sizing:border-box;box-shadow:0 0 50px #ffd43b"></div>
<div class="n9 rb">{robot(.95)}</div><div class="n9 k1">{kid("#7f8cff", "#3f49b8", "lens", 1.05)}</div><div class="n9 k2">{kid("#ff9ec4", "#c04a7f", "hook", 1.05)}</div><div class="n9 dr">{drone(1.05)}</div>
<div class="n9 bl"><div class="ppr" style="left:-290px;top:-330px;width:580px;height:660px;padding:44px 48px"><div style="font:900 66px 'Inter Display',Inter;border-bottom:4px dashed #c9bfa5;padding-bottom:22px">🧾 Bill</div>
<div style="display:flex;justify-content:space-between;font:700 42px/1 Inter;margin-top:44px"><span>Total</span><b class="tt">{rs(OLD)}</b></div><div style="display:flex;justify-content:space-between;font:700 42px/1 Inter;margin-top:34px;color:#6b7686"><span>We paid</span><b>{rs(COST)}</b></div>
<div class="pf" style="margin-top:48px;border-radius:18px;background:#1f8f56;color:#fff;padding:26px 30px"><div style="font:700 38px Inter">Profit</div><div class="pv" style="font:900 118px/1.05 'Inter Display',Inter;letter-spacing:-5px">{rs(OLD - COST)}</div></div></div></div>
<div class="n9 ne"><div style="position:absolute;left:-250px;top:-60px;width:500px;height:120px;border-radius:28px;background:#fff;color:#1f8f56;font:800 50px/120px Inter;text-align:center;box-shadow:0 26px 60px #0008">✓ No error</div></div>
{LAMPS}</div></div><div class="vig"></div><div style="position:absolute;left:0;right:0;top:0;height:150px;background:linear-gradient(#0c1a24f0,#0c1a2400)"></div><div class="hcap"><b>01</b><span></span></div>
<div class="hchips"><div class="chip y">VLOOKUP</div><div class="chip">INDEX-MATCH</div><div class="chip y">XLOOKUP</div></div></div></section>""")
S.append(INTRO)

# 3 ---- the practice file
W1, ROWS = [110, 250, 130, 190, 190], [(c, *P[c]) for c in P]
X1, Y1, H1 = 70, 262, 53
S.append(f"""<section class="scene" data-scene="file">{prog()}{ch("THE PRACTICE FILE", "One small shop, one bill")}
{sheet(X1, Y1, W1, ["Code", "Item", "Pack", "Buying", "Selling"], ROWS, H1, 27, g(0, fx="pop"))}
{"".join(mark(cellbox(X1, Y1, W1, H1, 0, c, 13), g(0, w=w, until=1), col) for c, w, col in ((0, "कोड", "#ffd43b"), (1, "नाम", "#ffd43b"), (2, "पैक", "#ffd43b"), (3, "ख़रीद का भाव", "#ef4444"), (4, "बेचने का भाव", "#1f8f56")))}
{tag(820, 216, "Prices", g(0, w="शीट", fx="pop"), "b", 27)}{tag(1080, 216, "sample data", g(0, w="बारह चीज़ें", fx="pop"), "", 24)}
{sheet(1060, 262, [170, 120, 220, 226], ["Code", "Qty", "Price", "Total"], [[c, q, "?", ""] for c, q in wb.BILL], 78, 34, g(1, w="दूसरी शीट", fx="pop"), at=lambda r, c: g(1, w="गिनती") if r and c == 1 else g(1, w="भाव", fx="pulse") if r and c == 2 else "")}
{tag(1650, 216, "Bill", g(1, w="बिल", fx="pop"), "b", 27)}
{mark(cellbox(1060, 262, [170, 120, 220, 226], 78, 1, 2, 5), g(1, w="अपने आप"))}
{card(1060, 820, 790, 190, two("Lookup = find the price by its code", "Three formulas can do it.", "font-size:42px", 33), g(1, w="लुकअप", fx="pop"), "padding:42px 44px")}</section>""")

# 4 ---- VLOOKUP
W2, R2 = [200, 300, 200, 260, 260], ["K101", "K107", "K105", "K104"]
X2, Y2, H2 = 322, 600, 74
S.append(f"""<section class="scene" data-scene="vlook">{prog(1)}{ch("WAY 1", "VLOOKUP: four parts")}
{formula(70, 262, 1780, [("=VLOOKUP(", "", g(0, w="वी-लुकअप"), ""), ("A2", A, g(0, w="क्या खोजना"), "what to find<br><b>K104</b>"), (",", "", g(0, w="क्या खोजना"), ""), ("Prices!$A$2:$E$13", B, g(0, w="टेबल"), "in which table"), (",", "", g(0, w="टेबल"), ""), ("5", C, g(0, w="कौन-सा कॉलम"), "which<br>column"), (",", "", g(0, w="फ़ॉल्स"), ""), ("FALSE", D, g(0, w="फ़ॉल्स"), "exactly<br>this code"), (")", "", g(0, w="फ़ॉल्स"), "")], 50, 116)}
{sheet(X2, Y2, W2, ["Code", "Item", "Pack", "Buying", "Selling"], [(c, *P[c]) for c in R2], H2, 34, g(0, w="टेबल", fx="pop"), first=9).replace('font-size:27px">9</div>', 'font-size:27px">1</div>')}
{mark(cellbox(X2, Y2, W2, H2, 0, 0, 5), g(1, w="बाएँ", until=2), A)}{mark(cellbox(X2, Y2, W2, H2, 4, 0), g(1, w="खोजता"))}
{"".join(f'<div style="position:absolute;left:{X2 + 54 + sum(W2[:i]) + W2[i] / 2 - 32:.0f}px;top:{Y2 - 74}px;width:64px;height:64px;border-radius:50%;background:{C};color:#3a0f1e;font:900 38px/64px Inter;text-align:center" {g(1, w=w, fx="pop")}>{i + 1}</div>' for i, w in enumerate(("एक, दो", "दो, तीन", "तीन, चार", "चार, पाँच", "पाँच।")))}
{mark(cellbox(X2, Y2, W2, H2, 4, 4), g(1, w="चाय"), "#1f8f56")}<div style="position:absolute;left:86px;top:760px" {g(1, w="खोजता", fx="pop")}><div data-live="xbob" style="position:relative;width:200px;height:200px;margin-left:100px">{robot(.72)}</div></div>
<div style="position:absolute;left:1632px;top:790px;width:220px;text-align:center" {g(1, w="दो सौ साठ", fx="pop")}><div class="bigg" style="color:#58c17c">₹260</div><p style="font:700 32px Inter;color:#fff;margin-top:14px">Tea ✓</p></div></section>""")

# 5 ---- without FALSE
bad = {r[0]: r[1] != r[2] for r in NOF}
nb = sum(bad.values())
assert nb == 8 and [r[1:] for r in NOF if r[0] == "K108"] == [["480", "28"]] and P["K103"][3] == 480
S.append(f"""<section class="scene" data-scene="nofalse">{prog(1)}{ch("TRAP 1", "One word is missing")}
{formula(70, 250, 1780, [("=VLOOKUP(", "", "", ""), ('"K108"', A, "", ""), (",Prices!$A$2:$E$13,5", "", "", ""), (",FALSE", "#ff8f8f", "", ""), (")", "", "", "")], 46, 100)}
<div style="position:absolute;left:{70 + 890 - 42 * 46 * mono / 2 + 36 * 46 * mono:.0f}px;top:296px;width:{5 * 46 * mono:.0f}px;height:10px;border-radius:5px;background:#ef4444" {g(0, w="हटाकर", fx="grow", dur=.4)}></div>
{card(70, 380, 860, 300, f'<div style="display:flex;gap:44px;align-items:center;height:100%">{pic("K108", 190)}<div><p style="font-size:34px;margin:0;color:#dbe6f5">Salt, the real price</p><div class="bigg" style="color:#58c17c;margin-top:16px;font-size:120px">₹28</div></div></div>', g(0, w="नमक", fx="pop"), "padding:0 50px")}
{card(990, 380, 860, 300, f'<div style="display:flex;gap:44px;align-items:center;height:100%">{pic("K103", 190)}<div><p style="font-size:34px;margin:0;color:#dbe6f5">The answer without FALSE</p><div class="bigg" style="color:#ff8f8f;margin-top:16px;font-size:120px">₹480</div></div></div>', g(0, w="चार सौ अस्सी", fx="pop"), "padding:0 50px;box-shadow:inset 0 0 0 5px #ef4444aa")}{tag(1460, 630, "the price of rice!", g(0, w="चावल", fx="pop"), "r", 34)}
<p style="position:absolute;left:70px;top:715px;margin:0;font:700 32px Inter;color:#dbe6f5" {g(1, fx="pop")}>Our list, from top to bottom. It is not in order:</p>
{"".join(f'<div style="position:absolute;left:{70 + i * 149.5:.0f}px;top:775px;width:138px;height:76px;border-radius:14px;background:#0f1b30;border:2px solid {"#ffd43b" if r[0] in ("K103", "K108") else "#2c4570"};box-sizing:border-box;color:{"#ffd43b" if r[0] in ("K103", "K108") else "#fff"};font:800 34px/72px JB;text-align:center" {g(1, w="लिस्ट", fx="pop", d=i * .05)}>{r[0]}</div>' for i, r in enumerate(NOF))}
{"".join(f'<div style="position:absolute;left:{70 + i * 149.5:.0f}px;top:862px;width:138px;height:56px;border-radius:12px;background:{"#ef4444" if bad[r[0]] else "#58c17c"};color:{"#fff" if bad[r[0]] else "#0c2a17"};font:800 28px/56px Inter;text-align:center" {g(2, w="बारह", fx="pop", d=i * .08)}>{"✗" if bad[r[0]] else "✓"} {r[1] if r[1] != "#N/A" else "N/A"}</div>' for i, r in enumerate(NOF))}
{tag(70, 946, "Without FALSE, Excel may take a nearby code", g(1, w="पास वाले", fx="pop", until=2), "", 36)}{tag(70, 946, f"{nb} of 12 are wrong", g(2, w="ग़लत", fx="pop"), "r", 40)}{tag(560, 946, "Codes and names: always write FALSE", g(2, w="फ़ॉल्स", fx="pop"), "g", 40)}<p style="position:absolute;right:70px;top:946px;margin:0;font:500 25px/1.35 Inter;color:#9fb3cf;text-align:right" {g(2, w="टेस्ट")}>Test in LibreOffice 26.8. Your Excel<br>may show another wrong price.</p></section>""")

# 6 ---- a new column
S.append(f"""<section class="scene" data-scene="newcol">{prog(1)}{ch("TRAP 2", "We add one column")}
<div data-live="xins" style="position:absolute;left:70px;top:262px;width:1780px;height:420px">{"".join(f'<div class="ic" data-c="{k}" style="position:absolute;top:70px;width:{w}px;height:350px;overflow:hidden;border-radius:12px;box-shadow:0 18px 44px #0007;background:#fff"><div class="hh" style="height:72px;background:{"#2c5480" if k == "n" else "#13213a"};color:#fff;font:800 34px/72px Inter;text-align:center">{h}</div>' + "".join(f'<div style="height:69px;border-bottom:2px solid #d5dce6;box-sizing:border-box;font:600 34px/67px Inter;color:#1c2a40;text-align:center">{v}</div>' for v in vs) + "</div>" for k, h, w, vs in ((0, "Code", 220, R2), (1, "Item", 330, [P[c][0] for c in R2]), ("n", "Shelf", 220, ["A1", "B2", "B1", "C1"]), (2, "Pack", 230, [P[c][1] for c in R2]), (3, "Buying", 270, [rs(P[c][2]) for c in R2]), (4, "Selling", 270, [rs(P[c][3]) for c in R2])))}
{"".join(f'<div class="nn" data-i="{i}" style="position:absolute;top:0;width:58px;height:58px;border-radius:50%;background:{C};color:#3a0f1e;font:900 34px/58px Inter;text-align:center">{i + 1}</div>' for i in range(6))}<div class="fr" style="position:absolute;top:62px;height:366px;border:8px solid #ffd43b;border-radius:16px;box-sizing:border-box"></div></div>
{formula(70, 715, 900, [("=VLOOKUP(…,", "", g(0, w="फ़ॉर्मूले"), ""), ("5", C, g(0, w="पाँच", fx="pulse"), ""), (",FALSE)", "", g(0, w="फ़ॉर्मूले"), "")], 46, 96)}{tag(990, 738, "still 5", g(0, w="वैसा ही", fx="pop"), "", 34)}
{card(70, 840, 560, 180, f'<p style="margin:0;font-size:30px;color:#9fb3cf">Bill before</p><div class="bigg" style="margin-top:8px;font-size:80px">{rs(OLD)}</div>', g(1, w="पंद्रह सौ", fx="pop"), "padding:26px 40px")}{card(660, 840, 560, 180, f'<p style="margin:0;font-size:30px;color:#9fb3cf">Bill now, no error</p><div class="bigg" style="margin-top:8px;font-size:80px;color:#ff8f8f">{rs(NEW)}</div>', g(1, w="तेरह सौ", fx="pop"), "padding:26px 40px")}
{card(1250, 715, 600, 305, f'<p style="margin:0;font-size:34px;color:#dbe6f5">Profit: {rs(OLD - COST)} <span style="color:#ff8f8f">→</span></p><div class="bigg" style="margin-top:22px;font-size:170px;color:#ff8f8f" {g(1, w="ज़ीरो", fx="pop")}>₹0</div>', g(1, w="दो सौ बयालीस", fx="pop"), "padding:36px 44px;box-shadow:inset 0 0 0 5px #ef4444aa")}</section>""")

# 7 ---- INDEX-MATCH
W7 = [180, 230, 210]
S.append(f"""<section class="scene" data-scene="im">{prog(2, (1,))}{ch("WAY 2", "INDEX-MATCH: a team of two")}
{formula(70, 250, 1780, [("=INDEX(", "#ff9ec4", g(0, w="इंडेक्स-मैच"), ""), ("Prices!$E$2:$E$13", B, g(0, w="इंडेक्स-मैच"), "the price column"), (",", "", g(0, w="इंडेक्स-मैच"), ""), ("MATCH(", "#a9b2ff", g(0, w="इंडेक्स-मैच"), ""), ("A2", A, g(0, w="इंडेक्स-मैच"), ""), (",", "", g(0, w="इंडेक्स-मैच"), ""), ("Prices!$A$2:$A$13", A, g(0, w="इंडेक्स-मैच"), "the code column"), (",0)", D, g(0, w="इंडेक्स-मैच"), "0 = exact"), (")", "#ff9ec4", g(0, w="इंडेक्स-मैच"), "")], 40, 100)}
<div class="card" style="left:70px;top:440px;width:560px;height:350px" {g(0, w="मैच बताता", fx="pop")}><div data-live="xbob" style="position:absolute;left:150px;top:130px">{kid("#7f8cff", "#3f49b8", "lens", 1)}</div><div style="position:absolute;left:310px;top:62px"><h3 style="font-size:44px;color:#a9b2ff">MATCH</h3><p style="font-size:29px;margin-top:8px;color:#dbe6f5">Which row?</p></div><div style="position:absolute;left:40px;right:40px;bottom:30px;font:800 44px Inter;color:#fff" {g(0, w="लाइन में", fx="pop")}>K104 → row <span style="color:#ffd43b">12</span></div></div>
<div class="card" style="left:1290px;top:440px;width:560px;height:350px" {g(0, w="उसी लाइन", fx="pop")}><div data-live="xbob" style="position:absolute;left:150px;top:130px">{kid("#ff9ec4", "#c04a7f", "hook", 1)}</div><div style="position:absolute;left:310px;top:62px"><h3 style="font-size:44px;color:#ff9ec4">INDEX</h3><p style="font-size:29px;margin-top:8px;color:#dbe6f5">What is in it?</p></div><div style="position:absolute;left:40px;right:40px;bottom:30px;font:800 44px Inter;color:#fff" {g(0, w="भाव ले", fx="pop")}>row 12 → <span style="color:#58c17c">₹260</span></div></div>
{sheet(660, 440, [170, 190, 185], ["Code", "Item", "Selling"], [("K101", "Wheat flour", 240), ("K107", "Toor dal", 150), ("K105", "Jaggery", 70), ("K104", "Tea", 260)], 70, 30, g(0, fx="pop"), first=0, letters=False).replace('font-size:24px">0</div>', 'font-size:24px"></div>').replace('font-size:24px">1</div>', 'font-size:24px">9</div>').replace('font-size:24px">2</div>', 'font-size:24px">10</div>').replace('font-size:24px">3</div>', 'font-size:24px">11</div>').replace('font-size:24px">4</div>', 'font-size:24px">12</div>')}
{mark(cellbox(660, 440, [170, 190, 185], 70, 4, 0, letters=False), g(0, w="लाइन में"), "#7f8cff")}{mark(cellbox(660, 440, [170, 190, 185], 70, 4, 2, letters=False), g(0, w="भाव ले"), "#ff6fa8")}
{card(70, 825, 860, 195, two("No counting", "You point at the price column itself.", "font-size:46px;color:#ffd43b", 33), g(1, w="गिनना", fx="pop"), "padding:46px 44px")}{card(960, 825, 890, 195, f'<p style="margin:0;font-size:31px;color:#dbe6f5">Bill after the new column</p><div class="bigg" style="margin-top:14px;font-size:86px;color:#58c17c">{rs(OLD)} ✓</div>', g(1, w="नया कॉलम", fx="pop"), "padding:34px 44px")}</section>""")

# 8 ---- XLOOKUP
S.append(f"""<section class="scene" data-scene="xl">{prog(3, (1, 2))}{ch("WAY 3", "XLOOKUP: straight to the answer")}
{formula(70, 262, 1780, [("=XLOOKUP(", "", g(0, w="एक्स-लुकअप"), ""), ("A2", A, g(0, w="क्या खोजना"), "what to find"), (",", "", g(0, w="क्या खोजना"), ""), ("Prices!$A$2:$A$13", A, g(0, w="कहाँ"), "where to look"), (",", "", g(0, w="कहाँ"), ""), ("Prices!$E$2:$E$13", B, g(0, w="कौन-सा कॉलम"), "what to bring back"), (',"Not found"', D, g(1, w="अपना संदेश"), "your own message"), (")", "", g(0, w="एक्स-लुकअप"), "")], 38, 110)}
<div class="card" style="left:70px;top:470px;width:1060px;height:310px;overflow:hidden" {g(0, w="कहाँ", fx="pop")}><div data-live="xfly" style="position:absolute;inset:0"><div style="position:absolute;left:60px;top:120px;background:#10253f;color:#ffd43b;font:800 60px/104px JB;padding:0 34px;border-radius:18px;box-shadow:0 0 0 4px #7fb0ff">K104</div><div class="bm" style="position:absolute;left:290px;top:165px;height:12px;border-radius:6px;background:linear-gradient(90deg,#37c08a00,#37c08a)"></div><div class="dn" style="position:absolute;top:120px">{drone(.72)}</div><div class="pr9" style="position:absolute;right:56px;top:104px;background:#1f8f56;color:#fff;font:900 84px/136px Inter Display,Inter;padding:0 38px;border-radius:22px">₹260</div></div></div>
{card(1160, 470, 690, 310, two("Exact by itself", "No column number.<br>No FALSE to forget.", "font-size:52px;color:#ffd43b", 38), g(0, w="आदत", fx="pop"), "padding:62px 50px")}
{card(70, 815, 860, 205, f'<p style="margin:0;font-size:31px;color:#dbe6f5">K199 is not in the list</p><div style="font:900 66px Inter Display,Inter;margin-top:16px;color:#ffd43b" {g(1, w="नॉट फ़ाउंड", fx="pop")}>{MORE["A code that is not there: XLOOKUP"]}</div>', g(1, w="न मिले", fx="pop"), "padding:36px 44px")}{card(960, 815, 890, 205, f'<p style="margin:0;font-size:31px;color:#dbe6f5">Bill after the new column</p><div class="bigg" style="margin-top:14px;font-size:90px;color:#58c17c">{rs(OLD)} ✓</div>', g(1, w="नया कॉलम", fx="pop"), "padding:36px 44px")}</section>""")

# 9 ---- left, and from the end
W9 = [300, 200, 200]
DAL = [p for p in wb.PURCHASES if p[1] == "K107"]
assert MORE["Last price of K107 (search from the end)"] == "128" == str(DAL[-1][2])
S.append(f"""<section class="scene" data-scene="power">{prog(3, (1, 2))}{ch("WAY 3", "Two more things XLOOKUP can do")}
<div class="card" style="left:70px;top:250px;width:860px;height:770px" {g(0, fx="pop")}><h3 style="font-size:46px;padding:38px 44px 0">⬅ It can look to the left</h3></div>
<div style="position:absolute;left:130px;top:400px" {g(0, w="बाईं", fx="pop")}><div style="background:#10253f;border-radius:18px;width:300px;height:210px;box-shadow:0 0 0 3px #2c4570;color:#ffd43b;font:800 76px/210px JB;text-align:center"><span {g(0, w="कोड मिल", fx="pop")}>K104</span></div><p style="font:700 29px Inter;color:#9fb3cf;text-align:center;margin-top:14px">Code</p></div>
<svg style="position:absolute;left:445px;top:460px" width="120" height="90" viewBox="0 0 120 90" {g(0, w="नाम दिया", fx="pop")}><path d="M116 45H20M50 12L14 45L50 78" stroke="#ffd43b" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div style="position:absolute;left:580px;top:400px" {g(0, w="चाय", fx="pop")}><div style="background:#fff3d6;border-radius:18px;width:290px;height:210px;display:flex;align-items:center;justify-content:center;gap:16px;color:#4a2c12;font:900 54px Inter">{pic("K104", 120)}Tea</div><p style="font:700 29px Inter;color:#9fb3cf;text-align:center;margin-top:14px">Item</p></div>
{term(110, 700, 780, 170, "formula", [tl('=XLOOKUP("Tea",<span style="color:#7fb0ff">B2:B13</span>,<span style="color:#ffb36b">A2:A13</span>)', typed(0, w="नाम दिया", n=34))], g(0, w="नाम दिया", fx="pop"), 35)}{tag(110, 905, "INDEX-MATCH can do this too", g(0, w="इंडेक्स-मैच", fx="pop"), "b", 32)}
<div class="card" style="left:990px;top:250px;width:860px;height:770px" {g(1, fx="pop")}><h3 style="font-size:46px;padding:38px 44px 0">⬆ It can start at the end</h3></div>
{sheet(1058, 384, [270, 210, 190], ["Date", "Code", "Bought at"], [(d[8:] + (" Jan" if d[5:7] == "01" else " Feb"), c, rs(p)) for d, c, p in wb.PURCHASES], 50, 27, g(1, w="लिस्ट", fx="pop"), letters=False)}
{"".join(mark(cellbox(1058, 384, [270, 210, 190], 50, r, 1, letters=False, m=2), g(1, w="तीन बार", d=k * .25)) for k, r in enumerate((1, 3, 5)))}{mark(cellbox(1058, 384, [270, 210, 190], 50, 5, 2, letters=False), g(1, w="जवाब"), "#1f8f56")}
{term(1030, 745, 780, 170, "formula", [tl('=XLOOKUP("K107",<span style="color:#7fb0ff">B2:B7</span>,<span style="color:#ffb36b">C2:C7</span>,"Not found",0,<span style="color:#ff8fb1">-1</span>)', typed(1, w="छठे", n=40))], g(1, w="सबसे नया", fx="pop"), 26)}{tag(1030, 938, "Newest price: ₹128", g(1, w="एक सौ", fx="pop"), "g", 38)}{tag(1480, 938, "6th part: -1", g(1, w="माइनस एक", fx="pop"), "", 32)}</section>""")

# 10 ---- all three fail
S.append(f"""<section class="scene" data-scene="space">{prog(3, (1, 2))}{ch("BE CAREFUL", "When all three fail")}
<div class="card" style="left:70px;top:250px;width:1780px;height:300px" {g(0, w="कोड", fx="pop")}><p style="padding:34px 50px 0;font-size:32px;color:#dbe6f5;margin:0">The cell looks fine. Look closer:</p>
<div style="position:absolute;left:50px;top:110px;display:flex;gap:12px">{"".join(f'<div style="width:130px;height:146px;border-radius:18px;background:#fff;color:#10253f;font:800 96px/146px JB;text-align:center">{c}</div>' for c in "K104")}<div style="width:130px;height:146px;border-radius:18px;border:6px dashed #ef4444;box-sizing:border-box;background:#ef444433" {g(0, w="स्पेस", fx="pop")}></div></div>
<div style="position:absolute;left:810px;top:140px;font:800 46px/1.35 Inter;color:#ff8f8f" {g(0, w="ख़ाली जगह", fx="pop")}>← a hidden space<br><span style="font:600 33px Inter;color:#eef3fb" {g(0, w="अलग कोड")}>For Excel this is another code.</span></div></div>
{"".join(card(70 + i * 600, 585, 580, 190, f'<h3 style="font-size:40px">{n}</h3><div style="font:800 48px JB;color:#ff8f8f;margin-top:16px">✗ {MORE["A space after the code: " + n]}</div>', g(0, w="फ़ेल", fx="pop", d=i * .2), "padding:36px 42px;box-shadow:inset 0 0 0 4px #ef444466") for i, n in enumerate(("VLOOKUP", "INDEX-MATCH", "XLOOKUP")))}
{formula(70, 815, 1180, [("=XLOOKUP(", "", g(1), ""), ("TRIM(A2)", "#ffd43b", g(1, w="ट्रिम", fx="pulse"), ""), (",codes,prices)", "", g(1), "")], 44, 110)}{tag(70, 955, "TRIM removes extra spaces", g(1, w="हटा", fx="pop"), "", 34)}
{card(1290, 815, 560, 205, '<p style="margin:0;font-size:31px;color:#dbe6f5">Tea is back</p><div class="bigg" style="margin-top:14px;font-size:98px;color:#58c17c">₹260 ✓</div>', g(1, w="चाय", fx="pop"), "padding:34px 44px")}</section>""")

# 11 ---- which one
def pick(i, c, n, head, rows, a, foot, fa):
    body = "".join(f'<div style="font:600 34px/1.3 Inter;color:#eef3fb;margin-top:20px" {z}>{t}</div>' for t, z in rows)
    return f'<div class="card" style="left:{70 + i * 600}px;top:250px;width:580px;height:770px;box-shadow:inset 0 0 0 5px {c}88" {a}><div style="padding:46px 44px"><h3 style="font:900 58px Inter Display,Inter;color:{c};letter-spacing:-2px">{n}</h3><p style="font-size:31px;margin:12px 0 26px;color:#9fb3cf">{head}</p>{body}</div><div style="position:absolute;left:44px;right:44px;bottom:44px;border-radius:18px;background:{c};color:#10253f;font:800 34px/1.3 Inter;padding:24px 28px" {fa}>{foot}</div></div>'


S.append(f"""<section class="scene" data-scene="choose">{prog(3, (1, 2))}{ch("WHICH ONE?", "It depends on who opens the file")}
{pick(0, "#58c17c", "XLOOKUP", "You have a new version", [("✓ Microsoft 365", g(0, w="थ्री सिक्स्टी", fx="pop")), ("✓ Excel 2021 and newer", g(0, w="इक्कीस", fx="pop")), ("✓ Google Sheets", g(0, w="गूगल शीट्स", fx="pop")), ("✓ LibreOffice 24.8 and newer", g(0, w="गूगल शीट्स", fx="pop", d=.4))], g(0, fx="pop"), "First choice", g(0, w="तो एक्स-लुकअप", fx="pop"))}
{pick(1, "#7fb0ff", "INDEX-MATCH", "Someone has an old version", [("✓ Excel 2016", g(1, w="सोलह", fx="pop")), ("✓ Excel 2019", g(1, w="उन्नीस", fx="pop")), ("✓ and all newer versions", g(1, w="उन्नीस", fx="pop", d=.5))], g(1, fx="pop"), "XLOOKUP does not exist there", g(1, w="है ही नहीं", fx="pop"))}
{pick(2, "#ffb36b", "VLOOKUP", "It is already in the file", [("✓ Is FALSE there?", g(2, w="फ़ॉल्स", fx="pop")), ("✓ New column? Check the answers", g(2, w="नया कॉलम", fx="pop")), ("✓ TRUE is right for slabs in order", g(2, w="जाँचिए", fx="pop"))], g(2, fx="pop"), "Keep it, but watch it", g(2, w="घबराइए", fx="pop"))}</section>""")

# 12 ---- the doctor
F = next(f for f in doctor.examine(PRO / "lookup-practice.xlsx")[0] if f.where == "Without FALSE!B2")
TOT = doctor.examine(PRO / "lookup-practice.xlsx")
wrap = lambda t: html.escape(t)
S.append(f"""<section class="scene" data-scene="doctor">{prog(4, (1, 2, 3))}{ch("YOUR OWN FILES", "Lookup Doctor, in Python")}
{term(70, 250, 1780, 500, "Terminal", [tl(PS + "python doctor.py lookup-practice.xlsx", typed(0, w="लुकअप डॉक्टर", n=38)), tl(f"VLOOKUPs in this file: {TOT[1]}. At risk: {len(TOT[0])}.", g(1, w="फ़ाइल"), "ok"), tl("&nbsp;", ""), tl(f'<span style="color:#ffd43b">{F.where}</span>   {wrap(F.formula)}', g(1, w="ख़तरे वाला")), *[tl(f'  <span style="color:#ff8f8f">! {wrap(p)}</span>', g(1, w="फ़ॉर्मूला दिखाता", d=i * .3)) for i, p in enumerate(F.problems)], tl(f'  <span style="color:#a9b2ff">INDEX-MATCH</span>  {wrap(F.index_match)}', g(1, w="दोनों")), tl(f'  <span style="color:#8ce0a8">XLOOKUP</span>      {wrap(F.xlookup)}', g(1, w="सुरक्षित"))], g(0, w="पाइथन", fx="pop"), 31).replace('line-height:1.6"', 'line-height:1.6;white-space:pre"')}
{card(70, 785, 570, 235, two("🩺 It finds the risk", "It looks in every sheet", "font-size:42px", 31), g(0, w="ख़तरे", fx="pop"), "padding:58px 42px")}{card(675, 785, 570, 235, two("✍️ It writes both ways", "Copy, then test a few rows", "font-size:42px", 31), g(1, w="लिखकर", fx="pop"), "padding:58px 42px")}{card(1280, 785, 570, 235, two("🔒 It only reads", "Your file is never changed", "font-size:42px", 31), g(1, w="नहीं बदलता", fx="pop"), "padding:58px 42px")}</section>""")

# 13 ---- cinematic along the shelf
S.append(f"""<section class="scene" data-scene="demo">{SHOPCSS}{V2CSS}{prog(None, (1, 2, 3, 4))}{ch("THREE WAYS", "One code, one price")}
<div class="cine" data-live="xcine">{ROOM}<div class="st3"><div class="w3">{BACK}{FLOOR}<div class="n9 wl">{WALL}</div>
<div class="n9 frm" style="width:318px;height:224px;border:14px solid #ffd43b;border-radius:16px;box-sizing:border-box"></div><div class="n9 fr2" style="width:318px;height:224px;border:14px solid #7f8cff;border-radius:16px;box-sizing:border-box"></div>
<div class="n9 bm9"><div style="position:absolute;left:0;top:-9px;width:1650px;height:18px;border-radius:9px;background:linear-gradient(90deg,#7bf0bd,#37c08a);box-shadow:0 0 40px #37c08a"></div></div>
<div class="n9 rb">{robot(.95)}</div><div class="n9 k1">{kid("#7f8cff", "#3f49b8", "lens", 1.05)}</div><div class="n9 k2">{kid("#ff9ec4", "#c04a7f", "hook", 1.05)}</div><div class="n9 dr">{drone(1.05)}</div>{LAMPS}</div></div>
<div style="position:absolute;left:0;right:0;top:0;height:150px;background:linear-gradient(#0c1a24e0,#0c1a2400);z-index:19"></div><div class="ans9" style="position:absolute;left:0;right:0;bottom:62px;text-align:center;font:900 78px 'Inter Display',Inter;letter-spacing:-2px;color:#fff;z-index:31;opacity:0;text-shadow:0 6px 40px #000,0 0 90px #000">Still right tomorrow.</div><div class="capt" style="z-index:32"><b>01</b><span></span></div></div></section>""")

# 14 ---- repo
S.append(f"""<section class="scene" data-scene="repo">{prog(None, (1, 2, 3, 4))}{ch("THE FILES", "Free on GitHub")}
<div class="gh" style="left:70px;top:250px;width:1060px;height:440px" {g(0, fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} projects / <b>lookup-doctor</b></div>{"".join(f'<div class="row" style="font-size:28px;padding:17px 28px" {g(0, w=w) if w else ""}><span>📄 {a}</span><span>{b}</span></div>' for a, b, w in (("lookup-practice.xlsx", "all three ways", "प्रैक्टिस"), ("doctor.py", "checks your files", "डॉक्टर"), ("make_workbook.py", "makes the practice file", None), ("tests/calc_run.json", "our real run", "टेस्ट"), ("README.md", "every step again", None)))}</div>
{card(1170, 250, 680, 440, '<h3 style="font-size:44px">Tested in LibreOffice 26.8</h3><p style="font-size:32px;line-height:1.75;margin-top:18px;color:#eef3fb">✓ Free, for Windows, Mac, Linux<br>✓ The same formulas in Excel<br>✓ The same in Google Sheets<br>✓ Prices are sample data</p>', g(1, fx="pop"), "padding:46px 48px")}
{term(70, 725, 1780, 290, "Check your own file", [tl(PS + "pip install openpyxl", typed(1, w="एक्सेल", n=24)), tl(PS + "python doctor.py my-file.xlsx", typed(1, w="फ़ॉर्मूले", n=32))], g(1, fx="pop"), 44)}</section>""")

# 15 + 16 ---- challenge, outro
S.append(f"""<section class="scene" data-scene="challenge">{prog(None, (1, 2, 3, 4))}{ch("YOUR TURN", "Break it yourself")}
{"".join(card(110 + i * 580, 260, 540, 420, f'<div style="font:900 110px/1 Inter Display,Inter;color:#ffd43b">{i + 1}</div><h3 style="font-size:46px;margin-top:36px;line-height:1.22">{t}</h3>', g(0, w=w, fx="pop"), "padding:48px 44px") for i, (t, w) in enumerate((("Open the practice file", "प्रैक्टिस"), ("Add a column between Item and Pack", "नया कॉलम"), ("Look at the bill: who breaks?", "टूटता"))))}
{card(110, 720, 1120, 290, '<h3 style="font-size:44px;color:#ffd43b">Then check a file of your own</h3><p style="font-size:33px;margin-top:16px;color:#eef3fb">Lookup Doctor lists the risky formulas.</p>', g(1, w="असली", fx="pop"), "padding:74px 48px")}{card(1270, 720, 540, 290, '<p style="margin:0;font:600 28px Inter;color:#9fb3cf">💬 Comment</p><h3 style="font-size:50px;margin-top:22px">How many were at risk?</h3>', g(1, w="कमेंट", fx="pop"), "padding:54px 44px")}</section>""")
S.append(f"""<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:280px;width:1660px;font-size:68px" {g(0, w="एरर")}>“An error message protects you.</div><div class="quote" style="left:130px;top:400px;width:1660px;color:#ffd43b;font-size:68px" {g(0, w="असली ख़तरा")}>The real danger is a wrong answer <span {g(0, w="चुपचाप")}>that looks fine.”</span></div>
{card(130, 770, 1000, 150, '<p style="margin:0">Ideas for later</p><h3>AI inside Excel</h3>', g(1, w="एक्सेल", fx="pop"), "padding:22px 30px")}<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div></section>""")

JS = "(function(){const OLD='" + rs(OLD) + "',NEW='" + rs(NEW) + "',PRO='" + rs(OLD - COST) + """';
const cl=(x)=>Math.max(0,Math.min(1,x)),eo=(x)=>1-Math.pow(1-cl(x),3),io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},sm=(a,b,x)=>cl((x-a)/(b-a));
const back=(x)=>{x=cl(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const cam=(K,t)=>{let c=K[0][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];c={};for(const k in A)c[k]=A[k]+(B[k]-A[k])*u;}if(t>=K[K.length-1][0])c=K[K.length-1][1];return c;};
const place=(w,c,t)=>{const q=Math.sin(t*.7)*.5;w.style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+q*.3}deg) rotateY(${c.yaw+q}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;};
const cap=(e,list,at,t,on)=>{let i=0;at.forEach((x,k)=>{if(t>=x)i=k});e.querySelector('b').textContent='0'+(i+1);e.querySelector('span').textContent=list[i];const q=t-at[i];e.style.opacity=on*cl(q/.35);e.style.transform=`translateX(${(1-eo(q/.5))*-30}px)`;};
const V=(x,y,z,d,yaw,pitch)=>({x,y,z,d,yaw,pitch}),CW=330,RH=236,X0=-825,Y0=-590;
// the shelf: u = how far the new column is in. mid(c) = the middle of a column
const cx=(c,u)=>X0+(c==='n'?2:c+(c>=2?u:0))*CW;
const shelf=(el,u)=>el.querySelectorAll('.col').forEach(c=>{const k=c.dataset.c==='n'?'n':+c.dataset.c;if(k==='n'){c.style.transform=`translate3d(${cx(k,u)}px,${Y0-(1-u)*1500}px,${(1-u)*260+4}px) rotateZ(${(1-u)*5}deg)`;c.style.opacity=sm(0,.08,u);}else c.style.transform=`translate3d(${cx(k,u)}px,${Y0}px,0)`;});
const frame=(f,x,r,o,col)=>{f.style.transform=`translate3d(${x+6}px,${Y0+r*RH+4}px,14px)`;f.style.opacity=o;if(col){f.style.borderColor=col;f.style.boxShadow=`0 0 50px ${col}`;}};
const rob=(o,x,y,z,n,t,run)=>{o.style.transform=`translate3d(${x}px,${y+Math.sin(t*9)*3*run}px,${z}px) rotate(${run*2.5}deg)`;o.querySelector('.cnt').textContent=n;o.querySelectorAll('.whl').forEach((w,i)=>{const X=i?62:-62;w.setAttribute('transform',`rotate(${x*1.1} ${X} 82)`);});const b=(t%3.1)<.13?.12:1;o.querySelector('.eyes').style.transform=`translateY(-85px) scaleY(${b}) translateY(85px)`;};
const kid=(o,x,y,z,t,p,s=1)=>{o.style.transform=`translate3d(${x}px,${y-Math.abs(Math.sin(t*3+p))*14}px,${z}px) scale(${s})`;};
const drn=(o,x,y,z,t,r)=>{o.style.transform=`translate3d(${x}px,${y+Math.sin(t*2.4)*12}px,${z}px) rotate(${r+Math.sin(t*2)*2}deg)`;o.querySelectorAll('.pr ellipse').forEach((e,i)=>e.setAttribute('rx',24+36*Math.abs(Math.sin(t*23+i))));};
window.LIVE.xbob=function(el,t){el.style.transform=`translateY(${Math.sin(t*2.2)*7}px) rotate(${Math.sin(t*1.6)*1.5}deg)`;};
window.LIVE.xfly=function(el,t,s){const a=s.steps[0]+s.lens[0]*.34,u=io(sm(a,a+1.5,t)),x=330+u*225,q=(k)=>el.querySelector(k);q('.dn').style.left=x+'px';q('.dn').style.transform=`translateY(${Math.sin(t*3)*8}px)`;q('.bm').style.width=(u*330)+'px';q('.pr9').style.opacity=sm(a+1.2,a+1.6,t);q('.pr9').style.transform=`scale(${.7+.3*back(sm(a+1.2,a+1.7,t))})`;el.querySelectorAll('.pr ellipse').forEach((e,i)=>e.setAttribute('rx',24+36*Math.abs(Math.sin(t*23+i))));};
window.LIVE.xins=function(el,t,s){const st=s.steps,L=s.lens,a=st[0]+L[0]*.4,u=back(sm(a,a+.7,t)),W=[220,330,230,270,270],G=16,x=[0];const xs=[];let p=80;[0,1,'n',2,3,4].forEach(k=>{const w=k==='n'?220:W[k];xs.push([k,p,w]);p+=(k==='n'?(w+G)*Math.min(1,u):w+G);});
 const cs=[];el.querySelectorAll('.ic').forEach(c=>{const k=c.dataset.c==='n'?'n':+c.dataset.c,f=xs.find(z=>z[0]===k);c.style.left=f[1]+'px';if(k==='n'){c.style.opacity=sm(0,.4,u);c.style.transform=`translateY(${(1-u)*-160}px)`;}});
 const on=u>.5,list=xs.filter(z=>z[0]!=='n'||on);el.querySelectorAll('.nn').forEach((n,i)=>{const f=list[i];n.style.display=f?'block':'none';if(f)n.style.left=(f[1]+f[2]/2-29)+'px';n.style.transform=`scale(${i===4?1.2+.08*Math.sin(t*5):1})`;n.style.background=i===4?'#ffd43b':'#ff8fb1';});
 const f=list[4],F=el.querySelector('.fr'),red=on&&t>st[1];F.style.left=(f[1]-8)+'px';F.style.width=(f[2]+16)+'px';F.style.borderColor=red?'#ef4444':on?'#ffd43b':'#1f8f56';F.style.boxShadow=red?`0 0 ${30+16*Math.sin(t*6)}px #ef4444`:'none';};
window.LIVE.xhook=function(el,t,s){
 const st=s.steps,L=s.lens,q=(x)=>el.querySelector(x),a=st[1],e=st[2],i0=L[0]*.36,u=t<i0?0:back(sm(i0,i0+.75,t)),gone=L[0]*.8;shelf(el,Math.min(1.02,u));
 // robot: first on the green price, then it counts again and stops at the red one
 const P=[[0,4],[a+.2,4],[a+.9,0]],n=t<a+.9?5:Math.min(5,1+Math.floor((t-a-.9)/(L[1]*.085)));
 const pos=(k)=>X0+(k-.5)*CW,go=t<a+.2?pos(5):t<a+.9?pos(5)+(pos(1)-pos(5))*io(sm(a+.2,a+.9,t)):pos(1)+(n>=5?4:Math.min(4,(t-a-.9)/(L[1]*.085)))*CW;
 const run=t>a+.2&&t<a+.9+L[1]*.36?1:0;rob(q('.rb'),go,300,170,t<a+.9&&t>a+.2?'…':n,t,run);
 const wrong=t>gone;frame(q('.frm'),X0+(t<a+.2?4:Math.min(4,Math.max(0,Math.round((go-pos(1))/CW))))*CW,2,1,wrong&&!run?'#ff4d4d':run?'#ffd43b':'#4be08c');
 q('.tt').textContent=wrong?NEW:OLD;q('.tt').style.color=wrong?'#c0392b':'#22303f';q('.pv').textContent=wrong?'₹0':PRO;q('.pf').style.background=wrong?'#c0392b':'#1f8f56';const z=back(sm(gone,gone+.4,t));q('.pf').style.transform=wrong?`scale(${1.25-.25*z}) rotate(${(1-z)*-5}deg)`:'';
 q('.bl').style.transform=`translate3d(${1290+330*Math.min(1,u)}px,${20+Math.sin(t)*6}px,200px) rotateY(-14deg)`;
 const ne=back(sm(a+.1,a+.5,t))*(1-sm(e-.3,e,t));q('.ne').style.opacity=cl(ne);q('.ne').style.transform=`translate3d(${go}px,-205px,120px) scale(${.6+.4*ne})`;
 const k=back(sm(e+L[2]*.3,e+L[2]*.36,t)),k3=eo(sm(e+L[2]*.42,e+L[2]*.52,t));kid(q('.k1'),X0+.5*CW,Y0+4.05*RH-(1-k)*-900,190,t,0);kid(q('.k2'),X0+5.4*CW,Y0+4.05*RH-(1-k)*-900,190,t,1);drn(q('.dr'),X0+3*CW+(1-k3)*1700,Y0+.55*RH-(1-k3)*700,260,t,(1-k3)*-18);
 place(q('.w3'),cam([[0,V(760,30,0,-200,-18,3)],[i0-.1,V(420,-20,0,130,-13,2)],[i0+.9,V(420,-10,0,560,8,-3)],[gone-.1,V(1240,40,100,-60,14,-1)],[a+.1,V(1200,60,100,-20,8,-2)],[a+1,V(-300,110,60,-60,-18,-4)],[a+L[1]*.62,V(560,120,60,-120,10,-3)],[e-.1,V(520,110,60,-60,14,-2)],[e+L[2]*.25,V(470,10,0,980,3,-3)],[s.dur+1,V(500,10,0,930,-4,-1)]],t),t);
 cap(q('.hcap'),['A shop file, in Excel','One new column','VLOOKUP counts again','Three ways, one bill'],[.2,i0,a+.8,e+.2],t,1-sm(e+L[2]*.2,e+L[2]*.27,t));
 el.querySelectorAll('.hchips .chip').forEach((c,i)=>{const at=e+L[2]*[.26,.36,.47][i],v=back(sm(at,at+.4,t));c.style.opacity=sm(at,at+.2,t);c.style.transform=`translateY(${(1-v)*40}px)`;});
};
window.LIVE.xcine=function(el,t,s){
 const st=s.steps,L=s.lens,on=sm(.05,.7,t),q=(x)=>el.querySelector(x);el.style.opacity=on;
 const i0=st[1]+L[1]*.45,u=back(sm(i0,i0+.7,t));shelf(el,Math.min(1.02,u));const sx=cx(4,Math.min(1,u));
 // 1 the robot
 const r0=st[1]-.1,n=Math.max(1,Math.min(5,1+Math.floor((t-r0)/.26))),gx=X0+.5*CW+Math.min(4,Math.max(0,(t-r0)/.26))*CW;q('.rb').style.opacity=1;
 rob(q('.rb'),gx,300,170,n,t,t>r0&&t<r0+1.04?1:0);
 // 2 the team, 3 the drone
 const a=st[2],b=st[3],k1=back(sm(a-.2,a+.4,t)),k2=back(sm(a+L[2]*.45,a+L[2]*.45+.5,t));kid(q('.k1'),X0-.02*CW,Y0+2.62*RH+(1-k1)*700,230,t,0,1.1);kid(q('.k2'),sx+(t<b?.1:1.5)*CW,Y0+2.62*RH+(1-k2)*700,250,t,1,1.1);q('.k1').style.opacity=sm(a-.2,a,t)*(1-sm(b-.2,b+.1,t)*(1-sm(st[4],st[4]+.3,t)));q('.k2').style.opacity=sm(a+L[2]*.45,a+L[2]*.45+.2,t)*(1-sm(b-.2,b+.1,t)*(1-sm(st[4],st[4]+.3,t)));
 const d0=b-.1,d1=b+.5,d2=b+L[3]*.62,f1=io(sm(d0,d1,t)),f2=io(sm(d1+.1,d2,t)),dx=X0-700+f1*(865)+f2*(sx-X0);drn(q('.dr'),dx,Y0+(2.3-.62*f2)*RH-(1-f1)*620,330,t,f2>0&&f2<1?14:0);q('.dr').style.opacity=sm(d0,d0+.2,t);
 const B=q('.bm9');B.style.transform=`translate3d(${X0+.5*CW}px,${Y0+2.5*RH}px,60px) scaleX(${f2*(sx-X0)/1650})`;B.style.opacity=f2*(1-sm(st[4]-.1,st[4]+.3,t));
 const F=q('.frm'),G=q('.fr2');
 if(t<r0)frame(F,X0,2,sm(.6,.9,t),'#ffd43b');else if(t<a-.1)frame(F,X0+(n-1)*CW,2,1,u>.6?'#ff4d4d':n===5?'#4be08c':'#ffd43b');else if(t<b)frame(F,sx,2,sm(a+L[2]*.6,a+L[2]*.6+.2,t),'#4be08c');else frame(F,sx,2,sm(d2-.1,d2+.1,t),'#4be08c');
 frame(G,X0,2,sm(a+.3,a+.5,t)*(t<b?1:.0)+(t>=b?1:0),'#7f8cff');
 place(q('.w3'),cam([[0,V(-640,10,60,-420,26,2)],[st[1]-.2,V(-600,20,60,-300,16,0)],[i0,V(420,150,60,-40,-24,-6)],[a-.3,V(700,120,60,-120,-12,-4)],[a+.5,V(-420,40,120,-160,22,10)],[a+L[2]*.42,V(-300,40,120,-120,18,10)],[a+L[2]*.72,V(980,40,120,-140,-16,8)],[b-.3,V(980,30,120,-90,-20,6)],[b+.4,V(-520,-60,160,-40,30,-9)],[d2,V(980,-40,160,-120,-10,-7)],[st[4]-.2,V(980,-30,160,-160,-4,-4)],[st[4]+1.1,V(170,20,0,900,6,-2)],[s.dur+.5,V(170,20,0,800,-6,0)]],t),t);
 const y=back(sm(st[4]+L[4]*.45,st[4]+L[4]*.45+.5,t)),A9=q('.ans9');A9.style.opacity=sm(st[4]+L[4]*.45,st[4]+L[4]*.45+.2,t);A9.style.transform=`scale(${.75+.25*y})`;
 cap(q('.capt'),['One code: K101','VLOOKUP counts','INDEX-MATCH: a team','XLOOKUP: straight','The better formula'],[.3,st[1],st[2],st[3],st[4]],t,on);
};})();
"""

for part_ in S:                                                            # every cue word must really be spoken in its line
    k = re.search(r'data-scene="(\w+)"', part_)[1]
    for t in re.findall(r"<[^>]*data-s=[^>]*>", part_):
        s, w = re.search(r'data-s="(\d+)"', t)[1], re.search(r'data-w="([^"]+)"', t)
        if k != "intro" and (int(s) >= len(SAY[k]) or (w and w[1] not in val(SAY[k][int(s)]))): raise SystemExit(f"{k} line {s}: '{w and w[1]}' is not spoken")
page = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}.brand{{z-index:40}}.ed .body,.term .body,.win,.card h3{{font-variant-ligatures:none;font-feature-settings:"calt" 0,"liga" 0}}</style></head><body><div class="bgfx"></div>
<div class="brand"><img src="../../assets/brand/logo_v2.png" style="height:56px">Python for <i>AI</i></div>
{"".join(S)}<script>{LIVEJS}{JS}</script></body></html>'''
(HERE / "templates" / "pfa_xlookup.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S))
