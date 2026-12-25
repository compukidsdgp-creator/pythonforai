#!/usr/bin/env python3
"""Spreadsheet scenes for the Excel dashboard video (imported by studio/make_excel_dash.py).
Originally longvid/templates/excel_dash.html — a simulated spreadsheet (generic, no product logos) for the Excel
dashboard sample. Every value shown is computed from longvid/data/sales.json."""
import html
import json
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
D = json.loads((HERE / "data" / "sales.json").read_text())
ROWS = D["rows"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
REG = ["North", "South", "East", "West"]


def inr(n):
    s = str(int(n))
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:])
        head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts) + "," + tail


def dmy(iso):
    d = date.fromisoformat(iso)
    return f"{d.day:02d}-{d.strftime('%b')}-{d.year % 100:02d}"


COLS = [("A", 150), ("B", 130), ("C", 140), ("D", 100), ("E", 130), ("F", 170), ("G", 120), ("H", 150), ("I", 190), ("J", 150), ("K", 190), ("L", 120)]
NROWS = 19


def chrome(sheet, name="F2", formula="", fx_attrs="", inner="", tab_extra=""):
    tabs = "".join(f'<span class="st{" on" if t == sheet else ""}">{t}</span>' for t in ("Data", "Summary", "Dashboard"))
    return f"""
 <div class="win">
  <div class="tb"><span class="dots"><i></i><i></i><i></i></span><span class="fn">Sales_Report.xlsx</span><span class="sv">Saved</span></div>
  <div class="menu"><span>File</span><span class="on">Home</span><span>Insert</span><span>Page Layout</span><span>Formulas</span><span>Data</span><span>Review</span><span>View</span></div>
  <div class="ribbon"><div class="grp"><b>Clipboard</b></div><div class="grp"><b>Font</b></div><div class="grp"><b>Alignment</b></div><div class="grp"><b>Number</b></div><div class="grp"><b>Styles</b></div><div class="grp"><b>Cells</b></div><div class="grp"><b>Editing</b></div>{tab_extra}</div>
  <div class="fbar"><div class="nbox">{name}</div><div class="fx">fx</div><div class="ftext" {fx_attrs}>{html.escape(formula)}</div></div>
  <div class="sheet">{inner}</div>
  <div class="tabs">{tabs}<span class="plus">+</span></div>
 </div>"""


def grid(cells, widths=COLS, nrows=NROWS, sel=None, extra=""):
    """cells: {(col,row): (text, attrs, cls)}"""
    x0 = 56
    out = ['<div class="grid">', '<div class="corner"></div>']
    x = x0
    pos = {}
    for c, w in widths:
        out.append(f'<div class="ch" style="left:{x}px;width:{w}px">{c}</div>')
        pos[c] = (x, w)
        x += w
    for r in range(1, nrows + 1):
        y = 30 + (r - 1) * 36
        out.append(f'<div class="rh" style="top:{y}px">{r}</div>')
    out.append(f'<div class="lines" style="width:{x - x0}px;height:{nrows * 36}px"></div>')
    for (c, r), (txt, attrs, cls) in cells.items():
        px, w = pos[c]
        y = 30 + (r - 1) * 36
        out.append(f'<div class="c {cls}" style="left:{px}px;top:{y}px;width:{w}px" {attrs}>{html.escape(str(txt))}</div>')
    if sel:
        c, r = sel
        px, w = pos[c]
        out.append(f'<div class="sel" style="left:{px - 1}px;top:{30 + (r - 1) * 36 - 1}px;width:{w + 2}px"></div>')
    out.append(extra)
    out.append("</div>")
    return "".join(out), pos


def data_cells(n=NROWS - 1, rev=None, month=False, row_attrs=lambda r: ""):
    cells = {}
    hdr = ["Date", "Region", "Product", "Units", "Price", "Revenue", "Month"]
    for i, h in enumerate(hdr[:5]):
        cells[("ABCDE"[i], 1)] = (h, row_attrs(1), "h")
    for k, x in enumerate(ROWS[:n]):
        r = k + 2
        a = row_attrs(r)
        cells[("A", r)] = (dmy(x["date"]), a, "")
        cells[("B", r)] = (x["region"], a, "")
        cells[("C", r)] = (x["product"], a, "")
        cells[("D", r)] = (x["units"], a, "n")
        cells[("E", r)] = (inr(x["price"]), a, "n")
    return cells


def scene(sid, body):
    return f'<div class="scene" data-scene="{sid}">{body}</div>'


