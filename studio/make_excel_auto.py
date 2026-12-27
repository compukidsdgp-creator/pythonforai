#!/usr/bin/env python3
"""Builds templates/pfa_excel_auto.html: Morning Excel Report, in the locked Python for AI standard."""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, TG, ch, g, typed, editor, icon = (NS[k] for k in ("CSS", "TG", "ch", "g", "typed", "editor", "icon"))
INTRO, V2CSS, LIVEJS, HOOK_CSS, yhi, grain = (NS[k] for k in ("INTRO", "V2CSS", "LIVEJS", "HOOK_CSS", "yhi", "grain_dots"))
rain = (HERE / "make_weather_alert.py").read_text(encoding="utf-8")          # the same two camera moves (cold open, run-through)

XCSS = """<style>
.xr{position:absolute;background:#fff;color:#1d2b24;border-radius:18px;overflow:hidden;font-family:Inter;box-shadow:0 0 0 3px #4f8dff55,0 40px 90px #000a}
.xr .in{position:absolute;left:0;top:0;width:1000px;height:620px;transform-origin:0 0}
.xr .hd{height:48px;background:#1e6e48;color:#fff;font:600 20px/48px Inter;padding:0 20px}.xr h4{font:800 32px 'Inter Display',Inter;color:#123c2a;padding:16px 22px 10px;margin:0}
.xr .cards{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;padding:0 22px}.xr .cards div{background:#123c2a;color:#fff;border-radius:8px;padding:10px 14px;font:800 27px 'Inter Display',Inter}.xr .cards small{display:block;font:500 16px Inter;opacity:.8;margin-bottom:2px}
.xr .low{position:absolute;left:22px;right:22px;top:232px;bottom:20px;display:grid;grid-template-columns:310px 1fr;gap:22px}
.xr table{border-collapse:collapse;width:100%;font:500 20px Inter}.xr th{background:#f2b544;text-align:left;padding:7px 10px}.xr td{padding:7.5px 10px;border-bottom:1px solid #e1e6e3}.xr td:last-child,.xr th:last-child{text-align:right}
.sh{position:absolute;background:#fff;color:#22303c;border-radius:16px;overflow:hidden;box-shadow:0 0 0 3px #4f8dff55,0 30px 70px #0009;font:500 26px Inter}
.sh .t{height:54px;background:#e8f1ec;color:#14523a;font:700 23px/54px Inter;padding:0 22px}
.sh .r{display:grid;grid-template-columns:54px 1.35fr 1.4fr .8fr .8fr;border-bottom:1px solid #dfe5e2}.sh .r>*{padding:10px 14px;border-right:1px solid #e8edea;white-space:nowrap}.sh .r>i{font-style:normal;background:#f1f4f2;color:#6a756f;font-size:20px;text-align:center;padding:14px 4px}.sh .r.h{font-weight:800;background:#f7faf8}
.doc{display:flex;gap:14px;align-items:center;background:#e6f4ec;border-radius:12px;padding:10px 14px;margin:8px 0;font:700 21px Inter;color:#14523a}.doc b{background:#1e7b4f;color:#fff;border-radius:8px;padding:9px 8px;font:800 16px Inter}
</style>"""
WEEK = [("Fri", 16170), ("Sat", 22350), ("Sun", 0), ("Mon", 17950), ("Tue", 19350), ("Wed", 16000), ("Thu", 20800)]      # the sample data
DATA = [("10/02/2027", "Water bottle", 12, 250), ("11/02/2027", "Notebook", 42, 60), ("11/02/2027", "Pen set", 24, 120), ("11/02/2027", "School bag", 12, 850), ("11/02/2027", "Geometry box", 15, 180), ("11/02/2027", "Water bottle", 10, 250)]
no = lambda *a, **k: ""


def prog(on=None, done=()):
    names = ["1 Google Sheet", "2 Numbers", "3 Excel file", "4 Telegram", "5 GitHub"]
    return '<div class="prog">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


def chart(w, h, dark=False):
    st, base = w / 7, h - 34; ink = "#cfe0f5" if dark else "#4b5a52"
    return f'<svg viewBox="0 0 {w} {h}" style="width:100%;height:100%;display:block"><path d="M0 {base}H{w}" stroke="{ink}66" stroke-width="2"/>' + "".join(
        f'<g><rect x="{i * st + 9:.0f}" y="{base - v / 25000 * (base - 26):.0f}" width="{st - 18:.0f}" height="{v / 25000 * (base - 26):.0f}" rx="5" fill="{"#f2b544" if i == 6 else "#58c17c" if dark else "#1e7b4f"}"/><text x="{(i + .5) * st:.0f}" y="{base - v / 25000 * (base - 26) - 8:.0f}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="17" fill="{ink}">{f"{int(v / 100 + .5) / 10}k" if v else "0"}</text></g><text x="{(i + .5) * st:.0f}" y="{h - 8}" text-anchor="middle" font-family="Inter" font-size="18" fill="{ink}">{d}</text>' for i, (d, v) in enumerate(WEEK)) + "</svg>"


