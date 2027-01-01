#!/usr/bin/env python3
"""Builds templates/pfa_xlookup.html, "XLOOKUP vs VLOOKUP vs INDEX MATCH, and your own doctor in Python", version 2: one real film of a Windows screen (studio/film/pfa_xlookup), first LibreOffice with the real .xlsx, then VS Code.
Look of its own: the sheet over the whole width, the explanation in the empty rows below the bill."""
import re as re_
from pathlib import Path

VID, NAMES = "pfa_xlookup", ["VLOOKUP", "FALSE", "INDEX", "XLOOKUP", "Column", "Doctor", "Warning"]
exec((Path(__file__).resolve().parent / "film_page.py").read_text(encoding="utf-8"))
KIT = HERE.parent / "projects/lookup-doctor/build_it"
FINAL = (KIT / "steps/step6b_warn.py").read_text(encoding="utf-8").rstrip("\n").split("\n")
assert sum(1 for x in FINAL if x.strip()) == 13
ALL, C, D, E = [0, 165, 1815], [0, 165, 1300], [560, 165, 1300], [600, 165, 1300]          # parts of the screen: the whole bill, and close to the column
CODE, TERM, OUT, RED2 = [0, 60, 1240], [0, 960, 1240], [0, 50, 1215], "#ff8f8f"

sheet = lambda sid, keys, a="", more="": F.show(sid, 0, 0, 1920, 900, keys, a, more)
left = lambda sid, keys, a="", more="", h=820: F.show(sid, 0, 0, 1240, h, keys, a, more)
low = lambda x, t, s, w=None, u=None, c=YEL, size=42, y=730, wide=590: note(y, t, pop(s, w, u), c, x=x, w=wide, size=size)          # in the empty rows below the bill
n1 = lambda y, t, s, w=None, u=None, c=YEL, size=38, d=None: note(y, t, pop(s, w, u, d), c, x=1272, w=616, size=size)
office = lambda a: f'<div class="office" {a}>LibreOffice, free. The same .xlsx opens in Excel</div>'
typed = lambda cell, f, s, w=None, more="Then mark row 2 to 6, and press Ctrl + D": f'<div class="typed" {pop(s, w)}><small>{cell}</small><code>{html.escape(f)}</code><p>{more}</p></div>'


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
FL = flow_.Flow(SAY, {"bill": (190, 490, "🧾", "Bill", "code and quantity", "#7ee7ff"), "xl": (690, 160, "🎯", "XLOOKUP", "holds the column", GRN), "im": (690, 490, "👥", "INDEX-MATCH", "holds the column", GRN), "vl": (690, 820, "🔢", "VLOOKUP", "counts columns", RED),
    "prices": (1210, 330, "📋", "Sheet Prices", "12 things", YEL), "sum": (1700, 330, "💰", "Total", "price × quantity", "#ffb35c"), "doc": (1210, 820, "🩺", "my_doctor.py", "13 lines, reads files", "#7d93b5")},
    {"a1": ("bill", "vl", 0), "a2": ("bill", "im", 0), "a3": ("bill", "xl", 0), "p1": ("vl", "prices", 0), "p2": ("im", "prices", 0), "p3": ("xl", "prices", 0), "t": ("prices", "sum", 0), "k": ("vl", "doc", 0)}, size=(300, 180))

# ---- the opening: one new column
S.append(scene("hook", sheet("hook", piece("hook", 0, at("a: bills"), at("a: bills") + 2, ALL) + piece("hook", 1, at("a: column") - 1, at("a: new") + 1.5, ALL, share=(0, .38)) + piece("hook", 1, at("a: bills", 1) - 1, at("a: bills", 1) + 2.5, ALL, "और देखिए", share=(0, .4))) +
    low(40, "₹1,567", 0, "तीनों", 1, GRN, 76) + low(660, "₹1,567", 0, "तीनों", 1, GRN, 76) + low(1280, "₹1,567", 0, "तीनों", 1, GRN, 76) + f'<div class="band" style="border-color:{RED};bottom:100px" {pop(1, "दो सौ", 2)}>₹1,325 and not 1,567. <b style="color:{RED2}">No error message</b></div>' +
    F.show("hook", 0, 0, 1920, 1010, piece("hook", 2, at("7: seen"), at("7: seen") + 5, [0, 60, 1500]), g(2, d=0), "z-index:9") + f'<div class="band" style="bottom:100px" {pop(2, "तेरह")}>13 lines of Python <b>find them in every file</b></div>').replace(bar(0), '<div class="way"></div>'))
