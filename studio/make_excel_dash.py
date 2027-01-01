#!/usr/bin/env python3
"""Builds templates/pfa_excel_dash.html, "Excel Sales Dashboard with Python", version 2: one real film of a Windows screen (studio/film/pfa_excel_dash), VS Code on the left, LibreOffice with the real .xlsx on the right.
Look of its own: the green ledger, two columns of numbers side by side (left = text, right = number), and the formula that is read aloud piece by piece."""
import re as re_
from pathlib import Path

VID, NAMES = "pfa_excel_dash", ["Rows", "Revenue", "Regions", "Totals", "Repair", "Chart", "Look"]
exec((Path(__file__).resolve().parent / "film_page.py").read_text(encoding="utf-8"))
KIT = HERE.parent / "projects/excel-sales-dashboard/build_it"
FINAL = (KIT / "steps/step7_look.py").read_text(encoding="utf-8").rstrip("\n").split("\n")
assert sum(1 for x in FINAL if x.strip()) == 30 and len(FINAL) == 33
CODE, TERM, XL, RED2 = [0, 62, 1030], [0, 752, 1030], [1043, 130, 866], "#ff8f8f"

left = lambda sid, keys, a="", more="", h=820: F.show(sid, 0, 0, 1240, h, sorted(keys, key=lambda k: k[0]), a, more)                    # the code; the small map has its place below
tall = lambda sid, keys, a="", more="": left(sid, keys, a, more, h=1010)
xl = lambda sid, keys, a="", more="": F.show(sid, 0, 0, 1240, 1010, keys, a, "z-index:7;" + more)                    # the sheet, large
mini = lambda sid, keys, a="": F.show(sid, 1272, 24, 616, 500, keys, a, "border:5px solid #2c4570;box-sizing:border-box;border-radius:20px;")      # the sheet beside the code
n1 = lambda y, t, s, w=None, u=None, c=YEL, size=38, d=None: note(y, t, pop(s, w, u, d), c, x=1272, w=616, size=size)
office = lambda a: f'<div class="office" {a}>LibreOffice, free. The same .xlsx opens in Excel</div>'


def colour(x):
    """One line of Python in the colours of VS Code."""
    out = []
    for t in re_.findall(r'f?"[^"]*"|\w+|\s+|.', x):
        c = "pS" if t.endswith('"') and len(t) > 1 else "pK" if t in ("import", "from", "for", "in", "if") else "pN" if t.isdigit() else ""
        out.append(f'<i class="{c}">{html.escape(t, quote=False)}</i>' if c else html.escape(t, quote=False))
    return "".join(out)


def listing(name, a, first=0, last=99, more=""):
    """The code of a step, lines first to last, with their real numbers."""
    lines = list(enumerate((KIT / f"steps/step{name}.py").read_text(encoding="utf-8").rstrip("\n").split("\n"), 1))[max(0, first - 1):last]
    return f'<div class="whole py{" small" if len(lines) > 22 else ""}" style="z-index:11;{more}" {a}><div class="ln">{"".join(f"{i}<br>" for i, _ in lines)}</div><div>{"".join(f"<div>{colour(x) or '&nbsp;'}</div>" for _, x in lines)}</div></div>'


typing = lambda sid, name, line, first=0, last=99, more="": listing(name, g(line, d=round(LEN[sid, line] - .3, 2)), first, last, more)       # while the viewer types, the code of the step is on the screen

# ---- the complete flow
FL = flow_.Flow(SAY, {"csv": (190, 300, "🧾", "sales.csv", "144 sales", "#7ee7ff"), "py": (190, 680, "🐍", "Your Python", "30 lines", YEL), "sales": (680, 300, "📋", "Sheet Sales", "D × E", GRN), "sums": (1150, 300, "🧮", "Totals", "SUM, SUMIFS", GRN), "chart": (1150, 680, "📊", "Chart", "looks at cells", "#ffb35c"),
    "you": (1690, 490, "👀", "You", "one look", "#7d93b5"), "check": (680, 680, "🔎", "check_me.py", "counts again", RED)},
    {"r": ("csv", "py", 0), "w": ("py", "sales", 0), "s": ("sales", "sums", 0), "c": ("sums", "chart", 0), "y": ("sums", "you", 0), "z": ("chart", "you", 0), "k": ("py", "check", 0), "e": ("you", "sales", 620)}, size=(300, 180))