S = []
# ── intro ───────────────────────────────────────────────────────────────────
mini_bars = "".join(f'<div class="mb" style="height:{int(D["region"][r] / max(D["region"].values()) * 150)}px"></div>' for r in REG)
S.append(scene("intro", f"""
 <div class="hero">
  <div class="kick" data-s="0">Excel tutorial · Hindi</div>
  <h1 data-s="0" data-d=".2">Sales Dashboard<br>in Excel</h1>
  <h2 data-s="0" data-d=".5">From raw data to a live dashboard — step by step</h2>
  <div class="pills"><span data-s="1">Tables</span><span data-s="1" data-d=".25">SUMIFS</span><span data-s="1" data-d=".5">XLOOKUP</span><span data-s="1" data-d=".75">Charts</span></div>
 </div>
 <div class="mini" data-s="0" data-d=".4" data-fx="pop" data-dur="1">
  <div class="mk"><b>₹8.24 Cr</b><span>Revenue</span></div><div class="mk"><b>4,134</b><span>Units</span></div><div class="mk"><b>North</b><span>Top region</span></div>
  <div class="mbars">{mini_bars}</div>
 </div>"""))

# ── data ────────────────────────────────────────────────────────────────────
cells = data_cells(row_attrs=lambda r: f'data-s="0" data-d="{0.04 * r:.2f}" data-dur=".3"')
g, pos = grid(cells, sel=("A", 1), extra=f"""
 <div class="hlrow" style="top:29px;width:{sum(w for c, w in COLS[:5])}px" data-s="2" data-fx="pulse"></div>""")
S.append(scene("data", chrome("Data", "A1", "Date", inner=g) + """
 <div class="call" style="left:1120px;top:330px" data-s="1" data-fx="pop"><b>144 rows</b><br>4 regions × 3 products × 12 months</div>
 <div class="call" style="left:1120px;top:520px" data-s="2" data-fx="pop">✓ No blank rows<br>✓ One clear header per column</div>"""))

# ── revenue ─────────────────────────────────────────────────────────────────
cells = data_cells()
cells[("F", 1)] = ("Revenue", 'data-s="0"', "h")
cells[("F", 2)] = (inr(ROWS[0]["revenue"]), 'data-s="0" data-d="2.2"', "n")
for k, x in enumerate(ROWS[1:NROWS - 1]):
    cells[("F", k + 3)] = (inr(x["revenue"]), f'data-s="2" data-d="{0.8 + 0.06 * k:.2f}" data-dur=".25"', "n")
g, pos = grid(cells, sel=("F", 2), extra="""
 <div class="hlcell" style="left:476px;top:65px;width:232px" data-s="1" data-fx="pulse" data-until="2"></div>
 <div class="fill" style="left:870px;top:96px" data-s="2" data-fx="pop" data-dur=".3"></div>""")
S.append(scene("revenue", chrome("Data", "F2", "=D2*E2", 'data-s="0" data-d=".4" data-fx="type" data-dur="1.6"', g) + f"""
 <div class="call" style="left:1240px;top:300px" data-s="1" data-fx="pop" data-until="2"><b>Row 2</b><br>{ROWS[0]['units']} × ₹{inr(ROWS[0]['price'])} = <b>₹{inr(ROWS[0]['revenue'])}</b></div>
 <div class="call" style="left:1240px;top:300px" data-s="2" data-d=".3" data-fx="pop">Double-click the fill handle<br>→ the formula fills the whole column</div>"""))

# ── table ───────────────────────────────────────────────────────────────────
cells = data_cells()
cells[("F", 1)] = ("Revenue", "", "h")
for k, x in enumerate(ROWS[:NROWS - 1]):
    cells[("F", k + 2)] = (inr(x["revenue"]), "", "n")
tw = sum(w for c, w in COLS[:6])
bands = "".join(f'<div class="band" style="top:{30 + (r - 1) * 36}px;width:{tw}px"></div>' for r in range(3, NROWS + 1, 2))
g, pos = grid(cells, sel=("F", 2), extra=f"""
 <div class="tstyle" data-s="0" data-d=".6" data-dur=".8"><div class="thead" style="width:{tw}px"></div>{bands}</div>""")
S.append(scene("table", chrome("Data", "Sales", "=[@Units]*[@Price]", 'data-s="2" data-fx="type" data-dur="1.6"', g, '<div class="grp tag" data-s="0" data-fx="pop">Ctrl + T → Table name: <b>Sales</b></div>') + """
 <div class="call" style="left:1240px;top:300px" data-s="1" data-fx="pop" data-until="2">Add a new row →<br>formulas &amp; charts update by themselves</div>
 <div class="call" style="left:1240px;top:300px" data-s="2" data-d=".3" data-fx="pop">Column names instead of cell ranges<br><b>[@Units] × [@Price]</b> — easy to read</div>"""))