def report(x, y, w, attrs="", card=no, table=no, graph=no):
    """A picture of the real sales_report.xlsx (sample data)."""
    cards = [("Yesterday", "₹20,800"), ("Units sold", "103"), ("This month", "₹1,80,650"), ("Top product", "School bag")]
    rows = "".join(f"<tr><td>{d} {i + 5:02}</td><td>₹{v // 1000},{v % 1000:03}</td></tr>" if v else f"<tr><td>{d} {i + 5:02}</td><td>₹0</td></tr>" for i, (d, v) in enumerate(WEEK))
    return (f'<div class="xr" style="left:{x}px;top:{y}px;width:{w}px;height:{w * .62:.0f}px" {attrs}><div class="in" style="transform:scale({w / 1000})"><div class="hd">sales_report.xlsx</div><h4>Sales report: 11 Feb 2027</h4><div class="cards">'
            + "".join(f'<div {card(i)}><small>{a}</small>{b}</div>' for i, (a, b) in enumerate(cards))
            + f'</div><div class="low"><div {table()}><table><tr><th>Day</th><th>Revenue</th></tr>{rows}</table></div><div class="wbars" {graph()}>{chart(610, 360)}</div></div></div></div>')


def sheet(x, y, w, attrs="", rows=DATA, row=lambda i: "", head="", title="My sales sheet"):
    return (f'<div class="sh" style="left:{x}px;top:{y}px;width:{w}px" {attrs}><div class="t">▦ {title}</div><div class="r h" {head}><i>1</i><span>Date</span><span>Product</span><span>Units</span><span>Price</span></div>'
            + "".join(f'<div class="r" {row(i)}><i>{i + 2}</i><span>{a}</span><span>{b}</span><span>{c}</span><span>{d}</span></div>' for i, (a, b, c, d) in enumerate(rows)) + "</div>")


def note(style, attrs="", cls="", text="📊 Sales report: 11 Feb 2027", sub="Total: ₹20,800 (+30%)"):
    return (f'<div class="notif small {cls}" style="{style}" {attrs}><div class="hd"><div class="tg">{TG}</div>Report Bot · now</div>'
            f'<div class="doc"><b>XLSX</b>sales_report.xlsx</div><div class="t">{text}</div><div class="b">{sub}</div></div>')


SERVER = '<svg viewBox="0 0 300 260" style="width:100%;height:100%;display:block">' + "".join(f'<rect x="30" y="{20 + i * 76}" width="240" height="62" rx="12" fill="#1c3a6b" stroke="#4f8dff" stroke-width="3"/><circle class="led" cx="62" cy="{51 + i * 76}" r="9" fill="#58c17c"/><path d="M96 {51 + i * 76}h140" stroke="#4f8dff88" stroke-width="8" stroke-linecap="round"/>' for i in range(3)) + "</svg>"
ARR = '<defs><marker id="%s" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#ffd43b"/></marker></defs>'
S = []
card = lambda x, y, w, h, body, a, extra="": f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" {a}>{body}</div>'
tag = lambda x, y, t, a, cls="", size=27: f'<div class="tag {cls}" style="left:{x}px;top:{y}px;font-size:{size}px{"" if cls else ";background:#2c4268;color:#cfe0f5"}" {a}>{t}</div>'

# 1 ---- 3D cold open
S.append(f'''<section class="scene" data-scene="hook">{XCSS}{V2CSS}{HOOK_CSS}
<div class="hk" data-live="whook"><div class="st3"><div class="w3">
<div class="floor" style="transform:translate3d(0,420px,-300px) rotateX(90deg);left:-3200px;top:-1600px"></div>
<div class="ph3 wphone"><div class="scr"><div style="position:absolute;top:80px;width:100%;text-align:center;font:300 100px Inter">7:13</div><div style="position:absolute;top:205px;width:100%;text-align:center;font:500 22px Inter;color:#c8d6ea">Good morning</div>{note("top:290px;left:12px;right:12px;opacity:0")}</div></div>
<div class="node" style="left:-480px;top:-320px;width:960px;height:640px;transform:translate3d(-1450px,0,-360px) rotateY(20deg)"><div class="nt">THE EXCEL FILE PYTHON MADE</div>{report(40, 62, 880)}</div>
<div class="node" style="left:-300px;top:-260px;width:600px;height:520px;transform:translate3d(1450px,0,-360px) rotateY(-20deg)"><div class="nt">GITHUB ACTIONS</div><div style="position:absolute;left:130px;top:80px;width:340px;height:300px">{SERVER}</div><div style="position:absolute;bottom:34px;width:100%;text-align:center;font:800 32px Inter">💻 laptop: off &nbsp;·&nbsp; <span style="color:#58c17c">still running</span></div></div>
</div></div><div class="vig"></div><div class="hcap"><b>01</b><span></span></div>
<div class="hchips"><div class="chip"><span class="ic">▦</span>Google Sheet</div><div class="chip y"><span class="ic">🐍</span>Python + Excel</div><div class="chip"><span class="ic">⚙</span>GitHub Actions</div></div>
</div></section>''')
S.append(INTRO)