# ---- the opening: one number is changed in the finished dashboard
S.append(scene("hook", F.show("hook", 0, 0, 1920, 1010, piece("hook", 0, at("a: cell") + 1, at("a: changed") + .8, [1043, 165, 866], share=(0, .42)) + piece("hook", 0, at("a: moved") - .9, at("a: moved") + 2, [1043, 165, 866], share=(.42, .95)) + hold(1, at("a: seen") + 2, [1043, 165, 866]), g(0, d=0, until=2)) +
    f'<div class="band" {pop(1, "पाइथन", 2)}>Made by Python. <b>You type the 30 lines</b></div>' +
    F.show("hook", 0, 0, 1920, 1010, hold(2, at("4: seen") + 3, [1043, 165, 480]), g(2, d=0)) + f'<div class="band" style="border-color:{RED}" {pop(2, "ज़ीरो")}>4,134 things were sold. <b style="color:{RED2}">The sheet says 0</b></div>').replace(bar(0), '<div class="way"></div>'))
S.append(INTRO)

# ---- why Python
job = lambda y, ic, t, a: f'<div class="job" style="top:{y}px" {a}><span>{ic}</span>{t}</div>'
S.append(scene("plan", ch("EVERY MONTH", "The same work again?") + job(260, "📥", "paste the data", pop(0, "डेटा")) + job(420, "↕️", "drag the formula", pop(0, "फ़ॉर्मूला")) + job(580, "📊", "draw the chart", pop(0, "चार्ट")) + f'<div class="learn" {pop(0, "एक बार")}><em>🐍</em>Python learns it once</div>' +
    f'<div class="duo" {g(1, d=0)}><div {pop(1, d=.1)}><em>🐍</em><h3>Python</h3><p>writes the formulas</p><code>=D2*E2</code></div><div style="border-color:{GRN}" {pop(1, "फ़ॉर्मूले")}><em>📗</em><h3>Excel</h3><p>does the sums</p><code>2,35,200</code></div><b {pop(1, "ज़िंदा")}>So the file stays alive</b></div>'))

# ---- get ready
need = lambda y, ic, t, p, a: f'<div class="need" style="top:{y}px;z-index:11" {a}><span>{ic}</span><div>{t}<small>{p}</small></div></div>'
S.append(scene("ready", need(90, "📝", "VS Code and Python", "free. Python setup: tick “Add python.exe to PATH”", pop(0, "वी-एस", 1)) + need(330, "📗", "Microsoft Excel, or Excel for the web", "on the web: upload the file to OneDrive first", pop(0, "एक्सेल", 1)) + need(570, "📄", "No Excel? LibreOffice, free", "libreoffice.org. We use it in this film, the file is a normal .xlsx", pop(0, "लिब्रे", 1)) +
    need(60, "📦", "The small ZIP", "link in the description, then Extract All", pop(1, "ज़िप")) + need(280, "⚙️", "Double-click start_here.bat", "it installs openpyxl. Mac, Linux: sh start_here.sh", pop(1, "स्टार्ट")) + need(500, "📂", "VS Code: File › Open Folder", "choose build_it", pop(1, "बिल्ड इट")) + need(720, "✨", "New File: my_dashboard.py", "empty, you fill it", pop(1, "नई फ़ाइल"))))

# ---- step 1
S.append(scene("one", left("one", piece("one", 0, at("1: typing") - .3, at("1: typing") + 9, CODE) + piece("one", 1, at("1: typing") + 9, at("1: typed"), CODE)) + tall("one", piece("one", 2, at("1: run") - 1.5, at("1: run") + .6, TERM, share=(0, .2)), g(2, d=0, until=3), "z-index:6;") +
    xl("one", piece("one", 2, at("1: seen") - 1, at("1: seen") + 4, XL, share=(.3, .95)), g(2, w="डैशबोर्ड", until=3)) +
    n1(60, "a new Excel file", 0, "वर्कबुक", 1, CYA) + n1(190, f"one sheet, its name: {mono('Sales')}", 0, "शीट", 1) + n1(60, f"{mono('csv.reader')} reads every line", 1, "रीडर", 2, CYA) + n1(220, f"{mono('ws.append')} puts it below the last row", 1, "अपेंड", 2) + n1(390, f"{mono('wb.save')} makes the file", 1, "सेव", 2, GRN) +
    n1(60, "Terminal › New Terminal", 2, None, 3, CYA, 40, .1) + n1(170, mono("python my_dashboard.py"), 2, "चलाइए", 3, YEL, 40) + n1(290, "Then double-click<br>dashboard.xlsx", 2, "डबल", 3, YEL, 44) + n1(480, "144 sales in Excel!", 2, "चवालीस", 3, GRN, 52) + office(pop(2, "पल", 3)) +
    f'<div class="shut" {pop(3, d=.1)}><b>1</b>Close dashboard.xlsx<br><b>2</b>Start the program<br><b>3</b>Open it again</div>' + typing("one", "1_raw_rows", 3, more="width:1920px!important;") + pause("Pause and type", "z-index:13"), 1))