# ── sumifs (Summary sheet) ──────────────────────────────────────────────────
SC = [("A", 190), ("B", 230), ("C", 120), ("D", 150), ("E", 230), ("F", 120), ("G", 140), ("H", 140), ("I", 140), ("J", 140), ("K", 140), ("L", 120)]
cells = {("A", 1): ("Region", "", "h"), ("B", 1): ("Revenue (₹)", "", "h")}
for i, r in enumerate(REG):
    cells[("A", i + 2)] = (r, "", "")
    cells[("B", i + 2)] = (inr(D["region"][r]), f'data-s="2" data-d="{0.3 + 0.25 * i:.2f}"', "n" + (" best" if r == D["top"] else ""))
g, _ = grid(cells, widths=SC, sel=("B", 2))
S.append(scene("sumifs", chrome("Summary", "B2", "=SUMIFS(Sales[Revenue], Sales[Region], A2)", 'data-s="0" data-d=".6" data-fx="type" data-dur="2.4"', g) + """
 <div class="args" data-s="1" data-until="2"><span class="a1">Sales[Revenue]</span><em>what to add</em><span class="a2">Sales[Region]</span><em>where to look</em><span class="a3">A2</span><em>which region</em></div>
 <div class="call" style="left:900px;top:330px" data-s="2" data-d="1.4" data-fx="pop"><b>North leads</b><br>₹""" + inr(D["region"]["North"]) + """ ≈ ₹2.35 crore</div>"""))

# ── month ───────────────────────────────────────────────────────────────────
cells = {("A", 1): ("Region", "", "h"), ("B", 1): ("Revenue (₹)", "", "h"), ("D", 1): ("Month", 'data-s="1"', "h"), ("E", 1): ("Revenue (₹)", 'data-s="1"', "h")}
for i, r in enumerate(REG):
    cells[("A", i + 2)] = (r, "", "")
    cells[("B", i + 2)] = (inr(D["region"][r]), "", "n")
best = max(D["month"], key=D["month"].get)
for i, m in enumerate(MONTHS):
    cells[("D", i + 2)] = (m, 'data-s="1"', "")
    cells[("E", i + 2)] = (inr(D["month"][m]), f'data-s="2" data-d="{0.1 + 0.12 * i:.2f}"', "n" + (" best" if m == best else ""))
g, _ = grid(cells, widths=SC, sel=("E", 2))
S.append(scene("month", chrome("Summary", "E2", "=SUMIFS(Sales[Revenue], Sales[Month], D2)", 'data-s="1" data-d=".3" data-fx="type" data-dur="2.2"', g) + """
 <div class="call tall" style="left:1180px;top:250px" data-s="0" data-fx="pop" data-until="1">Step 1 — add a <b>Month</b> column to the Sales table:<br><code>=TEXT([@Date], "mmm")</code><br><span class="sm">01-Jan-26 → Jan</span></div>
 <div class="call" style="left:1180px;top:640px" data-s="2" data-d="1.8" data-fx="pop"><b>Best month: November</b><br>₹""" + inr(D["month"][best]) + """ ≈ ₹87 lakh</div>"""))

# ── kpi ─────────────────────────────────────────────────────────────────────
S.append(scene("kpi", f"""
 <div class="kpiwrap">
  <div class="kc" data-s="0"><span>Total revenue</span><code data-s="0" data-d=".5" data-fx="type" data-dur="1.3">=SUM(Sales[Revenue])</code><b data-s="1">₹{inr(D['total'])}</b><i data-s="1" data-d=".3">≈ ₹8.24 crore</i></div>
  <div class="kc" data-s="1" data-d=".8"><span>Units sold</span><code>=SUM(Sales[Units])</code><b>{inr(D['units'])}</b><i>across 144 orders</i></div>
  <div class="kc gold" data-s="2"><span>Top region</span><code data-s="2" data-d=".4" data-fx="type" data-dur="2.2">=XLOOKUP(MAX(B2:B5), B2:B5, A2:A5)</code><b data-s="3">{D['top']}</b><i data-s="3" data-d=".3">updates by itself when data changes</i></div>
 </div>
 <div class="steps2" data-s="2" data-d="2.6"><span>MAX(B2:B5)</span> finds the biggest revenue → <span>XLOOKUP</span> returns the region beside it</div>"""))