S.append(INTRO)

# ---- get ready, and the shop
need = lambda y, ic, t, p, a: f'<div class="need" style="top:{y}px;z-index:11" {a}><span>{ic}</span><div>{t}<small>{p}</small></div></div>'
S.append(scene("ready", need(90, "📦", "The small ZIP", "link in the description, then Extract All", pop(0, "ज़िप", 1)) + need(330, "⚙️", "Double-click start_here.bat", "needs Python: tick “Add python.exe to PATH”. Mac, Linux: sh start_here.sh", pop(0, "स्टार्ट", 1)) + need(570, "📗", "Open shop.xlsx", "yellow bar in Excel? Enable Editing", pop(0, "शॉप", 1)) +
    need(90, "🆕", "Excel 2021 or newer, or Microsoft 365", "on the web: upload the file to OneDrive first", pop(1, "नया")) + need(330, "📄", "No new Excel? LibreOffice, free", "version 24.8 or newer. We use it in this film", pop(1, "लिब्रे")) + need(570, "🔧", "LibreOffice: formula syntax “Excel A1”", "Tools › Options › LibreOffice Calc › Formula. Without it: #NAME?", pop(1, "सेटिंग"))))
S.append(scene("shop", sheet("shop", piece("shop", 0, at("1: prices"), at("1: prices") + 3, [0, 140, 1900], share=(0, .45)) + hold(0, at("1: seen") + 2, ALL, "दूसरी")) + low(660, "Sheet Prices: 12 things", 0, "बारह", None, CYA, 42, 790) + low(1280, "Empty: <b style='color:#ffd43b'>you fill it</b>", 0, "लाना", None, YEL, 46, 790)))

# ---- step 1: VLOOKUP, and the first mistake
S.append(scene("one", sheet("one", piece("one", 0, at("1: typing"), at("1: typed") + .5, C, share=(.1, .95)) + piece("one", 1, at("1: result") - .6, at("1: result") + 2, ALL) + piece("one", 2, at("1: tea") - .5, at("1: tea") + 2.5, [0, 140, 1900], "भाव वाली", share=(0, .3)) + piece("one", 2, at("1: rice") - .5, at("1: rice") + 3, [0, 140, 1900], "और चार", share=(0, .35)) + hold(3, at("1: result") + 2, ALL)) + note(906, "Your Excel can show another wrong price", pop(3, "पास"), "#7d93b5", x=660, w=1210, size=38) +
    low(40, f"{mono('A2')}<br>what to find", 0, "ए-टू", 1, CYA) + low(660, f"{mono('Prices!A:E')}<br>in which table", 0, "प्राइसेज़", 1, GRN) + low(1280, f"{mono('5')}<br>the fifth column", 0, "पाँचवाँ", 1) + low(660, "Tea: ₹480?", 1, "चार सौ", 2, RED, 70) + low(40, "Tea: ₹260", 2, "दो सौ साठ", 3, GRN, 60, 850) + low(1280, "₹480 is rice!", 2, "चावल", 3, RED, 60, 850) +
    low(40, "The 4th part is missing", 3, "आख़िरी", None, RED, 44) + low(660, "Excel thinks: the list is in order", 3, "क्रम", None, YEL, 44) + low(1280, "It takes a code near it", 3, "पास", None, CYA, 44) + office(pop(1, "चाय", 2)), 1))

# ---- step 2: FALSE
S.append(scene("two", sheet("two", piece("two", 0, at("2: typing"), at("2: typed") + .5, C, share=(.05, .6)) + piece("two", 0, at("2: result") - .6, at("2: result") + 1.5, ALL, "और अब", share=(0, .3)) + piece("two", 1, at("2: marked") - 2, at("2: bill") + 1, ALL, share=(0, .9))) +
    low(660, f"{mono('FALSE')}<br>exactly this code", 0, "फ़ॉल्स", 1, GRN) + low(1280, "Tea: ₹260 ✓", 0, "दो सौ", 1, GRN, 60) + typed("C2", "=VLOOKUP(A2,Prices!A:E,5,FALSE)", 1, "नीचे") + pause("Pause and type", "z-index:13;bottom:100px"), 2))