S.append(scene("flow", FL.map("flow", [(0, "सी-एस-वी", ["csv"], []), (0, "पाइथन", ["py"], ["r"]), (0, "दो शीट", ["sales"], ["w"]), (1, "फ़ॉर्मूले", ["sums"], ["s"]), (1, "चार्ट", ["chart"], ["c"]), (1, "स्क्रीन", ["you"], ["y", "z"]), (1, "आता", ["check"], ["k", "e"])]), 1))

# ---- step 2
S.append(scene("two", FL.here("py", "sales") + left("two", piece("two", 0, at("2: typing"), at("2: typed"), CODE, share=(0, .6))) +
    f'<div class="nn" {pop(0, "डी-टू", 1)}><p><u>n = 2</u>=D<b>2</b>*E<b>2</b></p><p {pop(0, "डी-थ्री", 1)}><u>n = 3</u>=D<b>3</b>*E<b>3</b></p><p {pop(0, "आगे", 1)}><u>n = 145</u>=D<b>145</b>*E<b>145</b></p></div>' + n1(60, f"{mono('n')} is the number of the row", 0, "नंबर", 1, CYA) + n1(580, "line 9 changes,<br>line 10 is new", 0, "आगे", 1, GRN, 46) +
    xl("two", piece("two", 1, at("2: seen") - .5, at("2: formula") + 2, XL, share=(0, .5)), g(1, d=0)) + n1(80, "Above: the formula<br>" + mono("=D2*E2"), 1, "ऊपर", None, YEL, 46) + n1(270, "In the cell: its result", 1, "नंबर", None, CYA, 46) + n1(420, "144 formulas<br>from one line", 1, "चवालीस", None, GRN, 54) + typing("two", "2_revenue", 1) + pause("Pause and type", "z-index:13"), 2))

# ---- step 3: the formula, read aloud
S.append(scene("three", FL.here("sales", "sums") + left("three", piece("three", 0, at("3: typing"), at("3: typed"), CODE)) + n1(60, f"new sheet: {mono('Dashboard')}", 0, "शीट", 1, CYA) + n1(190, "four regions", 0, "चार", 1) + n1(300, f"{mono('SUMIFS')} beside each", 0, "सम-इफ़्स", 1, GRN) +
    f'<div class="read" {g(1, d=0, until=2)}><pre>=SUMIFS(<b {g(1, w="पैसा")}>Sales!F:F</b>, <i {g(1, w="लाइनों")}>Sales!B:B</i>, <u {g(1, w="बग़ल")}>A5</u>)</pre><div style="left:90px;border-color:{YEL}" {pop(1, "पैसा")}>add the money<small>column F, Revenue</small></div><div style="left:680px;border-color:{CYA}" {pop(1, "लाइनों")}>where the region<small>column B</small></div><div style="left:1270px;border-color:{GRN}" {pop(1, "बग़ल")}>is the name beside it<small>A5, North</small></div></div>' +
    xl("three", piece("three", 2, at("3: seen"), at("3: formula") + 2, XL, share=(0, .8)), g(2, d=0)) + n1(80, "North: ₹2,34,98,200", 2, "नॉर्थ", None, GRN, 48) + n1(200, "No commas yet.<br>The look comes at the end", 2, "करोड़", None, CYA, 42) + typing("three", "3_regions", 2) + pause("Pause and type", "z-index:13"), 3))

