#!/usr/bin/env python3
"""Builds templates/pfa_excel_dash.html — the Excel Sales Dashboard video in the locked Python for AI standard.
Reuses the shared look/helpers from make_tpl.py and the brand intro from scenes_v2.py, and the spreadsheet
scenes from excel/build_excel.py (scoped and framed inside the channel layout)."""
import json
import re
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)                       # CSS, TG, room, ch, hi, editor, g, typed, HERE
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)   # INTRO, V2CSS, LIVEJS, icon()
CSS, TG, ch, g, typed, editor, icon = (NS[k] for k in ("CSS", "TG", "ch", "g", "typed", "editor", "icon"))
INTRO, V2CSS, LIVEJS = NS["INTRO"], NS["V2CSS"], NS["LIVEJS"]

X = runpy.run_path(str(HERE / "excel" / "build_excel.py"))
XS, XCSS, D, inr = X["S"], X["CSS"], X["D"], X["inr"]
REG = ["North", "South", "East", "West"]
NEW = {"date": "2026-12-31", "region": "North", "product": "Laptop", "units": 2, "price": 52000}
NEW_REV = NEW["units"] * NEW["price"]
TOTAL0, TOTAL1 = D["total"], D["total"] + NEW_REV
UNITS0, UNITS1 = D["units"], D["units"] + NEW["units"]
NORTH0, NORTH1 = D["region"]["North"], D["region"]["North"] + NEW_REV
assert TOTAL0 == 82370600 and NORTH0 == 23498200