S.append(scene("flow", FL.map("flow", [(0, "बिल से", ["bill"], []), (0, "वी-लुकअप", ["vl"], ["a1"]), (0, "इंडेक्स", ["im"], ["a2"]), (0, "और एक्स", ["xl"], ["a3"]), (0, "प्राइसेज़", ["prices"], ["p1", "p2", "p3"]), (1, "टोटल", ["sum"], ["t"]), (1, "पाइथन", ["doc"], ["k"])]), 2))

# ---- step 3: INDEX-MATCH
S.append(scene("three", FL.here("im", "prices") + sheet("three", piece("three", 0, at("3: typing"), at("3: typed") + .5, D, share=(.05, .9)) + piece("three", 1, at("3: result") - .6, at("3: bill") + 2, ALL, share=(0, .9))) +
    low(1280, f"{mono('MATCH')}: which row?", 0, "मैच बताता", 1, CYA, 44, 715) + low(660, f"{mono('0')} = exactly<br>this code", 0, "इंडेक्स उसी", 1, YEL, 44, 835) + low(1280, f"{mono('INDEX')}: the price<br>from this row", 0, "इंडेक्स उसी", 1, GRN, 44, 835) + low(1280, "No column is counted", 1, "गिनना", None, GRN, 44, 715) + typed("D2", "=INDEX(Prices!E:E,MATCH(A2,Prices!A:A,0))", 1, "सीधे") + pause("Pause and type", "z-index:13;bottom:100px"), 3))

# ---- step 4: XLOOKUP
S.append(scene("four", FL.here("xl", "prices") + sheet("four", piece("four", 0, at("4: typing"), at("4: typed") + .3, E, share=(.05, .5)) + hold(0, at("4: typed") + .8, E, "फ़ॉल्स") + piece("four", 1, at("4: bill"), at("4: bill") + 2, ALL, share=(0, .15)) + piece("four", 1, at("4: unknown"), at("4: not found") + 3, ALL, "एक ऐसा", share=(0, .6)) + hold(1, at("4: back") + .1, ALL, "पुराना")) +
    low(1280, "find, where, give back", 0, "कहाँ", 1, CYA, 44, 715) + low(1280, f"{mono('\"Not found\"')}<br>your own words", 0, "संदेश", 1, GRN, 44, 835) + low(40, "A6: type K199", 1, "एक ऐसा", None, CYA, 48, 735) + low(660, "#N/A, and no bill", 1, "एरर", None, RED, 46, 735, 500) + low(1280, "₹1,375: one is left out", 1, "टोटल", None, YEL, 40, 712) + typed("E2", '=XLOOKUP(A2,Prices!A:A,Prices!E:E,"Not found")', 1, "कंट्रोल", "After the test: Ctrl + Z. Then fill down to row 6") + pause("Pause and type", "z-index:13;bottom:100px"), 4))

# ---- step 5: the new column
S.append(scene("five", FL.here("vl", "prices") + sheet("five", piece("five", 0, at("5: column") - 2, at("5: new") + 2, [0, 140, 1900]) + piece("five", 1, at("5: bills") - 1, at("5: bills") + 3, ALL) + piece("five", 2, at("5: old formula"), at("5: old formula") + 3, ALL, share=(0, .3)) + hold(2, at("5: new") + 2, [0, 140, 1900], "अब पाँचवाँ") + hold(3, at("5: new formula") + 2, ALL)) +
    low(1280, "Right click › Insert column", 0, "नया कॉलम", 1, CYA, 40, 850) + low(40, "VLOOKUP: ₹1,325", 1, "तेरह", 2, RED, 58, 850) + low(660, "₹1,567 ✓", 1, "बाक़ी", 2, GRN, 58, 850) + low(1280, "₹1,567 ✓", 1, "बाक़ी", 2, GRN, 58, 850) +
    f'<div class="bar5" {g(2, w="देखिए क्यों", until=3)}>=VLOOKUP(A2,Prices!<b>A:F</b>,<u>5</u>,FALSE)</div>' + low(1280, "Column 5 is now<br>the buying price", 2, "ख़रीद", 3, RED, 48, 830) + f'<div class="bar5" {g(3, d=0)}>=XLOOKUP(A2,Prices!A:A,Prices!<b>F:F</b>,"Not found")</div>' + low(560, "E became F, by itself", 3, "एफ़", None, GRN, 52, 850, 800), 5))