# ---- step 4 and the mistake
S.append(scene("four", FL.here("sums") + left("four", piece("four", 0, at("4: typing"), at("4: typed"), CODE)) + n1(60, f"column F: the money<br>{mono('=SUM(Sales!F:F)')}", 0, "बिक्री", 1, YEL) + n1(240, f"column D: the units<br>{mono('=SUM(Sales!D:D)')}", 0, "चीज़ें", 1, CYA) +
    xl("four", piece("four", 1, at("4: seen"), at("4: seen") + 4, XL), g(1, d=0)) + n1(80, "₹8,23,70,600 ✓", 1, "सही", None, GRN, 54) + n1(220, "Units sold: 0", 1, "ज़ीरो", None, RED, 66) + typing("four", "4_totals", 1, 8) + pause("Pause and type", "z-index:13"), 4))
col = lambda side, c, t, rows: f'<div class="col {side}" style="border-color:{c}"><small>{t}</small>{"".join(f"<p>{r}</p>" for r in rows)}</div>'
S.append(scene("zero", xl("zero", piece("zero", 0, at("4: text"), at("4: text") + 5, XL), g(0, d=0, until=1)) + n1(80, "Money ✓", 0, "पैसा", 1, GRN, 50) + n1(200, "Units 0", 0, "गिनती", 1, RED, 50) + n1(380, "Look at column D", 0, "कॉलम", 1, YEL, 56) +
    f'<div class="cols" {g(1, d=0, until=2)}>' + col("l", RED, "What we have", ["24", "12", "34"]) + col("r", GRN, "What a number looks like", ["24", "12", "34"]) + f'<div class="verdict" {pop(1, "शब्द")}>On the left side: <b>text</b>, not a number</div><div class="verdict" style="top:830px;border-color:{CYA}" {pop(1, "टेक्स्ट ही")}>A CSV file holds only text</div></div>' +
    f'<div class="two2" {g(2, d=0)}><div style="border-color:{GRN}" {pop(2, d=.1)}><pre>=D2*E2</pre><h3>2,35,200</h3><p>× takes text as a number</p></div><div style="border-color:{RED}" {pop(2, "सम")}><pre>=SUM(D2:D145)</pre><h3>0</h3><p>SUM leaves text cells out</p></div><b {pop(2, "एरर")}>No error message. Just a wrong answer</b></div>', 4))

# ---- step 5
S.append(scene("five", FL.here("py", "sales") + left("five", piece("five", 0, at("5: typing"), at("5: typed"), CODE, share=(0, .7))) + n1(60, f"{mono('if n > 1')}<br>not the headings", 0, "हेडिंग", 1, CYA) + n1(230, f"{mono('row[3:]')}<br>units and price", 0, "यूनिट्स", 1) + n1(400, f"{mono('int')} makes numbers", 0, "इन्ट", 1, GRN) +
    xl("five", piece("five", 1, at("5: seen"), at("5: seen") + 3, XL, share=(0, .45)) + piece("five", 1, at("5: numbers"), at("5: numbers") + 3, None, "दाईं", share=(0, .9)), g(1, d=0)) + n1(80, "4,134 ✓", 1, "चौंतीस", None, GRN, 70) + n1(250, "Numbers stand on the right", 1, "दाईं", None, YEL, 46) + n1(420, "From line 13<br>the rest stays", 1, "पहचान", None, CYA, 46) + typing("five", "5_repaired", 1, 1, 14) + pause("Pause and type", "z-index:13"), 5))

# ---- step 6
S.append(scene("six", FL.here("sums", "chart") + left("six", piece("six", 0, at("6: typing"), at("6: typed"), CODE)) + n1(40, f"new line 3:<br>{mono('from openpyxl.chart')}<br>{mono('import BarChart, Reference')}", 0, "इम्पोर्ट", 1, RED, 34) + n1(250, "numbers: B5 to B8", 0, "नंबर", 1) + n1(370, "names: A5 to A8", 0, "नाम", 1, CYA) + n1(490, "place: D1", 0, "जगह", 1, GRN) +
    xl("six", piece("six", 1, at("6: seen") - .5, at("6: seen") + 5, XL), g(1, d=0)) + n1(80, "Your chart!", 1, "आ गया", None, GRN, 62) + n1(230, "It holds no numbers.<br>It looks at the cells", 1, "सेल", None, YEL, 46) + typing("six", "6_chart", 1) + pause("Pause and type", "z-index:13"), 6))