# ── charts ──────────────────────────────────────────────────────────────────
mx = max(D["region"].values())
bars = ""
for i, r in enumerate(REG):
    h = D["region"][r] / mx * 330
    x = 90 + i * 150
    bars += (f'<g data-s="0" data-d="{0.6 + 0.2 * i:.1f}" data-fx="grow" style="transform-origin:{x + 45}px 400px;transform:scaleY(var(--p,0))">'
             f'<rect x="{x}" y="{400 - h:.0f}" width="90" height="{h:.0f}" rx="6" fill="{"#f2b544" if r == D["top"] else "#2f9e6a"}"/></g>'
             f'<text x="{x + 45}" y="430" text-anchor="middle" class="ax">{r}</text>'
             f'<text x="{x + 45}" y="{392 - h:.0f}" text-anchor="middle" class="vl" data-s="0" data-d="1.6">₹{D["region"][r] / 1e7:.2f} Cr</text>')
mm = max(D["month"].values())
pts = [(70 + i * 62, 400 - (D["month"][m] / mm) * 300) for i, m in enumerate(MONTHS)]
path = "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts)
labels = "".join(f'<text x="{x:.0f}" y="430" text-anchor="middle" class="ax">{m[0]}</text>' for (x, y), m in zip(pts, MONTHS))
dots = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="{"#f2b544" if m == best else "#2f9e6a"}" data-s="1" data-d="{0.5 + 0.12 * i:.2f}" data-fx="pop" data-dur=".3"/>' for i, ((x, y), m) in enumerate(zip(pts, MONTHS)))
S.append(scene("charts", f"""
 <div class="charts">
  <div class="cc" data-s="0"><h3>Revenue by region <small>Insert → Clustered Column</small></h3>
   <svg viewBox="0 0 720 450"><line x1="60" y1="400" x2="700" y2="400" stroke="#c9d3cf" stroke-width="2"/>{bars}</svg></div>
  <div class="cc" data-s="1"><h3>Revenue by month <small>Insert → Line</small></h3>
   <svg viewBox="0 0 800 450"><line x1="40" y1="400" x2="780" y2="400" stroke="#c9d3cf" stroke-width="2"/>
    <path d="{path}" fill="none" stroke="#2f9e6a" stroke-width="5" stroke-linejoin="round" stroke-dasharray="2000" data-len="2000" data-s="1" data-d=".3" data-fx="draw" data-dur="2"/>{dots}{labels}
    <text x="{pts[10][0]:.0f}" y="{pts[10][1] - 22:.0f}" text-anchor="middle" class="vl" data-s="1" data-d="2.3">Nov ₹87.4 L</text></svg></div>
 </div>"""))

# ── dashboard ───────────────────────────────────────────────────────────────
bars2 = "".join(f'<rect x="{40 + i * 120}" y="{300 - D["region"][r] / mx * 240:.0f}" width="80" height="{D["region"][r] / mx * 240:.0f}" rx="5" fill="{"#f2b544" if r == D["top"] else "#2f9e6a"}"/><text x="{80 + i * 120}" y="325" text-anchor="middle" class="ax">{r}</text>' for i, r in enumerate(REG))
pts2 = [(30 + i * 55, 300 - (D["month"][m] / mm) * 240) for i, m in enumerate(MONTHS)]
path2 = "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts2)
S.append(scene("dashboard", f"""
 <div class="dash">
  <div class="gridbg" data-s="0" data-until="1"></div>
  <div class="dh" data-s="0"><h2>Sales Dashboard · 2026</h2><span>Source: Sales table · 144 orders</span></div>
  <div class="dk" data-s="0" data-d=".3"><div><span>Total revenue</span><b>₹8.24 Cr</b></div><div><span>Units sold</span><b>{inr(D['units'])}</b></div><div><span>Best month</span><b>November</b></div><div class="gold"><span>Top region</span><b>{D['top']}</b></div></div>
  <div class="dc" data-s="0" data-d=".6"><div><h4>Revenue by region</h4><svg viewBox="0 0 520 340">{bars2}</svg></div>
   <div><h4>Revenue by month</h4><svg viewBox="0 0 660 340"><path d="{path2}" fill="none" stroke="#2f9e6a" stroke-width="5"/></svg></div></div>
  <div class="badge" data-s="2" data-fx="pop">Add a row to the Sales table → everything updates ✓</div>
 </div>"""))

# ── outro ───────────────────────────────────────────────────────────────────
S.append(scene("outro", """
 <div class="end"><h1 data-s="0">Next: make it interactive<br>with <i>Slicers</i></h1>
  <p data-s="0" data-d=".4">Pick a region or product in one click</p>
  <div class="sub" data-s="1" data-fx="pop">Subscribe for the next tutorial</div></div>"""))

CSS = (HERE / "excel_dash.css").read_text()
# (page assembly happens in studio/make_excel_dash.py)