# ---- one code travels
S.append(scene("run", FL.run("run", [(0, "के एक सौ", "a3", "K104, tea", ""), (0, "खोजता", "p3", "K104?", "row 13"), (0, "दो सौ साठ", "t", "₹260", "2 × 260 = 520 ✓"), (1, "वी-लुकअप", "a1", "K104, tea", ""), (1, "कोड मिला", "p1", "1, 2, 3, 4, 5", "the 5th column"), (1, "हाथ आया", "t", "₹215, buying price", "2 × 215 = 430 ✗"), (2, "चेतावनी", "k", "the formula", "counts columns!")], head="One code, two ways", fresh="a1"), 5))

# ---- step 6 and 7: the doctor
S.append(scene("six", FL.here("vl", "doc") + left("six", piece("six", 0, at("6n: run") - .5, at("6: typing") + 1.5, CODE) + piece("six", 1, at("6: typing") + 1.5, at("6: typed"), CODE)) + left("six", piece("six", 2, at("6: run") - .5, at("6: seen") + 2, [0, 45, 1225], share=(0, .6)), g(2, d=0), "z-index:6", 1010) +
    n1(60, "VS Code: File › Open Folder<br>" + mono("build_it"), 0, "बिल्ड", 1, CYA) + n1(260, "New File: " + mono("my_doctor.py"), 0, "नई", 1) + n1(60, "every file, every sheet,<br>every row, every cell", 1, "हर फ़ाइल", 2, CYA) + n1(260, "VLOOKUP inside?", 1, "जिस", 2) + n1(390, "print its address", 1, "पता", 2, GRN) + n1(60, "Terminal › New Terminal<br>" + mono("python my_doctor.py"), 2, None, None, YEL, 40, .1) + n1(230, "4 files", 2, "चार", None, CYA, 56) + n1(370, "23 VLOOKUPs", 2, "तेईस", None, GRN, 64) + listing("6a_find", g(2, d=round(LEN["six", 2] - .3, 2))) + pause("Pause and type", "z-index:13"), 6))
S.append(scene("seven", FL.here("doc") + left("seven", piece("seven", 0, at("7: typing"), at("7: typed"), CODE)) + left("seven", piece("seven", 1, at("7: run") - .5, at("7: seen") + 4, OUT, share=(0, .5)), g(1, d=0), "z-index:6", 1010) +
    n1(60, f"{mono('FALSE')} not in the formula?", 0, "नहीं", 1, RED) + n1(190, "then another note", 0, "नोट बदल", 1) + n1(320, "3 new lines,<br>and " + mono("note") + " in print", 0, "तीन", 1, GRN) + n1(60, "3 of 23", 1, "तीन", None, RED, 90) + n1(260, "They can show a wrong price, today", 1, "ग़लत", None, YEL, 46) + listing("6b_warn", g(1, d=round(LEN["seven", 1] - .3, 2))) + pause("Pause and type", "z-index:13"), 7))

# ---- when it does not work
bug = lambda i, err, fix, a: f'<div class="bug" style="top:{235 + i * 146}px" {a}><b>{i + 1}</b><code>{err}</code><p>{fix}</p></div>'
S.append(scene("help", ch("IF IT DOES NOT WORK", "Five problems, five repairs") + bug(0, "Formula not accepted", "Write <u>;</u> in the place of every comma", pop(0, d=.3)) + bug(1, "#NAME?", "LibreOffice: set <u>Excel A1</u>. Excel: too old, or a spelling mistake", pop(0, d=.9)) + bug(2, "#N/A", "The code is not there. A space behind it? <u>=TRIM(A2)</u>", pop(0, d=1.5)) +
    bug(3, "PermissionError", "<u>Save and close</u> shop.xlsx, then start again", pop(0, d=2.1)) + bug(4, "nothing is printed", "Open the folder <u>build_it</u> in VS Code", pop(0, d=2.7)) + pause("Pause, take a screenshot", "bottom:auto;right:60px;top:26px"), 7))