# ---- step 7
S.append(scene("seven", FL.here("py") + left("seven", piece("seven", 0, at("7: typing"), at("7: typed"), CODE)) + mini("seven", hold(0, at("6: seen") + 2, XL), g(0, d=0, until=1)) + n1(560, f"line 4<br>{mono('from look import dress')}", 0, "इम्पोर्ट", 1) + n1(740, f"before the save<br>{mono('dress(wb)')}", 0, "सेव", 1, CYA) +
    xl("seven", piece("seven", 1, at("7: seen") - .8, at("7: seen") + 5, XL), g(1, d=0, until=2)) + n1(80, "Colours, ₹, large numbers", 1, "रंग", 2, YEL, 46) + n1(260, "Not one formula changed", 1, "फ़ॉर्मूला", 2, GRN, 46) + office(pop(1, "निशान", 2)) +
    listing("7_look", g(2, d=0)) + note(60, "30 lines,<br>3 empty ones", pop(2, "तीस"), YEL, x=1330, w=550, size=50) + pause("Pause and compare", "z-index:13"), 7))

# ---- when it does not work
bug = lambda i, err, fix, a: f'<div class="bug" style="top:{235 + i * 146}px" {a}><b>{i + 1}</b><code>{err}</code><p>{fix}</p></div>'
S.append(scene("help", ch("IF IT DOES NOT WORK", "Five problems, five repairs") + bug(0, "PermissionError", "dashboard.xlsx is still open. <u>Close it</u>, then start again", pop(0, d=.3)) + bug(1, "No such file: data/sales.csv", "Open the folder <u>build_it</u>, not one file", pop(0, d=.9)) + bug(2, "IndentationError", "<u>4 spaces</u> inside for, <u>8</u> inside if", pop(0, d=1.5)) +
    bug(3, "No module named openpyxl", "Double-click <u>start_here.bat</u> again", pop(0, d=2.1)) + bug(4, "#####", "The column is too narrow. Make it <u>wider</u>", pop(0, d=2.7)) + pause("Pause, take a screenshot", "bottom:auto;right:60px;top:26px"), 7))

# ---- the check
S.append(scene("check", FL.here("check") + tall("check", piece("check", 0, at("c: run") - 1, at("c: result") + .5, [0, 60, 1040]) + hold(1, at("c: result") + 3, None)) + n1(80, mono("python check_me.py"), 0, "चेक", None, YEL, 46) +
    n1(210, "+ 2 new sales in the data", 1, "दो नई", None, CYA, 44) + n1(330, "every formula counted again", 1, "दोबारा", None, CYA, 44) + n1(500, "6 of 7: it is right", 1, "छह", None, GRN, 56), 7))

# ---- one sale travels: the real numbers of the film
S.append(scene("run", FL.run("run", [(0, "सी-एस-वी", "r", "24 printers", ""), (0, "पाइथन", "w", "writes the sheet", "D2 = 24"), (0, "चौबीस सौ", "e", "24 → 2400", "D2 = 2400"), (1, "नया", "s", "₹2,35,20,000", "East ₹3,94,90,500"), (2, "टोटल", "c", "East is new", "the bar grows"), (2, "आगे", "z", "the new chart", "East is first")], head="The run from the film", zoom=1) +
    F.show("run", 1375, 655, 510, 345, piece("run", 0, at("a: cell"), at("a: changed") + 1, [1043, 140, 866], share=(.6, 1)) + piece("run", 1, at("a: changed") + 1, at("a: changed") + 2, None) + piece("run", 2, at("a: moved") - .8, at("a: moved") + 3, [1043, 140, 866]), "", "z-index:9;border:5px solid #58c17c;box-sizing:border-box;border-radius:22px;"), 7))

# ---- your own data
S.append(scene("own", f'<div class="csv"><small>data/sales.csv, your list</small><pre>Date,Region,Product,Units,Price\n<b {g(0, w="अपनी")}>2026-12-01,Counter 1,Rice 5 kg,3,410\n2026-12-01,Counter 2,Oil 1 l,6,165</b></pre></div>' +
    f'<div class="csv" style="top:520px;border-color:{YEL}" {pop(1, d=.1)}><small>my_dashboard.py</small><pre>regions = ["<b {g(1, w="अपने")}>Counter 1</b>", "<b>Counter 2</b>", "<b>Counter 3</b>"]</pre></div><div class="verdict" style="top:800px" {pop(1, "काउंटर")}>3 names? Then the chart needs A5:A7 and B5:B7</div>', 7))