# 3 ---- plan
cards = [("Google Sheet", "Read the sales list", "डेटा पढ़ना"), ("Yesterday's numbers", "Total, units, top product", "नंबर"), ("Excel file", "Cards, table and a chart", "एक्सेल"), ("Telegram", "The file on your phone", "टेलीग्राम"), ("GitHub, every morning", "Runs with your laptop off", "हर सुबह")]
S.append(f'''<section class="scene" data-scene="plan">{prog()}{ch("THE PLAN", "What we will build")}
<div class="big" style="left:120px;top:330px" {g(0, fx="pop")}>₹0</div><div class="lbl" style="left:130px;top:560px;font-size:30px" {g(0, 1.0)}>All tools are free</div>
<div class="chip" style="left:120px;top:640px" {g(0, w="कोड", fx="pop")}><span class="ic">⌥</span>Code + sample data</div><div class="lbl" style="left:130px;top:760px;font:600 24px JB" {g(0, w="डिस्क्रिप्शन")}>link in the description ↓</div>
''' + "".join(card(700 + (i % 3) * 400 + (200 if i > 2 else 0), 290 + (i // 3) * 330, 370, 290, f'<span class="num">{i + 1}</span><h3>{t}</h3><p>{p}</p>', g(1, w=w, fx="pop")) for i, (t, p, w) in enumerate(cards)) + "</section>")

# 4 ---- flow
fl = [("▦", "Google Sheet", "you type the sales", 1, "गूगल"), ("⚙️", "GitHub Actions", "every morning", 1, "गिटहब"), ("🐍", "Our Python code", "yesterday's numbers", 2, None), ("📊", "Excel file", "cards and a chart", 2, "चार्ट"), ("📱", "Your phone", "Telegram file", 2, "टेलीग्राम")]
S.append(f'''<section class="scene" data-scene="flow">{prog()}{ch("HOW IT WORKS", "The whole system in one picture")}
<div class="lbl" style="left:80px;top:300px;font-size:30px" {g(0, w="एक तस्वीर")}>One small chain, every morning ↓</div>
''' + "".join(f'<div class="bx{" y" if i == 3 else ""}" style="left:{76 + i * 368}px;top:410px;width:296px;height:210px" {g(s, w=w, fx="pop")}><span class="e">{e}</span>{t}<small>{sub}</small></div>' for i, (e, t, sub, s, w) in enumerate(fl)) + f'''
<svg class="arr">{ARR % "xa1"}{"".join(f'<path d="M{374 + i * 368} 515H{436 + i * 368}" stroke="#ffd43b" stroke-width="5" fill="none" marker-end="url(#xa1)" stroke-dasharray="64" data-len="64" {g(fl[i + 1][3], w=fl[i + 1][4], fx="draw")}/>' for i in range(4))}</svg>
{card(300, 740, 600, 140, "<h3 style='margin-top:0'>✍️ Your job</h3><p>Fill the sheet</p>", g(3, fx="pop"), "padding:22px 30px")}{card(1000, 740, 600, 140, "<h3 style='margin-top:0'>🐍 Python's job</h3><p>Everything after that</p>", g(3, w="रिपोर्ट", fx="pop"), "padding:22px 30px")}</section>''')

# 5 ---- install
S.append(f'''<section class="scene" data-scene="install">{prog()}{ch("SETUP", "Install and make the first report")}
<div class="win term" style="left:90px;top:270px;width:960px;height:640px"><div class="bar"><i></i><i></i><i></i><span class="nm">Terminal: morning-excel-report</span></div><div class="body" style="font-size:27px"><span class="cl" {typed(0, w="टर्मिनल", n=36)}><span class="ps">$</span> pip install -r requirements.txt</span><span class="cl mut" {g(1)}>Successfully installed openpyxl pandas …</span><span class="cl" {g(2)}>&nbsp;</span><span class="cl" {typed(2, 0.2, n=26)}><span class="ps">$</span> python main.py --dry-run</span>
<span class="cl" {g(2, w="सैंपल")}>📊 Sales report: 11 Feb 2027</span><span class="cl" {g(2, w="सैंपल", d=0.3)}>Total: ₹20,800 (+30% from the day before)</span><span class="cl" {g(2, w="सैंपल", d=0.6)}>Top product: School bag</span><span class="cl" {g(2, w="सैंपल", d=0.9)}>This month: ₹1,80,650</span></div></div>
{"".join(card(1100, 270 + i * 128, 740, 108, f'<div style="display:flex;gap:28px;align-items:center;height:100%"><div class="k" style="width:210px;font-size:30px">{a}</div><p style="margin:0;font-size:26px">{b}</p></div>', g(1, w=w, fx="pop"), "padding:0 30px") for i, (a, b, w) in enumerate([("pandas", "works with the data", None), ("openpyxl", "makes the Excel file", "ओपन"), ("requests", "gets the sheet, sends the file", "रिक्वेस्ट्स")]))}
{report(1100, 668, 410, g(2, w="पहली रिपोर्ट", fx="pop"))}{tag(1545, 720, "sales_report.xlsx ✓", g(2, w="पहली रिपोर्ट", d=0.4, fx="pop"), "g", 25)}{tag(1545, 790, "no accounts needed", g(2, w="अकाउंट", fx="pop"), "", 25)}</section>''')

# 6 ---- sheet
rd = [("def csv_link(url):", typed(2, w="सीएसवी", n=18)), ('    found = re.search(r"/d/([\\w-]{20,})", url)', typed(2, w="फ़ंक्शन", n=48)), ('    return (f"https://…/d/{found[1]}"', typed(2, w="एक्सपोर्ट", n=38)), ('            "/export?format=csv")', typed(2, w="बदल", n=34)), ("", g(3)), ("r = requests.get(csv_link(url), timeout=30)", typed(3, n=44)), ("sheet = pd.read_csv(io.BytesIO(r.content))", typed(3, w="टेबल", n=43))]
S.append(f'''<section class="scene" data-scene="sheet">{prog(1)}{ch("PART 1", "Read the Google Sheet")}
{sheet(70, 260, 850, g(0, fx="pop"), DATA[1:5], head=g(0, w="चार नाम", fx="pop"))}
<div class="win" style="left:70px;top:610px;width:850px;height:270px;background:#f7f9fc;color:#1d2838" {g(1, fx="pop")}><div style="padding:24px 32px"><b style="font:800 30px Inter">Share</b><div style="display:flex;justify-content:space-between;margin-top:24px;font:600 26px Inter"><span {g(1, w="एनीवन", fx="pop")}>🌐 Anyone with the link</span><span {g(1, w="व्यूअर", fx="pop")}>Viewer ▾</span></div><div style="margin-top:44px;display:inline-block;background:#1a56c4;color:#fff;border-radius:30px;padding:14px 30px;font:700 25px Inter" {g(1, w="कॉपी", fx="pulse")}>🔗 Copy link</div></div></div>
{editor(960, 260, 900, 390, "sales.py (simplified)", rd)}
<div class="card" style="left:960px;top:690px;width:900px;height:160px;padding:22px 28px" {g(2, w="वेब पेज", fx="pop")}><p style="margin:0;font:600 24px JB">…/d/1AbC…/<span style="color:#ff8f8f">edit</span> → a web page</p><p style="margin:16px 0 0;font:600 24px JB" {g(2, w="एक्सपोर्ट", d=0.6)}>…/d/1AbC…/<span style="color:#58c17c">export?format=csv</span> → only the data</p></div>
{tag(970, 885, "✓ the whole sheet is now a table in Python", g(3, w="टेबल", fx="pop"), "g")}</section>''')

# 7 ---- mistake
big = lambda x, kicker, day, mon, col, a: f'<div class="card" style="left:{x}px;top:270px;width:470px;height:250px;text-align:center;box-shadow:inset 0 0 0 4px {col}" {a}><p style="margin:0">{kicker}</p><div style="font:900 100px \'Inter Display\',Inter;letter-spacing:-3px;margin-top:12px;color:{col};line-height:1">{day}</div><b style="font:800 40px Inter">{mon}</b></div>'
fx1 = [("pd.to_datetime(sheet[\"Date\"],", typed(2, n=32)), ('               format="%d/%m/%Y",', typed(2, w="पहले दिन", n=33)), ('               errors="coerce")', typed(2, w="साल", n=31))]
S.append(f'''<section class="scene" data-scene="mistake">{prog(1)}{ch("COMMON MISTAKE", "Day first, or month first?")}
<div class="card" style="left:725px;top:300px;width:470px;height:180px;text-align:center" {g(0, w="तारीख़", fx="pop")}><p style="margin:0">In the sheet</p><div style="font:800 58px JB;margin-top:20px;color:#ffd43b">11/02/2027</div></div>
{big(120, "What we mean", "11", "February", "#58c17c", g(0, w="यानी", fx="pop"))}{big(1330, "What pandas reads", "2", "November", "#ef4444", g(1, w="महीना", fx="pop"))}
{note("left:1330px;right:auto;top:570px;width:470px", g(1, w="रिपोर्ट", fx="pop"), text="No sales in the sheet for this day", sub="…and no error at all")}
{tag(748, 505, "day 12 or less: no error", g(1, w="बारह", fx="pop"), "r", 28)}
{tag(1010, 610, "sale moved to Nov →", g(1, w="पहुँच", fx="pop"), "", 25)}
{editor(120, 580, 850, 250, "sales.py: the fix", fx1)}
{tag(120, 860, "%d day", g(2, w="दिन", fx="pop"), "", 28)}{tag(300, 860, "%m month", g(2, w="महीना", fx="pop"), "", 28)}{tag(520, 860, "%Y year", g(2, w="साल", fx="pop"), "", 28)}
<div class="card" style="left:120px;top:940px;width:1680px;height:92px;padding:0 30px;display:flex;align-items:center;gap:26px" {g(3, w="हमारा कोड", fx="pop")}><b style="font:700 30px Inter">⚠️ Skipped 1 row(s). Please check row 14.</b><span style="font:500 25px Inter;color:#9fb3cf" {g(3, w="कौन-सी", fx="pop")}>← the same number that you see in the sheet</span></div></section>''')

# 8 ---- numbers
nm = [('df["Revenue"] = df["Units"] * df["Price"]', typed(0, w="रेवेन्यू", n=42)), ("", g(1)), ('today = datetime.now(ZoneInfo("Asia/Kolkata")).date()', typed(1, w="भारत", n=54)), ("day = today - timedelta(days=1)", typed(1, n=33)), ("", g(2)), ('by_day = df.groupby("Date")["Revenue"].sum()', typed(2, n=46)),
      ('mine = df[df["Date"] == day]', typed(2, w="कल हर", n=30)), ('products = mine.groupby("Product")["Revenue"].sum()', typed(2, w="प्रोडक्ट", n=53)), ("", g(3)), ("change = (total - before) / before", typed(3, w="तीस", n=36))]
prods = [("School bag", 10200), ("Pen set", 2880), ("Geometry box", 2700), ("Notebook", 2520), ("Water bottle", 2500)]
S.append(f'''<section class="scene" data-scene="numbers">{prog(2, (1,))}{ch("PART 2", "Yesterday's numbers")}
{editor(60, 260, 1080, 560, "sales.py (simplified)", nm)}<div class="lbl" style="left:70px;top:845px" {g(0, 1.5)}>The exact version is on GitHub.</div>
{tag(70, 900, "GitHub's computer runs on UTC, so we name our own time zone", g(1, w="यूटीसी", fx="pop"))}
{card(1180, 260, 680, 120, '<p style="margin:0;font:700 30px JB">12 <small style="color:#9fb3cf">units</small> × ₹850 = <span style="color:#ffd43b">₹10,200</span></p>', g(0, w="गुणा", fx="pop"), "padding:38px 30px")}
<div class="card" style="left:1180px;top:410px;width:680px;height:310px;padding:20px 30px" {g(2, w="प्रोडक्ट", fx="pop")}><p style="margin:0">Yesterday, by product</p>{"".join(f'<div style="display:grid;grid-template-columns:190px 1fr 100px;gap:14px;align-items:center;margin-top:11px;font:600 23px Inter" {g(2, w="प्रोडक्ट", d=0.2 + i * .15)}><span>{p}</span><i style="display:block;height:20px;border-radius:6px;background:{"#f2b544" if i == 0 else "#3776ab"};width:{v / 102:.0f}%"></i><span style="text-align:right">₹{v:,}</span></div>' for i, (p, v) in enumerate(prods))}</div>
{card(1180, 750, 330, 190, '<p style="margin:0">Yesterday</p><b style="font:900 62px Inter Display,Inter;color:#ffd43b">₹20,800</b>', g(3, w="बीस हज़ार", fx="pop"), "padding:28px 30px")}{card(1530, 750, 330, 190, '<p style="margin:0">Day before: ₹16,000</p><b style="font:900 62px Inter Display,Inter;color:#58c17c">+30%</b>', g(3, w="तीस", fx="pop"), "padding:28px 30px")}</section>''')

# 9 ---- excel
xl = [("wb = Workbook()", typed(0, w="वर्कबुक", n=15)), ("ws = wb.active", typed(0, w="वर्कबुक", d=0.6, n=14)), ('ws["B5"] = 20800', typed(0, w="कार्ड", n=16)), ("", g(1)), ("chart = BarChart()", typed(1, w="बार चार्ट", n=18)), ("chart.add_data(week, titles_from_data=True)", typed(1, w="बार चार्ट", d=0.5, n=44)), ('ws.add_chart(chart, "H4")', typed(1, w="बार चार्ट", d=1.4, n=26)), ("", g(1, w="दूसरी")), ('data = wb.create_sheet("Data")', typed(1, w="दूसरी", n=31)), ('wb.save("sales_report.xlsx")', typed(1, w="पूरा", n=29))]
kw = ["कल की", "यूनिट्स", "महीने", "टॉप"]
S.append(f'''<section class="scene" data-scene="excel">{prog(3, (1, 2))}{ch("PART 3", "Build the Excel file")}
{editor(60, 260, 860, 560, "report.py (simplified)", xl)}
{report(960, 260, 900, g(0, 0.5, fx="pop"), card=lambda i: g(0, w=kw[i], fx="pop"), table=lambda: g(1), graph=lambda: g(1, w="बार चार्ट", fx="pop"))}
<div class="card" style="left:60px;top:850px;width:860px;height:180px;padding:22px 30px;box-shadow:inset 0 0 0 3px #ef4444" {g(2, w="फ़ॉर्मूला", fx="pop")}><p style="margin:0;font:700 28px JB" {g(2, w="पाइथन")}>ws["B5"] = <span style="color:#ff8f8f">"=SUM(Data!E:E)"</span></p><p style="margin:14px 0 0;font-size:26px" {g(2, w="ख़ाली", fx="pop")}>Until Excel opens it: <span style="display:inline-block;width:130px;height:34px;background:#fff;border-radius:6px;vertical-align:middle"></span> <span {g(3, w="प्रीव्यू")}>&nbsp;Often in a phone preview too</span></p></div>
<div class="card" style="left:960px;top:850px;width:900px;height:180px;padding:22px 30px;box-shadow:inset 0 0 0 3px #58c17c" {g(3, w="तैयार", fx="pop")}><p style="margin:0;font:700 28px JB">ws["B5"] = <span style="color:#58c17c">20800</span></p><p style="margin:14px 0 0;font-size:26px">The same number on every phone and computer: <b style="color:#ffd43b">₹20,800</b></p></div></section>''')

# 10 ---- bot
ck = [("def send_file(token, chat_id, path, text):", typed(2, n=43)), ('    with open(path, "rb") as f:', typed(2, w="फ़ाइल", n=32)), ("        requests.post(", typed(2, w="फ़ाइल", d=0.7, n=22)), ('            f"https://api.telegram.org/bot{token}/sendDocument",', typed(2, w="कैप्शन", n=65)), ('            data={"chat_id": chat_id, "caption": text},', typed(2, w="सार", n=57)), ('            files={"document": f})', typed(2, w="टॉप", n=36))]
S.append(f'''<section class="scene" data-scene="bot">{prog(4, (1, 2, 3))}{ch("PART 4", "Send it on Telegram")}
<div class="phone" style="left:120px;top:215px;height:840px"><div class="scr"><div class="notch"></div><div class="chat"><div class="top"><div class="av">BF</div><div>BotFather<small>bot</small></div></div><div class="msgs"><div class="m me" {g(0, w="स्लैश")}>/newbot</div><div class="m me" {g(0, w="अपना")}>Report Bot</div><div class="m me" {g(0, w="बनाइए")}>my_excel_report_bot</div><div class="m" {g(0, w="टोकन", fx="pop")}>Done! Use this token to access the HTTP API:<br><span class="tk">7012345678:AAH•••••••••••••••••</span></div></div></div></div></div>
<div class="win br" style="left:620px;top:250px;width:1230px;height:190px" {g(1, w="गेट-अपडेट्स", fx="pop")}><div class="bar"><i></i><i></i><i></i></div><div class="addr"><span>api.telegram.org/bot&lt;TOKEN&gt;/getUpdates</span></div><div class="json" style="padding:18px 30px">"chat": {{<span style="position:relative"><span class="mk" style="left:-8px;right:-8px;top:-2px;--m:0;opacity:var(--m)" {g(1, w="चैट आईडी", fx="mark")}></span>"id": <span class="nu">123456789</span></span>, "type": "private"}}</div></div>
{editor(620, 470, 1230, 350, "main.py (simplified)", ck)}
{note("left:620px;right:auto;top:845px;width:560px", g(2, w="सार", fx="pop"), text="Total: ₹20,800 (+30%)", sub="Top product: School bag · This month: ₹1,80,650")}
{tag(1220, 870, "✗ print(error): it contains the token", g(3, w="एरर", fx="pop"), "r")}{tag(1220, 945, "✓ only: “Check BOT_TOKEN and CHAT_ID”", g(3, w="टोकन", fx="pop"), "g")}</section>''')

# 11 ---- limits
lim = [("🔗", "The link is the key", "Keep it in Secrets. No customer names or phone numbers in the sheet.", 0, "लिंक है", "ग्राहकों"), ("🙈", "The report stays with you", "Not saved on GitHub. No sales numbers in the log.", 1, "रिपोर्ट", "लॉग"), ("⏳", "GitHub can run late, or skip a run", "Public repos: schedules pause after 60 quiet days.", 2, "देर से", "साठ दिन")]
S.append(f'''<section class="scene" data-scene="limits">{prog(None, (1, 2, 3, 4))}{ch("GOOD TO KNOW", "Keep your data safe")}
''' + "".join(f'<div class="card" style="left:130px;top:{290 + i * 235}px;width:1660px;height:200px;display:flex;gap:36px;align-items:center" {g(s, w=w, fx="pop")}><div style="font-size:84px">{e}</div><div><h3 style="font-size:42px">{t}</h3><p style="font-size:29px" {g(s, w=w2)}>{p}</p></div></div>' for i, (e, t, p, s, w, w2) in enumerate(lim)) + "</section>")

# 12 ---- cinematic
N = {"gh": (0, 0, 0), "api": (1000, -60, -560), "win": (2050, 0, 0), "tg": (2950, -100, -560), "you": (3850, 0, 0)}


def node(k, w, h, inner, title):
    x, y, z = N[k]
    return f'<div class="node" data-node="{k}" style="left:{-w // 2}px;top:{-h // 2}px;width:{w}px;height:{h}px;transform:translate3d({x}px,{y}px,{z}px)"><div class="nt">{title}</div>{inner}</div>'


pts = " ".join(f"{x + 1200},{z + 1600}" for x, y, z in N.values())
S.append(f'''<section class="scene" data-scene="demo">{V2CSS}{prog(None, (1, 2, 3, 4))}{ch("INSIDE THE SYSTEM", "One morning, from the inside")}
<div class="cine" data-live="wcine"><div class="st3"><div class="w3"><div class="floor"><svg viewBox="0 0 6400 3200"><polyline points="{pts}" fill="none" stroke="#3d7dff55" stroke-width="10" stroke-dasharray="30 26"/><polyline class="prog" points="{pts}" fill="none" stroke="#ffd43b" stroke-width="12" stroke-dasharray="6000" stroke-dashoffset="6000"/></svg></div>
{node("gh", 560, 560, f'<div style="position:absolute;left:120px;top:76px;width:320px;height:280px">{SERVER}</div><div style="position:absolute;bottom:40px;width:100%;text-align:center;font:800 54px Inter">7:13 AM<br><span style="font:600 25px JB;color:#9fc3ff">python main.py</span></div>', "<b>01</b>GITHUB WAKES UP")}
{node("api", 700, 520, sheet(30, 66, 640, "", DATA[1:5]) .replace("font:500 26px", "font:500 21px") + '<div class="ans" style="position:absolute;bottom:26px;width:100%;text-align:center;font:700 26px JB;color:#5dffb0">dates and numbers checked ✓</div>', "<b>02</b>READ THE SHEET")}
{node("win", 860, 640, report(30, 62, 800) + '<div class="join" style="position:absolute;bottom:14px;width:100%;text-align:center;font:800 28px Inter;color:#ffd43b">sales_report.xlsx is ready</div>', "<b>03</b>BUILD THE REPORT")}
{node("tg", 440, 400, f'<div style="position:absolute;left:50%;top:80px;width:160px;height:160px;margin-left:-80px">{icon("telegram", 160)}</div><div style="position:absolute;bottom:34px;width:100%;text-align:center;font:700 27px JB">sendDocument ✓</div>', "<b>04</b>SEND")}
{node("you", 420, 640, f'<div style="position:absolute;left:24px;right:24px;top:64px;bottom:24px;border-radius:34px;background:linear-gradient(170deg,#294b7a,#162a48)"><div style="position:absolute;top:50px;width:100%;text-align:center;font:300 84px Inter">7:13</div>{note("top:200px;left:12px;right:12px;opacity:0")}</div>', "<b>05</b>YOUR PHONE")}
<div class="orb"></div>{'<div class="ghost"></div>' * 7}</div></div><div class="vig"></div>
<svg class="grain" width="2020" height="1180"><defs><pattern id="gr4" width="512" height="512" patternUnits="userSpaceOnUse">{grain}</pattern></defs><rect class="grr" width="2020" height="1180" fill="url(#gr4)"/></svg>
<div class="bars"><i class="bt" style="top:0"></i><i class="bb" style="bottom:0"></i></div><div class="capt"><b>01</b><span></span></div></div></section>''')

# 13 ---- repo
cmds = (("git init", "गिट इनिट"), ("git add .", "गिट ऐड"), ('git commit -m "Morning report v1"', "गिट कमिट"), ("git branch -M main", "ब्रांच"), ("git remote add origin &lt;repo URL&gt;", "लिंक"), ("git push -u origin main", "गिट पुश"))
S.append(f'''<section class="scene" data-scene="repo">{prog(5, (1, 2, 3, 4))}{ch("PART 5", "Put it on GitHub")}
{editor(70, 260, 760, 220, ".gitignore", [("sales_report.xlsx", typed(0, w="एक्सेल", n=18)), ("__pycache__/", typed(0, w="एक्सेल", d=1.0, n=12))])}
<div class="win term" style="left:70px;top:520px;width:900px;height:420px"><div class="bar"><i></i><i></i><i></i><span class="nm">Terminal</span></div><div class="body" style="font-size:26px;line-height:1.6">{"".join(f'<span class="cl" {typed(1, w=w, n=len(c))}><span class="ps">$</span> {c}</span>' for c, w in cmds)}</div></div>
<div class="gh" style="left:1010px;top:260px;width:840px;height:430px" {g(1, w="ख़ाली", fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} you / <b>morning-excel-report</b></div>
<div style="padding:20px 26px;font:600 23px Inter" {g(2)}>⚙ Settings → <span style="color:#58a6ff" {g(2, w="सीक्रेट्स")}>Secrets and variables</span> <span {g(2, w="ऐक्शन्स")}>→ Actions</span></div><div style="padding:0 26px 20px" {g(2, w="ऐक्शन्स")}><span class="btn">New repository secret</span></div>
<div class="row" {g(2, w="शीट")}><span>🔒 SHEET_URL</span><span>Updated now</span></div><div class="row" {g(2, w="बॉट टोकन")}><span>🔒 BOT_TOKEN</span><span>Updated now</span></div><div class="row" {g(2, w="चैट आईडी")}><span>🔒 CHAT_ID</span><span>Updated now</span></div></div>
<div class="gh" style="left:1010px;top:730px;width:400px;height:130px" {g(3, w="टेस्ट", fx="pop")}><div class="hd">{icon("githubactions", 30)} Actions</div><div class="row" style="font-family:Inter"><span><span style="color:#3fb950">✓</span> 12 tests passed</span></div></div>
<div class="notif small" style="left:1440px;right:auto;top:730px;width:410px" {g(3, w="टेलीग्राम", fx="pop")}><div class="hd"><div class="tg">{TG}</div>Report Bot · now</div><div class="t">✅ Tests passed, new version is live</div></div></section>''')

# 14 ---- schedule
ym = [("on:", typed(0, w="वर्कफ़्लोज़", n=3)), ("  schedule:", typed(0, w="फ़ाइल", n=11)), ('    - cron: "13 7 * * *"', typed(0, w="तेरह", n=24)), ('      timezone: "Asia/Kolkata"', typed(1, w="टाइमज़ोन", n=30)), ("  workflow_dispatch:", typed(1, w="हिसाब", n=20)), ("steps:", typed(2, n=6)), ("  - uses: actions/setup-python@v5", typed(2, 0.6, n=33)), ("  - run: pip install -r requirements.txt", typed(2, w="पूरे", n=40)), ("  - run: python main.py", typed(2, w="क्योंकि", n=24)), ("    env:", typed(2, w="शुरुआत", n=8)), ("      SHEET_URL: ${{ secrets.SHEET_URL }}", typed(2, w="शुरुआत", d=0.3, n=40)), ("      # BOT_TOKEN and CHAT_ID in the same way", typed(2, w="भीड़", n=46))]
S.append(f'''<section class="scene" data-scene="schedule">{prog(5, (1, 2, 3, 4))}{ch("RUN IT EVERY MORNING", "One schedule, in Indian time")}
<div class="win ed" style="left:60px;top:250px;width:1000px;height:690px"><div class="bar"><i></i><i></i><i></i><span class="nm">.github/workflows/report.yml (shortened)</span></div><div class="body"><div class="ln">{"".join(f"{i + 1}<br>" for i in range(len(ym)))}</div><div class="code">{"".join(f'<span class="cl" {a}>{yhi(c)}</span>' for c, a in ym)}</div></div></div>
{card(1110, 250, 740, 150, f'<div class="k">"13 7 * * *"</div><p style="margin:12px 0 0;font-size:28px" {g(0, w="मतलब", fx="pop")}>minute 13, hour 7, every day</p>', g(0, w="तेरह", fx="pop"), "padding:24px 30px")}
{card(1110, 425, 355, 170, '<p style="margin:0">No time zone line</p><b style="font:900 50px Inter Display,Inter;color:#ff8f8f">12:43 PM</b><p style="margin:0;font-size:22px">in India (7:13 UTC)</p>', g(1, w="यूटीसी", fx="pop"), "padding:20px 26px")}{card(1495, 425, 355, 170, '<p style="margin:0">Asia/Kolkata</p><b style="font:900 50px Inter Display,Inter;color:#58c17c">7:13 AM</b><p style="margin:0;font-size:22px">in India ✓</p>', g(1, w="कोलकाता", fx="pop"), "padding:20px 26px")}
{tag(1110, 622, "The start of every hour is the busiest time on GitHub", g(2, w="भीड़", fx="pop"))}
<div class="gh" style="left:1110px;top:700px;width:740px;height:150px" {g(3, fx="pop")}><div class="hd">{icon("githubactions", 30)} Actions → Morning Excel report</div><div style="padding:20px 26px"><span class="btn" {g(3, w="रन वर्कफ़्लो", fx="pulse")}>Run workflow ▾</span></div></div>
{note("left:1110px;right:auto;top:868px;width:740px", g(3, w="फ़ाइल", fx="pop"))}</section>''')

# 15 + 16 ---- challenge, outro
S.append(f'''<section class="scene" data-scene="challenge">{prog(None, (1, 2, 3, 4, 5))}{ch("YOUR TURN", "The challenge")}
{card(130, 330, 800, 300, '<span class="num">1</span><h3>A weekly report on Mondays</h3><p>Add up the last seven days and compare them with the week before.</p>', g(0, w="सोमवार", fx="pop"))}{card(990, 330, 800, 300, '<span class="num">2</span><h3>A low sales warning</h3><p>Start the message with ⚠️ when yesterday is below a limit you choose.</p>', g(0, w="चेतावनी", fx="pop"))}
<div class="card" style="left:130px;top:700px;width:1660px;padding:24px 30px" {g(1, w="गिटहब लिंक", fx="pop")}><p style="margin:0;font:600 26px Inter;color:#9fb3cf">💬 Comment</p><h3 style="font:600 30px JB;margin-top:10px">Here's my version → github.com/&lt;you&gt;/morning-excel-report</h3></div></section>''')
S.append(f'''<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:320px;width:1660px" {g(0)}>“Spend your time reading the report,<span {g(0, w="समझने")}> not making it.</span></div><div class="quote" style="left:130px;top:520px;width:1660px;color:#ffd43b" {g(0, w="पाइथन को")}>Let Python do the making.”</div>
{card(130, 770, 1000, 150, '<p style="margin:0">Ideas for later</p><h3>More small daily jobs, done by Python</h3>', g(1, w="छोटे", fx="pop"), "padding:22px 30px")}<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div></section>''')

LIVE = {"json": json, "N": N}
exec(rain[rain.index('WLIVE = """'):rain.index("page = f'''")], LIVE)
JS = LIVE["WLIVE"]
for a, b in (("'A message before you leave home','Python finds the rainy hours','GitHub runs it, even with your laptop off'", "'The report is on your phone','Python made this Excel file','GitHub runs it, even with your laptop off'"),
             ("'Ask: what are the next 12 hours like?','Find: rainy hours join into one period','Send: the bot writes to you','Message: before you leave home'", "'Read: every row of your sheet','Build: cards, a table and a chart','Send: the bot sends the file','The report is on your phone'")):
    assert a in JS; JS = JS.replace(a, b)

spec = {s["id"]: [x if isinstance(x, str) else x["me"] for x in s["say"]] for s in json.loads((HERE / "specs/pfa_excel_auto.json").read_text(encoding="utf-8"))["scenes"]}
for part in S:                                                             # every cue word must really be spoken in its line
    k = re.search(r'data-scene="(\w+)"', part)[1]
    for s, w in re.findall(r'data-s="(\d+)"(?: data-d="[^"]*")? data-w="([^"]+)"', part):
        if k != "intro" and w not in spec[k][int(s)]: raise SystemExit(f"{k} line {s}: '{w}' is not spoken")
page = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}.ed .body,.term .body,.json,.card h3{{font-variant-ligatures:none;font-feature-settings:"calt" 0,"liga" 0}}</style></head><body><div class="bgfx"></div>
<div class="brand"><img src="../../assets/brand/logo_v2.png" style="height:56px">Python for <i>AI</i></div>
{"".join(S)}<script>{LIVEJS}{JS}</script></body></html>'''
(HERE / "templates" / "pfa_excel_auto.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S))