S.append(scene("check", FL.here("doc") + left("check", piece("check", 0, at("c: run") - 1, at("c: result") + .5, OUT) + hold(1, at("c: result") + 3, OUT), h=1010) + n1(60, "Save and close shop.xlsx", 0, "सेव", None, CYA, 42) + n1(180, mono("python check_me.py"), 0, "चेक", None, YEL, 46) +
    n1(320, "calculates your formulas itself", 1, "हिसाब", None, CYA, 42) + n1(480, "gives your doctor an unknown file", 1, "अनजान", None, CYA, 42) + n1(640, "6 of 7: it is right", 1, "छह", None, GRN, 56) + n1(770, "7 = your challenge", 1, "सातवाँ", None, YEL, 46), 7))

card = lambda i, ic, t, p, a: f'<div class="sc" style="top:{270 + i * 210}px" {a}><em>{ic}</em><div><h3>{t}</h3><p>→ {p}</p></div></div>'
S.append(scene("choose", ch("WHICH ONE?", "Three ways, one rule each") + card(0, "🎯", "New Excel, Google Sheets, LibreOffice 24.8+", "XLOOKUP", pop(0, "एक्स")) + card(1, "👥", "The file must open in Excel 2016 or 2019, too", "INDEX-MATCH", pop(0, "इंडेक्स")) + card(2, "🔢", "You find an old VLOOKUP", "FALSE there? After a new column: is the number still right?", pop(1, "फ़ॉल्स")), 7))
S.append(scene("own", ch("YOUR OWN FILES", "Let the doctor look at them") + card(0, "📁", "Copies of your files into the folder office", "then python my_doctor.py", pop(0, "कॉपी")) + card(1, "👓", "It only reads. A 0 at the end is right, too", "then the warning means nothing", pop(0, "पढ़ता")) + card(2, "🔒", "Real customer data", "never into an AI chat", pop(0, "ग्राहकों")), 7))
S.append(scene("challenge", f'<div class="csv"><small>shop.xlsx, sheet Bought</small><pre>5 Jan   K107  121\n19 Jan  K107  125\n<b {g(0, w="नया")}>2 Feb   K107  128   ← the newest</b></pre></div><div class="csv" style="top:520px;border-color:{YEL}" {pop(0, "एक्स")}><small>cell E2</small><pre>=XLOOKUP("K107",B:B,C:C,"Not found",0,<b>?</b>)</pre></div>' +
    f'<div class="verdict" style="top:790px;right:700px;left:120px" {pop(1, "दिशा")}>6th part: <b>?</b> from the bottom up</div>' + pause("Your turn", "z-index:13;bottom:90px"), 7))
S.append(scene("outro", f'<div class="end1" {pop(0, u=1)}>Right today is not enough<small>It must be right tomorrow, when somebody else touches the file</small></div>' +
    f'<div class="road" {pop(1)}><div class="stn ok"><b>🩺</b><h3>Your doctor</h3><p>13 lines, every file</p></div><svg width="150" height="60" viewBox="0 0 150 60"><path d="M6 30H132M108 8L134 30L108 52" stroke="{YEL}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="stn"><b>☀️</b><h3>Morning report</h3><p>Excel, made by Python, every day</p></div></div>', 7))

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
.note{{z-index:8}}
.typed{{position:absolute;left:40px;top:715px;width:1160px;box-sizing:border-box;background:#0d1a2e;border:5px solid {YEL};border-radius:28px;padding:20px 34px;z-index:10;box-shadow:0 20px 60px #000a}}.typed small{{font:800 34px Inter;color:{INK};background:{YEL};border-radius:10px;padding:4px 16px}}.typed code{{display:block;font:700 39px/1.5 JB;color:#fff;font-variant-ligatures:none;white-space:nowrap;letter-spacing:-1px;margin-top:10px}}.typed p{{font:700 36px Inter;color:#dbe6f5;margin-top:8px}}
.bar5{{position:absolute;left:40px;right:40px;top:712px;background:#0d1a2e;border:5px solid #2c4570;border-radius:24px;padding:14px;text-align:center;font:700 52px JB;font-variant-ligatures:none;z-index:9}}.bar5 b{{color:{GRN}}}.bar5 u{{color:{RED};text-decoration-thickness:6px;text-underline-offset:10px}}""")