card = lambda i, ic, t, p, a: f'<div class="sc" style="top:{270 + i * 210}px" {a}><em>{ic}</em><div><h3>{t}</h3><p>→ {p}</p></div></div>'
S.append(scene("limits", ch("GOOD TO KNOW", "Three small rules") + card(0, "♻️", "Every start writes a new dashboard.xlsx", "the old one is gone. New sales belong in sales.csv", pop(0, "ऊपर")) + card(1, "💾", "Changed something by hand?", "save it under another name", pop(0, "दूसरे")) + card(2, "🔒", "Real customer data", "never into an AI chat", pop(0, "ग्राहकों")), 7))

S.append(scene("challenge", tall("challenge", hold(0, at("c: result") + 3, [0, 60, 1040])) + n1(60, "Sales of every product", 0, "प्रोडक्ट", 1, YEL, 46) + n1(220, "Laptop, Printer, Tablet", 0, "लैपटॉप", 1, CYA, 44) + n1(340, "Product: column C", 0, "सी कॉलम", 1, GRN, 44) +
    f'<div class="code7" {pop(1, d=.1)}><small>Before the chart, from row 11:</small><pre>products = [<i>?</i>]\nfor n, product in <i>?</i>\n    board[<i>?</i>] = product\n    board[<i>?</i>] = <i>?</i></pre><b>7 of 7?</b></div>' + pause("Your turn", "z-index:13;bottom:90px"), 7))

S.append(scene("outro", f'<div class="end1" {pop(0, u=1)}>Excel <b style="color:{GRN}">+</b> Python<small>The person everybody in the office looks for</small></div>' +
    f'<div class="road" {pop(1)}><div class="stn ok"><b>📊</b><h3>Your dashboard</h3><p>30 lines, alive</p></div><svg width="150" height="60" viewBox="0 0 150 60"><path d="M6 30H132M108 8L134 30L108 52" stroke="{YEL}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="stn"><b>🎧</b><h3>Support desk</h3><p>AI drafts, you approve</p></div></div>', 7))