def prog(on=None, done=()):
    names = ["1 Data + table", "2 SUMIFS", "3 KPI cards", "4 Charts", "5 Python + GitHub"]
    return '<div class="prog">' + "".join(
        f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


def scope(css, pre=".xl"):
    """Prefix every selector of the spreadsheet CSS so it cannot clash with the channel CSS."""
    out = []
    for rule in css.split("}"):
        if "{" not in rule:
            continue
        sel, body = rule.split("{", 1)
        sels = []
        for s_ in sel.split(","):
            s_ = s_.strip()
            if not s_ or s_.startswith("@"):
                continue
            if s_ in ("body", "html"):
                sels.append(pre)
            elif s_ == "*":
                sels.append(f"{pre} *")
            elif s_ == ".scene":
                continue
            else:
                sels.append(f"{pre} {s_}")
        if sels:
            out.append(",".join(sels) + "{" + body + "}")
    return "\n".join(out)


XL = "<style>" + scope(XCSS) + """
.xlf{position:absolute;left:240px;top:236px;width:1440px;height:810px;border-radius:22px;overflow:hidden;
  box-shadow:0 0 0 3px #4f8dff55,0 40px 90px #000a}
.xl{position:absolute;left:0;top:0;width:1920px;height:1080px;transform:scale(.75);transform-origin:0 0;background:#e9eeeb;
  font-family:Carlito,'Liberation Sans',sans-serif;color:#1d2b24;overflow:hidden}
.xcard{position:absolute;background:#fff;color:#1d2b24;border-radius:22px;overflow:hidden;box-shadow:0 0 0 3px #4f8dff55,0 60px 120px #000c;font-family:Inter}
.xcard .hd{height:64px;background:#1e6e48;color:#fff;display:flex;align-items:center;padding:0 26px;font:700 26px Inter;gap:14px}
.kp{display:flex;gap:18px;padding:22px 26px}
.kp div{flex:1;background:#123c2a;color:#fff;border-radius:14px;padding:14px 18px}
.kp div.gold{background:#f2b544;color:#13281e}
.kp span{display:block;font:600 18px Inter;opacity:.8}.kp b{display:block;font:800 34px 'Inter Display',Inter;margin-top:4px}
.tbl{padding:14px 22px;font:500 21px JB}
.tbl .r{display:grid;grid-template-columns:150px 110px 120px 80px 120px 150px;padding:7px 10px;border-bottom:1px solid #e1e6e3}
.tbl .r.h{font-weight:800;background:#e3f3ea;color:#14523a}
.tbl .r.new{background:#fff7d6;box-shadow:inset 0 0 0 3px #f2b544}
.fx2{font:700 38px JB;color:#14523a;padding:34px 30px}
.fx2 .fn{color:#1e7b4f}.fx2 .rg{color:#c2410c}
.errc{display:inline-block;background:#fee2e2;color:#b91c1c;font:800 34px JB;padding:8px 18px;border-radius:10px}
.okc{display:inline-block;background:#dcfce7;color:#166534;font:800 34px JB;padding:8px 18px;border-radius:10px}
</style>"""

S = []

# ---------------- 1. 3D cold open ----------------
rows_tail = D_rows = X["ROWS"][-7:]


def drow(r, cls=""):
    return (f'<div class="r {cls}"><span>{X["dmy"](r["date"])}</span><span>{r["region"]}</span><span>{r["product"]}</span>'
            f'<span>{r["units"]}</span><span>{inr(r["price"])}</span><span>{inr(r["units"] * r["price"])}</span></div>')


mx = max(D["region"].values()) * 1.08
bars = "".join(f'<rect class="bar-{r}" x="{60 + i * 150}" y="{330 - D["region"][r] / mx * 260:.0f}" width="100" height="{D["region"][r] / mx * 260:.0f}" rx="8" fill="{"#f2b544" if r == "North" else "#2f9e6a"}"/>'
               f'<text x="{110 + i * 150}" y="365" text-anchor="middle" font-family="Inter" font-size="22" fill="#4b5a52">{r}</text>' for i, r in enumerate(REG))
DASH = f'''<div class="hd">📊 Sales Dashboard</div>
<div class="kp"><div><span>Total revenue</span><b class="k-rev">₹{inr(TOTAL0)}</b></div><div><span>Units sold</span><b class="k-units">{inr(UNITS0)}</b></div><div class="gold"><span>Top region</span><b>North</b></div></div>
<svg viewBox="0 0 680 380" style="position:absolute;left:30px;top:190px;width:680px;height:380px"><line x1="40" y1="330" x2="660" y2="330" stroke="#c9d3cf" stroke-width="2"/>{bars}</svg>
<div style="position:absolute;left:740px;top:220px;width:330px;font:600 22px Inter;color:#4b5a52">North<br><b class="k-north" style="font:800 36px 'Inter Display';color:#13281e">₹{inr(NORTH0)}</b></div>'''
TABLE = f'''<div class="hd">🗂 Sales table</div><div class="tbl"><div class="r h"><span>Date</span><span>Region</span><span>Product</span><span>Units</span><span>Price</span><span>Revenue</span></div>
{"".join(drow(r) for r in rows_tail)}{drow(NEW, "new nr")}</div>'''
FORM = '<div class="hd">fx  Summary!B2</div><div class="fx2"><span class="ftype">=<span class="fn">SUMIFS</span>(Sales[Revenue], Sales[Region], <span class="rg">A2</span>)</span></div>'

XHOOK = f'''<section class="scene" data-scene="hook">{V2CSS}{NS["HOOK_CSS"]}{XL}
<div class="hk" data-live="xhook"><div class="st3"><div class="w3">
<div class="floor" style="transform:translate3d(0,420px,-300px) rotateX(90deg);left:-3200px;top:-1600px"></div>
<div class="xcard xdash" style="left:-550px;top:-310px;width:1100px;height:620px">{DASH}</div>
<div class="xcard xtab" style="left:-460px;top:-300px;width:920px;height:600px;transform:translate3d(-1600px,0,-420px) rotateY(20deg)">{TABLE}</div>
<div class="xcard xform" style="left:-470px;top:-110px;width:940px;height:220px;transform:translate3d(1550px,-20px,-380px) rotateY(-20deg)">{FORM}</div>
</div></div><div class="vig"></div>
<div class="hcap"><b>01</b><span>A live sales dashboard</span></div>
<div class="hchips"><div class="chip"><span class="ic">🗂</span>Excel table</div><div class="chip y"><span class="ic">ƒx</span>SUMIFS + XLOOKUP</div><div class="chip"><span class="ic">📊</span>KPI cards + charts</div></div>
</div></section>'''
S.append(XHOOK)
S.append(INTRO)

# ---------------- 3. plan ----------------
cards = [("Data + table", "Revenue and Month columns, then Ctrl + T", "टेबल"), ("SUMIFS summaries", "Revenue by region and by month", "सम-इफ़्स"),
         ("KPI cards", "SUM and XLOOKUP with MAX", "केपीआई"), ("Charts + dashboard", "Column and line charts on one sheet", "चार्ट"),
         ("Python + GitHub", "The same file, built and tested automatically", "पाइथन")]
S.append(f'''<section class="scene" data-scene="plan">{prog()}{ch("THE PLAN", "What we will build")}
<div class="chip" style="left:120px;top:330px" {g(0, fx="pop")}><span class="ic">🌐</span>Free: Excel for the web</div>
<div class="chip y" style="left:120px;top:450px" {g(0, w="गिटहब", fx="pop")}><span class="ic">⌥</span>Ready file free on GitHub</div>
<div class="lbl" style="left:130px;top:570px;font:600 24px JB" {g(0, w="डिस्क्रिप्शन")}>link in the description ↓</div>
''' + "".join(f'''<div class="card" style="left:{760 + (i % 3) * 370 + (185 if i > 2 else 0)}px;top:{290 + (i // 3) * 330}px;width:345px;height:290px" {g(1, w=w, fx="pop")}>
<span class="num">{i + 1}</span><h3>{t}</h3><p>{p}</p></div>''' for i, (t, p, w) in enumerate(cards)) + "</section>")

# ---------------- 4. how it works ----------------
fl = [("🗂", "Sales table", "raw data, 144 rows", 1, "कच्चा डेटा"), ("ƒx", "Summary", "SUMIFS by region / month", 1, "सारांश शीट"),
      ("🎯", "KPI cards", "SUM · XLOOKUP", 2, "केपीआई"), ("📊", "Charts", "column · line", 2, "चार्ट"), ("🖥", "Dashboard", "one clean sheet", 2, "डैशबोर्ड")]
S.append(f'''<section class="scene" data-scene="flow">{prog()}{ch("HOW IT WORKS", "One chain of formulas")}
''' + "".join(f'<div class="bx{" y" if i == 4 else ""}" style="left:{70 + i * 370}px;top:430px;width:300px;height:200px" {g(s, w=w, fx="pop")}><span class="e">{e}</span>{t}<small>{sub}</small></div>' for i, (e, t, sub, s, w) in enumerate(fl)) + f'''
<svg class="arr"><defs><marker id="axh" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#ffd43b"/></marker></defs>
{"".join(f'<path d="M{372 + i * 370} 530H{436 + i * 370}" stroke="#ffd43b" stroke-width="5" fill="none" marker-end="url(#axh)" stroke-dasharray="64" data-len="64" {g(1 if i == 0 else 2, fx="draw")}/>' for i in range(4))}</svg>
<div class="card" style="left:470px;top:720px;width:980px;padding:22px 30px" {g(3, fx="pop")}><h3>🔗 Every link is a formula</h3><p>Change the data → the whole chain updates by itself</p></div>
</section>''')

# ---------------- 5. spreadsheet scenes, framed ----------------
PART = {"data": (1, ()), "revenue": (1, ()), "table": (1, ()), "sumifs": (2, (1,)), "month": (2, (1,)), "kpi": (3, (1, 2)),
        "charts": (4, (1, 2, 3)), "dashboard": (4, (1, 2, 3))}
LABEL = {sc["id"]: sc["label"] for sc in json.loads((HERE / "excel" / "old_spec.json").read_text())["scenes"]}
for block in XS:
    m = re.match(r'<div class="scene" data-scene="([a-z]+)">(.*)</div>\s*$', block, re.S)
    sid, body = m.group(1), m.group(2)
    if sid not in PART:
        continue
    on, done = PART[sid]
    S.append(f'<section class="scene" data-scene="{sid}">{prog(on, done)}{ch(f"PART {on}", LABEL[sid])}<div class="xlf" data-live="kb"><div class="xl">{body}</div></div></section>')

# ---------------- 6. common mistake ----------------
S.append(f'''<section class="scene" data-scene="mistake">{prog(2, (1,))}{ch("COMMON MISTAKE", "SUMIFS ranges of different sizes")}{XL}
<div class="xcard" style="left:120px;top:300px;width:1680px;height:250px" {g(0, fx="pop")}><div class="hd" style="background:#7f1d1d">✗ Different sizes</div>
<div class="fx2"><span class="cl" {typed(1, n=44)}>=<span class="fn">SUMIFS</span>(F2:F145, <span class="rg">B2:B140</span>, A2)</span></div></div>
<div class="errc" style="position:absolute;left:1500px;top:440px" {g(1, w="वैल्यू एरर", fx="pop")}>#VALUE!</div>
<div class="lbl" style="left:140px;top:570px" {g(1, w="बी-टू")}>144 rows to add up, but only 139 rows to check — Excel refuses.</div>
<div class="xcard" style="left:120px;top:660px;width:1680px;height:250px" {g(2, fx="pop")}><div class="hd">✓ Table columns</div>
<div class="fx2"><span class="cl" {typed(2, w="कॉलम नाम", n=46)}>=<span class="fn">SUMIFS</span>(Sales[Revenue], Sales[Region], A2)</span></div></div>
<div class="okc" style="position:absolute;left:1440px;top:800px" {g(2, w="बराबर साइज़", fx="pop")}>₹{inr(NORTH0)}</div>
</section>''')

# ---------------- 7. cinematic: a new row travels through the chain ----------------
XN = {"tab": (0, 0, 0), "sum": (1000, -40, -620), "kpi": (2000, 0, 0), "xl": (3000, -100, -650), "chart": (4000, 0, 0)}
NS["NODES"] = XN


def xnode(key, w, h, inner, title):
    x, y, z = XN[key]
    return (f'<div class="node" data-node="{key}" style="left:{-w // 2}px;top:{-h // 2}px;width:{w}px;height:{h}px;'
            f'transform:translate3d({x}px,{y}px,{z}px)"><div class="nt">{title}</div>{inner}</div>')


fl_pts = " ".join(f"{x + 1200},{z + 1600}" for x, y, z in XN.values())
row_new = f'<div style="position:absolute;left:24px;right:24px;top:80px" class="tbl">{drow(rows_tail[-2])}{drow(rows_tail[-1])}{drow(NEW, "new")}</div>'
xbar = "".join(f'<rect class="cb-{r}" x="{30 + i * 110}" y="{300 - D["region"][r] / mx * 240:.0f}" width="80" height="{D["region"][r] / mx * 240:.0f}" rx="6" fill="{"#f2b544" if r == "North" else "#2f9e6a"}"/><text x="{70 + i * 110}" y="330" text-anchor="middle" font-family="Inter" font-size="20" fill="#cfe0f5">{r}</text>' for i, r in enumerate(REG))
WORLD = f'''<div class="cine" data-live="xcine"><div class="st3"><div class="w3">
<div class="floor"><svg viewBox="0 0 6400 3200"><polyline points="{fl_pts}" fill="none" stroke="#3d7dff55" stroke-width="10" stroke-dasharray="30 26"/>
<polyline class="prog" points="{fl_pts}" fill="none" stroke="#ffd43b" stroke-width="12" stroke-linecap="round" stroke-dasharray="6000" stroke-dashoffset="6000"/></svg></div>
{xnode("tab", 1000, 420, row_new, "<b>01</b>SALES TABLE")}
{xnode("sum", 560, 380, '<div style="position:absolute;left:30px;top:90px;font:700 30px JB;color:#5dffb0">=SUMIFS(…North…)</div><div style="position:absolute;left:30px;top:170px;font:600 26px Inter;color:#9fc3ff">North</div><b class="v-north" style="position:absolute;left:30px;top:210px;font:800 54px Inter Display">₹' + inr(NORTH0) + '</b>', "<b>02</b>SUMMARY")}
{xnode("kpi", 640, 380, '<div style="position:absolute;left:30px;top:90px;font:600 26px Inter;color:#9fc3ff">Total revenue</div><b class="v-total" style="position:absolute;left:30px;top:130px;font:800 58px Inter Display">₹' + inr(TOTAL0) + '</b><div style="position:absolute;left:30px;top:230px;font:600 26px Inter;color:#9fc3ff">Units sold</div><b class="v-units" style="position:absolute;left:30px;top:268px;font:800 46px Inter Display">' + inr(UNITS0) + '</b>', "<b>03</b>KPI CARDS")}
{xnode("xl", 560, 380, '<div style="position:absolute;left:30px;top:90px;font:700 26px JB;color:#5dffb0">=XLOOKUP(MAX(…), …)</div><div style="position:absolute;left:30px;top:170px;font:600 26px Inter;color:#9fc3ff">Top region</div><b class="v-top" style="position:absolute;left:30px;top:210px;font:800 64px Inter Display;color:#ffd43b">North ✓</b>', "<b>04</b>XLOOKUP")}
{xnode("chart", 560, 420, '<svg viewBox="0 0 470 350" style="position:absolute;left:40px;top:60px;width:480px;height:350px">' + xbar + '</svg>', "<b>05</b>CHART")}
<div class="orb"></div>{"".join('<div class="ghost"></div>' for _ in range(7))}
</div></div><div class="vig"></div>
<div class="bars"><i class="bt" style="top:0"></i><i class="bb" style="bottom:0"></i></div>
<div class="capt"><b>01</b><span>A new sale is typed into the table</span></div></div>'''
S.append(f'''<section class="scene" data-scene="cine">{V2CSS}{XL}{prog(None, (1, 2, 3, 4))}{ch("INSIDE THE WORKBOOK", "One new row, start to finish")}
<div class="xcard" style="left:360px;top:330px;width:1200px;height:520px" {g(0, until=1, fx="pop")}>{TABLE}</div>
{WORLD}</section>''')

# ---------------- 8. Python + GitHub ----------------
code = [("from openpyxl import Workbook", typed(1, w="ओपन-पाई-एक्सेल", n=30)),
        ("from openpyxl.worksheet.table import Table", typed(1, w="लाइब्रेरी", n=42)), ("", g(1)),
        ('ws.append([date, region, product, units, price,', typed(1, w="डेटा पढ़ती", n=47)),
        ('           f"=D{i}*E{i}", f\'=TEXT(A{i},"mmm")\'])', typed(1, w="टेबल बनाती", n=44)),
        ('ws.add_table(Table(displayName="Sales", ref=...))', typed(1, w="टेबल बनाती", n=49)),
        ('sm["B2"] = "=SUMIFS(Sales[Revenue],Sales[Region],A2)"', typed(1, w="फ़ॉर्मूले", n=53)),
        ('db["H5"] = "=XLOOKUP(MAX(...), ...)"', typed(1, w="हाथ से", n=36))]
S.append(f'''<section class="scene" data-scene="python">{prog(5, (1, 2, 3, 4))}{ch("PART 5", "Python builds the same file")}
<div class="hl" style="left:120px;top:420px;font-size:58px" {g(0, until=1, fx="pop")}>Same workbook.<br><em>Zero clicks.</em></div>
{editor(70, 270, 1160, 470, "build_dashboard.py", code)}
<div class="win term" style="left:70px;top:770px;width:1160px;height:280px" {g(2, fx="pop")}><div class="bar"><i></i><i></i><i></i><span class="nm">Terminal</span></div>
<div class="body" style="font-size:25px;line-height:1.5"><span class="cl" {typed(2, w="टेस्ट", n=10)}><span class="ps">$</span> pytest -q</span><span class="cl" {g(2, w="लिब्रे-ऑफ़िस")}><span class="mut">recalculate with LibreOffice → compare every total</span></span><span class="cl ok" {g(2, w="जाँचता")}>4 passed</span></div></div>
<div class="gh" style="left:1270px;top:270px;width:580px;height:250px" {g(3, fx="pop")}><div class="hd">{icon("githubactions", 30)} Actions</div>
<div class="row" style="font-family:Inter"><span><span style="color:#3fb950">✓</span> Build and test the dashboard</span><span>main</span></div><div class="row" style="font-family:Inter"><span>📦 sales_dashboard.xlsx</span><span>artifact</span></div></div>
<div class="gh" style="left:1270px;top:560px;width:580px;height:380px" {g(4, fx="pop")}><div class="hd">{icon("github", 30, "e6edf3")} pythonforai / projects / excel-sales-dashboard</div>
''' + "".join(f'<div class="row"><span>{n}</span><span>{d}</span></div>' for n, d in [("data/sales.csv", "your data here"), ("build_dashboard.py", "builds the file"), ("tests/", "checks every total"), ("sales_dashboard.xlsx", "ready to download"), ("README.md", "how to use")]) + f'''</div>
<div class="tag g" style="left:1270px;top:970px;font-size:24px" {g(4, w="एक कमांड", fx="pop")}>python build_dashboard.py</div>
</section>''')

# ---------------- 9. challenge + outro ----------------
S.append(f'''<section class="scene" data-scene="challenge">{prog(None, (1, 2, 3, 4, 5))}{ch("YOUR TURN", "The challenge")}
<div class="card" style="left:130px;top:330px;width:780px;height:300px" {g(0, w="प्रोडक्ट की कुल", fx="pop")}><span class="num">1</span><h3>Revenue by product</h3><p>Add a third summary with SUMIFS on the Product column.</p></div>
<div class="card" style="left:1000px;top:330px;width:780px;height:300px" {g(0, w="सबसे ज़्यादा बिकने", fx="pop")}><span class="num">2</span><h3>Best-selling product card</h3><p>One more KPI card, using XLOOKUP with MAX.</p></div>
<div class="card" style="left:130px;top:700px;width:1650px;padding:24px 30px" {g(1, w="कमेंट", fx="pop")}><p style="margin:0;font:600 26px Inter;color:#9fb3cf">💬 Comment</p><h3 style="font:600 30px JB;margin-top:10px">Here's my dashboard → screenshot or GitHub link</h3></div>
</section>''')
S.append(f'''<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:300px;width:1660px" {g(0)}>“Don't memorise formulas.</div>
<div class="quote" style="left:130px;top:430px;width:1660px;color:#ffd43b" {g(0, w="खुद लिखकर")}>Write each one yourself, on your own data —</div>
<div class="quote" style="left:130px;top:560px;width:1660px" {g(0, w="असली समझ")}>that is where real understanding starts.”</div>
<div class="card" style="left:130px;top:770px;width:1000px;padding:22px 30px" {g(1, w="स्लाइसर", fx="pop")}><p style="margin:0">Coming up</p><h3>Interactive dashboards with slicers</h3></div>
<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div>
</section>''')

XLIVE = """
(function(){
const cl=(x)=>Math.max(0,Math.min(1,x)),sm=(a,b,x)=>cl((x-a)/(b-a)),io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},eo=(x)=>1-Math.pow(1-cl(x),3);
const back=(x)=>{x=cl(x);const c1=1.5,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const inr=(n)=>{n=Math.round(n);const s=String(n);if(s.length<=3)return s;let h=s.slice(0,-3),t=s.slice(-3),p=[];while(h.length>2){p.unshift(h.slice(-2));h=h.slice(0,-2)}if(h)p.unshift(h);return p.join(',')+','+t};
const T0=""" + f"{TOTAL0},T1={TOTAL1},U0={UNITS0},U1={UNITS1},N0={NORTH0},N1={NORTH1},MX={mx}" + """;
const cam=(K,t)=>{let c=K[0][1];for(let i=0;i<K.length-1;i++){if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];c={};for(const k in A)c[k]=A[k]+(B[k]-A[k])*u;break;}} if(t>=K[K.length-1][0])c=K[K.length-1][1]; return c;};
const place=(w,c,t)=>{const sw=Math.sin(t*0.8)*0.8; w.style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+sw*0.3}deg) rotateY(${c.yaw+sw}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;};
window.LIVE.kb=function(el,t,s){const u=Math.min(1,t/Math.max(1,s.dur)); el.style.transformOrigin="50% 100%"; el.style.transform=`scale(${(1+0.03*u).toFixed(4)}) translateX(${(-8*u).toFixed(2)}px)`;};
window.LIVE.xhook=function(el,t,s){
 const st=s.steps,L=s.lens,s1=st[1],tA=2.2,tB=st[0]+L[0]+0.2,tC=s1+2.4,tD=s1+4.4;
 const DSH={x:0,y:0,z:0},TB={x:-1600,y:0,z:-420},FM={x:1550,y:-20,z:-380};
 const K=[[0,{x:60,y:-10,z:0,d:1350,yaw:12,pitch:-7}],[tA-0.2,{x:20,y:0,z:0,d:950,yaw:4,pitch:-4}],
  [tA+0.8,{x:TB.x,y:TB.y+60,z:TB.z,d:760,yaw:16,pitch:-4}],[tB-0.6,{x:TB.x,y:TB.y+150,z:TB.z,d:560,yaw:12,pitch:-3}],
  [tB+0.4,{x:0,y:0,z:0,d:900,yaw:-2,pitch:-4}],[tC,{x:-60,y:20,z:0,d:760,yaw:-4,pitch:-3}],
  [tC+0.9,{x:FM.x,y:FM.y,z:FM.z,d:780,yaw:-16,pitch:-4}],[tD,{x:FM.x,y:FM.y,z:FM.z,d:720,yaw:-12,pitch:-3}],
  [tD+1.4,{x:0,y:-20,z:-200,d:2700,yaw:0,pitch:-9}],[s.dur+1,{x:0,y:-20,z:-200,d:2900,yaw:0,pitch:-9}]];
 const c=cam(K,t); place(el.querySelector('.w3'),c,t);
 const fast=Math.max(Math.max(0,1-Math.abs(t-(tA+0.3))/0.5),Math.max(0,1-Math.abs(t-(tB-0.1))/0.5),Math.max(0,1-Math.abs(t-(tC+0.45))/0.45),Math.max(0,1-Math.abs(t-(tD+0.7))/0.7)*0.6);
 el.querySelector('.st3').style.filter=`blur(${(fast*5).toFixed(2)}px)`;
 el.querySelector('.xtab').style.opacity=sm(tA-0.6,tA,t).toFixed(2); el.querySelector('.xform').style.opacity=sm(tC-0.3,tC+0.3,t).toFixed(2);
 const nr=el.querySelector('.nr'); const ap=sm(tA+1.0,tA+1.8,t); nr.style.opacity=ap; nr.style.clipPath=`inset(0 ${(1-ap)*100}% 0 0)`;
 const up=eo(sm(tB+0.5,tB+1.8,t));
 el.querySelector('.k-rev').textContent='₹'+inr(T0+(T1-T0)*up); el.querySelector('.k-units').textContent=inr(U0+(U1-U0)*up); el.querySelector('.k-north').textContent='₹'+inr(N0+(N1-N0)*up);
 const nb=el.querySelector('.bar-North'); const h=(N0+(N1-N0)*up)/MX*260; nb.setAttribute('height',h.toFixed(1)); nb.setAttribute('y',(330-h).toFixed(1));
 ['.k-rev','.k-units','.k-north'].forEach(q=>{const e=el.querySelector(q); e.style.textShadow=up>0&&up<1?'0 0 18px #ffd43b':'none';});
 const ty=sm(tC+0.6,tC+2.0,t); el.querySelector('.ftype').style.clipPath=`inset(0 ${(1-ty)*100}% 0 0)`;
 const caps=[['01','A live sales dashboard'],['02','Add one new sale to the table'],['03','Every number updates by itself'],['04','Only formulas — no copy-paste']];
 const ci=t<tA?0:t<tB?1:t<tC+0.6?2:3; const starts=[0.3,tA,tB,tC+0.6];
 const cap=el.querySelector('.hcap'); cap.querySelector('b').textContent=caps[ci][0]; cap.querySelector('span').textContent=caps[ci][1];
 const since=t-starts[ci]; cap.style.opacity=(cl(since/0.35)*(1-sm(tD+0.6,tD+1.0,t))).toFixed(2); cap.style.transform=`translateX(${(1-eo(since/0.5))*-30}px)`;
 el.querySelectorAll('.hchips .chip').forEach((chp,i)=>{const at=Math.max(tD+1.2+i*0.35,s1+L[1]*[0.4,0.6,0.8][i]); const p=back(sm(at,at+0.45,t)); chp.style.opacity=cl(sm(at,at+0.2,t)); chp.style.transform=`translateY(${(1-p)*40}px)`;});
};
window.LIVE.xcine=function(el,t,s){
 const N=""" + json.dumps(XN) + """, st=s.steps,L=s.lens,a=st[1];
 const on=sm(a-0.3,a+0.5,t); el.style.opacity=on;
 el.querySelectorAll('.bars i').forEach(b=>b.style.height=(118*io(sm(a-0.2,a+0.8,t)))+'px');
 const P=(k,d,yaw,pitch)=>({x:N[k][0],y:N[k][1],z:N[k][2],d,yaw,pitch});
 const K=[[a-0.4,P('tab',1250,22,-6)],[a+0.8,P('tab',640,10,-4)],[st[2]-0.3,P('tab',700,6,-4)],[st[2]+0.6,P('sum',520,-10,-6)],
   [st[3]-0.2,P('sum',560,-6,-5)],[st[3]+0.7,P('kpi',600,8,-4)],[st[3]+L[3]*0.6,P('xl',560,-12,-6)],[st[4]+0.2,P('chart',600,10,-4)],[st[4]+L[4]+0.4,P('chart',420,0,-2)]];
 const c=cam(K,t); place(el.querySelector('.w3'),c,t);
 el.querySelectorAll('.node').forEach(n=>{const p=N[n.dataset.node];const dist=Math.hypot(p[0]-c.x,p[2]-c.z);n.style.filter=`blur(${Math.min(7,Math.max(0,dist-300)/180).toFixed(2)}px)`;});
 const seg=(A,B,u)=>{const p=N[A],q=N[B];return [p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u-Math.sin(Math.PI*u)*180,p[2]+(q[2]-p[2])*u+90];};
 const legs=[['tab','sum',st[2]-0.1,st[2]+0.8],['sum','kpi',st[3]-0.1,st[3]+0.8],['kpi','xl',st[3]+L[3]*0.35,st[3]+L[3]*0.65],['xl','chart',st[4]-0.1,st[4]+0.8]];
 const pos=(tt)=>{for(const [A,B,t0,t1] of legs){if(tt>=t0&&tt<=t1)return seg(A,B,io(sm(t0,t1,tt)));}return null;};
 const orb=el.querySelector('.orb'); const o=pos(t); if(o){orb.style.opacity=1;orb.style.transform=`translate3d(${o[0]}px,${o[1]}px,${o[2]}px)`}else orb.style.opacity=0;
 el.querySelectorAll('.ghost').forEach((g,i)=>{const q=pos(t-(i+1)*0.045); if(q){g.style.opacity=(0.6-i*0.08).toFixed(2);g.style.transform=`translate3d(${q[0]}px,${q[1]}px,${q[2]}px)`}else g.style.opacity=0;});
 let pr=0; legs.forEach(([A,B,t0,t1],i)=>{pr+=0.25*io(sm(t0,t1,t));}); el.querySelector('.floor .prog').style.strokeDashoffset=(6000*(1-pr)).toFixed(0);
 const u1=eo(sm(st[2]+0.8,st[2]+1.8,t)), u2=eo(sm(st[3]+0.8,st[3]+1.8,t)), u4=eo(sm(st[4]+0.8,st[4]+1.8,t));
 el.querySelector('.v-north').textContent='₹'+inr(N0+(N1-N0)*u1); el.querySelector('.v-total').textContent='₹'+inr(T0+(T1-T0)*u2); el.querySelector('.v-units').textContent=inr(U0+(U1-U0)*u2);
 const nb=el.querySelector('.cb-North'); const h=(N0+(N1-N0)*u4)/MX*240; nb.setAttribute('height',h.toFixed(1)); nb.setAttribute('y',(300-h).toFixed(1));
 el.querySelector('.v-top').style.opacity=0.4+0.6*sm(st[3]+L[3]*0.65,st[3]+L[3]*0.65+0.4,t);
 const nr=el.querySelector('[data-node=tab] .new'); const ap=sm(a+0.8,a+L[1]*0.45,t); nr.style.opacity=ap; nr.style.clipPath=`inset(0 ${(1-ap)*100}% 0 0)`;
 const caps=[['01','A new sale is typed into the table'],['02','SUMIFS adds it to North'],['03','The KPI cards update'],['04','XLOOKUP re-checks the top region'],['05','The North column grows']];
 const sts=[a,st[2],st[3],st[3]+L[3]*0.35,st[4]]; let ci=0; sts.forEach((x,i)=>{if(t>=x)ci=i;}); const cap=el.querySelector('.capt');
 cap.querySelector('b').textContent=caps[ci][0]; cap.querySelector('span').textContent=caps[ci][1]; const since=t-sts[ci]; cap.style.opacity=on*cl(since/0.4); cap.style.transform=`translateX(${(1-eo(since/0.5))*-30}px)`;
};
})();
"""

page = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="bgfx"></div>
<div class="brand"><img src="../../assets/brand/logo_v2.png" style="height:56px">Python for <i>AI</i></div>
{"".join(S)}<script>{LIVEJS}{XLIVE}</script></body></html>'''
(HERE / "templates" / "pfa_excel_dash.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S))