finish(f"""
.office{{position:absolute;left:40px;bottom:96px;z-index:12;background:#10203af5;border:4px solid {GRN};border-radius:99px;padding:12px 34px;font:700 36px Inter}}
.band{{position:absolute;left:160px;right:160px;bottom:70px;z-index:12;background:#10203af8;border:6px solid {YEL};border-radius:30px;padding:24px;text-align:center;font:700 54px/1.3 Inter}}.band b{{color:{YEL}}}
.job{{position:absolute;left:120px;width:800px;height:130px;box-sizing:border-box;border:5px solid #2c4570;border-radius:28px;background:#142746;display:flex;align-items:center;gap:34px;padding:0 40px;font:800 54px Inter}}.job span{{font-size:70px}}
.learn{{position:absolute;left:1040px;top:260px;width:760px;height:450px;box-sizing:border-box;border:7px solid {YEL};border-radius:36px;background:#142746;text-align:center;font:800 60px Inter;padding-top:40px}}.learn em{{display:block;font:normal 210px Inter;line-height:1.15}}
.duo{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10}}.duo>div{{position:absolute;top:80px;width:760px;height:620px;box-sizing:border-box;border:7px solid {YEL};border-radius:40px;background:#142746;text-align:center;padding-top:20px;left:140px}}.duo>div+div{{left:1020px}}.duo em{{font:normal 150px Inter;line-height:1.2}}.duo h3{{font:800 72px Inter}}.duo p{{font:600 50px Inter;color:#dbe6f5;margin:10px 0 24px}}.duo code{{font:700 64px JB;color:{YEL};font-variant-ligatures:none}}.duo>b{{position:absolute;left:0;right:0;top:760px;text-align:center;font:800 72px Inter;color:{GRN}}}
.whole.py{{width:1262px!important;font-size:32px!important;line-height:43px!important;padding:36px 50px!important}}.whole.py.small{{font-size:27px!important;line-height:29px!important;padding:22px 50px!important}}.whole.py i{{font-style:normal}}.pS{{color:#ce9178}}.pK{{color:#c586c0}}.pN{{color:#b5cea8}}
.shut{{position:absolute;left:200px;top:180px;width:1520px;box-sizing:border-box;background:#142746;border:6px solid {YEL};border-radius:36px;padding:40px 70px;font:800 74px/1.9 Inter;z-index:10}}.shut b{{display:inline-grid;place-items:center;width:100px;height:100px;border-radius:50%;background:{YEL};color:{INK};margin-right:40px;line-height:1}}
.nn{{position:absolute;left:1272px;top:190px;width:616px;box-sizing:border-box;background:#0d1a2e;border:5px solid {YEL};border-radius:26px;padding:16px 30px;z-index:8}}.nn p{{font:700 46px/2 JB;font-variant-ligatures:none;white-space:nowrap}}.nn u{{text-decoration:none;color:#b7c7de;font:600 36px Inter;display:inline-block;width:180px}}.nn b{{color:{YEL}}}
.read{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10}}.read pre{{position:absolute;left:90px;right:90px;top:150px;text-align:center;background:#181818;border-radius:30px;padding:50px 0;font:700 72px JB;font-variant-ligatures:none}}.read pre b{{color:{YEL}}}.read pre i{{color:{CYA};font-style:normal}}.read pre u{{color:{GRN};text-decoration:none}}.read div{{position:absolute;top:470px;width:560px;height:280px;box-sizing:border-box;border:6px solid;border-radius:32px;background:#142746;text-align:center;font:800 56px/1.2 Inter;padding:50px 20px}}.read small{{display:block;font:600 42px Inter;color:#dbe6f5;margin-top:20px}}
.cols{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10}}.col{{position:absolute;top:50px;width:760px;height:560px;left:140px;box-sizing:border-box;border:7px solid;border-radius:30px;background:#fff;color:#17231f;overflow:hidden}}.col.r{{left:1020px;text-align:right}}.col small{{display:block;text-align:center;background:#142746;color:#fff;font:700 46px Inter;padding:18px}}.col p{{font:600 110px/1.35 Calibri,Carlito,Inter;border-bottom:3px solid #cfd6d1;padding:0 24px}}
.verdict{{position:absolute;left:260px;right:260px;top:680px;border:5px solid {YEL};border-radius:28px;background:#142746;text-align:center;font:700 54px Inter;padding:22px;z-index:11}}.verdict b{{color:{YEL}}}
.two2{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10}}.two2>div{{position:absolute;left:110px;top:90px;width:810px;height:600px;box-sizing:border-box;border:7px solid;border-radius:36px;background:#142746;text-align:center;padding-top:50px}}.two2>div+div{{left:1000px}}.two2 pre{{font:700 52px JB;color:#ce9178;font-variant-ligatures:none}}.two2 h3{{font:900 160px/1.6 'Inter Display',Inter}}.two2 p{{font:700 50px Inter;color:#dbe6f5}}.two2>b{{position:absolute;left:0;right:0;top:770px;text-align:center;font:800 64px Inter;color:{YEL}}}
.csv{{position:absolute;left:120px;right:120px;top:70px;background:#0d1a2e;border:5px solid #2c4570;border-radius:30px;padding:30px 50px}}.csv small{{font:700 42px Inter;color:#b7c7de}}.csv pre{{font:600 52px/1.5 JB;margin-top:14px;font-variant-ligatures:none}}.csv b{{color:{YEL}}}
.code7{{position:absolute;left:1272px;top:60px;width:616px;box-sizing:border-box;background:#0d1a2e;border:5px solid {YEL};border-radius:26px;padding:24px 30px;z-index:7}}.code7 small{{display:block;font:700 36px/1.4 Inter;color:#dbe6f5}}.code7 pre{{font:600 32px/1.7 JB;margin:16px 0;font-variant-ligatures:none}}.code7 i{{color:{YEL};font-style:normal}}.code7 b{{display:block;font:900 70px Inter;color:{YEL};margin-top:20px}}
.sc{{position:absolute;left:120px;width:1680px;height:180px;box-sizing:border-box;background:#142746;border:4px solid #2c4570;border-radius:26px;display:flex;align-items:center;gap:36px;padding:0 40px}}.sc em{{font:normal 84px Inter}}.sc h3{{font:800 52px Inter}}.sc p{{font:600 44px Inter;color:#b7c7de}}
.note{{z-index:8}}""")
