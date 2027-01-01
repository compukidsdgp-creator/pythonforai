#!/usr/bin/env python3
"""Builds templates/pfa_excel_auto.html, "Python Excel Automation: a daily report that sends itself", version 2: one real film of a Windows screen (studio/film/pfa_excel_auto), VS Code, LibreOffice, the practice phone and the Windows Task Scheduler.
Look of its own: the quiet desktop and the phone that comes by itself; the two ways to read one date."""
import re as re_
from pathlib import Path

VID, NAMES = "pfa_excel_auto", ["Read", "Last day", "Repair", "Excel", "Send", "Every day"]
exec((Path(__file__).resolve().parent / "film_page.py").read_text(encoding="utf-8"))
KIT = HERE.parent / "projects/morning-excel-report/build_it"
FINAL = (KIT / "steps/step5_send.py").read_text(encoding="utf-8").rstrip("\n").split("\n")
assert sum(1 for x in FINAL if x.strip()) == 15
CODE, TERM, XL, PHONE, ALL, RED2 = [0, 62, 1120], [0, 752, 1120], [1043, 130, 866], [1400, 48, 480], [0, 0, 1920], "#ff8f8f"

left = lambda sid, keys, a="", more="", h=820: F.show(sid, 0, 0, 1240, h, keys, a, more)
out = lambda sid, keys, a="": F.show(sid, 0, 0, 1240, 420, keys, a, "z-index:7;")                    # the terminal, large
full = lambda sid, keys, a="", more="": F.show(sid, 0, 0, 1920, 1010, keys, a, "z-index:7;" + more)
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
FL = flow_.Flow(SAY, {"clock": (230, 250, "⏰", "Task Scheduler", "part of Windows", "#ff9d6b"), "list": (230, 720, "🧾", "sales.csv", "your list", "#7ee7ff"), "py": (720, 480, "🐍", "Your Python", "15 lines", YEL), "xls": (1180, 720, "📗", "report.xlsx", "money and a chart", GRN), "send": (1180, 250, "✉️", "send", "a ready file", "#b79bff"), "phone": (1680, 480, "📱", "Your phone", "practice or Telegram", "#7d93b5")},
    {"t": ("clock", "py", 0), "r": ("list", "py", 0), "w": ("py", "xls", 0), "s": ("xls", "send", 0), "p": ("send", "phone", 0)}, size=(320, 185))

# ---- the opening: nobody touches the keyboard
ARR, WHEN = at("6: arrives"), next(e["at"] for e in F.log["events"] if e["name"] == "6: time")
S.append(scene("hook", full("hook", piece("hook", 0, ARR - 1.2, ARR + 2.2, ALL, share=(0, .7)) + piece("hook", 1, at("6: clicked") - 7, at("6: clicked") + 2, ALL, share=(0, .4))) + f'<div class="band" style="bottom:110px;right:620px" {pop(0, "कीबोर्ड", 1)}>No hand on the keyboard</div>' + f'<div class="band" style="bottom:110px;right:620px" {pop(1, "पंद्रह", 2)}>You type it: <b>15 lines</b></div>' +
    full("hook", piece("hook", 2, at("2c: run"), at("2c: error") + 1, [0, 60, 1120]), g(2, d=0), "background:#181818;") + f'<div class="err" style="left:160px;width:1600px;top:640px;font-size:54px" {pop(2, "तेरहवें")}>ValueError: time data "13/02/2027" doesn\'t match format "%m/%d/%Y"</div>' + f'<div class="band" style="border-color:{RED};bottom:110px" {pop(2, "बारह")}>Silent for 12 days. <b style="color:{RED2}">Day 13: it stops</b></div>').replace(bar(0), '<div class="way"></div>'))
S.append(INTRO)

need = lambda y, ic, t, p, a: f'<div class="need" style="top:{y}px;z-index:11" {a}><span>{ic}</span><div>{t}<small>{p}</small></div></div>'
S.append(scene("ready", full("ready", piece("ready", 0, at("0: folder") - .5, at("0: folder") + 3, ALL, "ज़िप", share=(0, .2)) + piece("ready", 0, at("0: start"), at("0: ready") + 1, ALL, "स्टार्ट", share=(0, .3)), g(0, w="ज़िप", until=1)) + need(90, "🐍", "Python and VS Code", "free. Python setup: tick “Add python.exe to PATH”", g(0, w="पाइथन", until=1, fx="pop")) +
    note(880, "ZIP: link in the description, then Extract All", g(0, w="ज़िप", until=1, fx="pop"), CYA, x=40, w=900, size=36) + note(880, "start_here.bat installs the packages. Mac, Linux: sh start_here.sh", g(0, w="स्टार्ट", until=1, fx="pop"), YEL, x=960, w=920, size=32) +
    need(90, "📂", "VS Code: File › Open Folder", "choose build_it", pop(1, "बिल्ड")) + need(330, "✨", "New File: my_report.py", "empty, you fill it", pop(1, "नई")) + need(570, "🔓", "No account, no key", "the report arrives on a practice phone", pop(1, "अकाउंट"))))

# ---- step 1
S.append(scene("one", left("one", piece("one", 0, at("1: typing"), at("1: typing") + 5.5, CODE) + piece("one", 1, at("1: typing") + 5.5, at("1: typed"), CODE)) + left("one", piece("one", 2, at("1: run") - 1.5, at("1: seen") + 1, CODE, share=(0, .5)), g(2, d=0), h=1010) +
    n1(60, f"{mono('pandas')} reads tables", 0, "पांडा", 1, CYA) + n1(190, f"{mono('read_csv')}: the whole list<br>in one line", 0, "पूरी", 1) + n1(60, "units × price, in every row", 1, "यूनिट्स", 2, CYA) + n1(190, f"{mono('sum()')} adds, {mono('print')} shows", 1, "सम", 2, GRN) +
    n1(60, "Terminal › New Terminal<br>" + mono("python my_report.py"), 2, "टर्मिनल", None, CYA) + n1(260, "₹1,00,380", 2, "एक लाख", None, GRN, 84) + listing("1_all_sales", g(2, d=round(LEN["one", 2] - .3, 2))) + pause("Pause and type", "z-index:13"), 1))

S.append(scene("flow", FL.map("flow", [(0, "सेल्स", ["list"], []), (0, "पाइथन", ["py"], ["r"]), (0, "एक्सेल", ["xls"], ["w"]), (1, "सेंड", ["send"], ["s"]), (1, "फ़ोन", ["phone"], ["p"]), (1, "टास्क", ["clock"], ["t"])]), 1))

# ---- step 2 and the mistake
S.append(scene("two", FL.here("list", "py") + left("two", piece("two", 0, at("2: typing"), at("2: typed"), CODE)) + left("two", piece("two", 1, at("2: run") - 1, at("2: seen") + 1, CODE, share=(0, .5)), g(1, d=0), h=1010) + n1(60, f"{mono('to_datetime')}<br>text becomes a date", 0, "असली", 1, CYA) + n1(260, f"{mono('max()')}: the newest day", 0, "मैक्स", 1) + n1(390, "only the rows of this day", 0, "उसी", 1, GRN) + n1(520, "the old print: new text", 0, "पुराना", 1, RED) +
    n1(60, "02 November?", 1, "दो नवंबर", None, RED, 74) + n1(240, "The list ends in February", 1, "फ़रवरी", None, YEL, 46) + listing("2_last_day", g(1, d=round(LEN["two", 1] - .3, 2))) + pause("Pause and type", "z-index:13"), 2))
half = lambda x, c, who, big, t, a: f'<div class="half" style="left:{x}px;border-color:{c}" {a}><small>{who}</small><h3>{big}</h3><p>{t}</p></div>'
S.append(scene("why", f'<div class="dates" {g(0, d=0, until=1)}><pre>11/02/2027</pre>' + half(110, GRN, "We write", "11 February", "day / month", pop(0, "ग्यारह, दो")) + half(1000, RED, "pandas guessed", "2 November", "month / day", pop(0, "पांडा")) + "</div>" +
    left("why", piece("why", 1, at("2b: run") - 2.5, at("2b: added") + 1.5, CODE, "अब दो", share=(0, .5)) + piece("why", 2, at("2c: run") - .6, at("2c: error") + 1, CODE, share=(0, .3)), g(1, d=0), h=1010) + n1(60, "12 months: no error<br>until the 12th", 1, "बारह तारीख़", 2, YEL, 44) + n1(260, mono("python add_sales.py"), 1, "जोड़ते", 2, CYA, 42) + n1(370, "+ 12 and 13 February", 1, "तेरह", 2, GRN, 46) +
    f'<div class="err" {pop(2, "रुक")}>ValueError: time data "13/02/2027" doesn\'t match format "%m/%d/%Y"</div>' + n1(330, "There is no month 13", 2, "तेरहवाँ", None, RED, 50) + n1(480, "By itself, at night: nobody sees it", 2, "अपने आप", None, YEL, 44), 2))

# ---- step 3
S.append(scene("three", FL.here("py") + left("three", piece("three", 0, at("3: typing"), at("3: typed"), CODE, share=(0, .8))) + left("three", piece("three", 1, at("3: run") - 1, at("3: seen") + 1, CODE, share=(0, .5)), g(1, d=0), h=1010) + n1(60, f"{mono('%d')} day, {mono('%m')} month,<br>{mono('%Y')} year", 0, "पहले दिन", 1, CYA, 46) + n1(280, "only this line changes", 0, "फ़ॉर्मेट", 1, GRN) +
    n1(60, "13 February ✓", 1, "तेरह", None, GRN, 64) + n1(210, "₹11,810", 1, "ग्यारह", None, GRN, 84) + listing("3_repaired", g(1, d=round(LEN["three", 1] - .3, 2))) + pause("Pause and type", "z-index:13"), 3))

# ---- step 4
S.append(scene("four", FL.here("py", "xls") + left("four", piece("four", 0, at("4: typing") + 2, at("4: typed") - 5, CODE) + piece("four", 1, at("4: typed") - 5, at("4: typed"), CODE, share=(0, .8))) + F.show("four", 0, 0, 1240, 820, hold(2, at("4: sheet") + 3, [0, 130, 1225]), g(2, d=0), "z-index:7;") +
    n1(60, f"{mono('groupby')}: one sum<br>for each name or day", 0, "ग्रुप", 1, CYA) + n1(260, f"{mono('tail(7)')}: the last 7 days", 0, "टेल", 1) + n1(60, f"{mono('look.py')}: by Claude", 1, "क्लॉड", 2, CYA) + n1(190, "line 2: import", 1, "इम्पोर्ट", 2) + n1(310, "last line: call it", 1, "बुलाइए", 2, GRN) +
    n1(60, "the total of the day", 2, "ऊपर", None, YEL, 46) + n1(190, "every product", 2, "हर चीज़", None, CYA, 46) + n1(320, "7 days", 2, "सात", None, GRN, 60) + office(pop(2, "यह रही")) + listing("4_report", g(2, d=round(LEN["four", 2] - .3, 2))) + pause("Pause and type", "z-index:13"), 4))

# ---- step 5
S.append(scene("five", FL.here("send", "phone") + left("five", piece("five", 0, at("5: typing"), at("5: typed"), CODE, share=(0, .8))) + full("five", piece("five", 1, at("5: run") - .8, at("5: phone") + 5, ALL, share=(0, .5)), g(1, d=0)) + n1(60, f"line 3:<br>{mono('from send import send')}", 0, "इम्पोर्ट", 1, CYA) + n1(240, "last line: the file<br>and the text", 0, "फ़ाइल", 1, GRN) +
    note(860, "Practice phone. With a bot: real Telegram", pop(1, "प्रैक्टिस"), YEL, x=700, w=1000, size=40) + listing("5_send", g(1, d=round(LEN["five", 1] - .3, 2))) + pause("Pause and type", "z-index:13"), 5))

# ---- step 6: the clock
S.append(scene("six", FL.here("clock", "py") + left("six", piece("six", 0, at("6: run") - .4, at("6: run") + 4, CODE, share=(0, .5)) + piece("six", 0, at("6: done") - 1, at("6: done") + 4, CODE, share=(.5, 1)), h=1010) + full("six", piece("six", 1, at("6: desktop") + .5, at("6: desktop") + 3, ALL, share=(0, .5)) + piece("six", 1, at("6: desktop") + 3, ARR - 1.2, None, "अब हाथ", share=(0, .4), label=f"{round(ARR - at('6: desktop') - 4)} seconds") + piece("six", 2, ARR - 1, ARR + 5, None, share=(0, .7)), g(1, d=0)) +
    n1(60, mono("python every_morning.py 07:13"), 0, "कमांड", 1, YEL, 29) + n1(190, "you: 07:13", 0, "सात तेरह", 1, CYA, 50) + n1(320, f"we: {WHEN}, to see it now", 0, "दो-तीन", 1, GRN, 42) + n1(450, f"to stop it:<br>{mono('python every_morning.py off')}", 0, "देख सकें", 1, "#7d93b5", 29) +
    f'<div class="band" style="bottom:110px;right:620px" {pop(1, "रोज़", 2)}>Windows: every day at this time</div><div class="band" style="bottom:110px;right:620px" {pop(2, "ऑटोमेशन")}>The same work. <b>Without you</b></div>', 6))

bug = lambda i, err, fix, a: f'<div class="bug" style="top:{235 + i * 146}px" {a}><b>{i + 1}</b><code>{err}</code><p>{fix}</p></div>'
S.append(scene("help", ch("IF IT DOES NOT WORK", "Five problems, five repairs") + bug(0, "ValueError: time data", '<u>format="%d/%m/%Y"</u> is missing', pop(0, d=.3)) + bug(1, "PermissionError", "report.xlsx is open in Excel. <u>Close it</u>, in the evening, too", pop(0, d=.9)) + bug(2, "KeyError: 'Money'", "A name is written in another way. <u>Large and small</u> letters count", pop(0, d=1.5)) +
    bug(3, "No such file: sales.csv", "Open the folder <u>build_it</u>, not one file", pop(0, d=2.1)) + bug(4, "Nothing came", "Computer <u>on</u>, and you <u>signed in</u>? Look into Task Scheduler", pop(0, d=2.7)) + pause("Pause, take a screenshot", "bottom:auto;right:60px;top:26px"), 6))
S.append(scene("check", FL.here("py") + left("check", piece("check", 0, at("c: run") - .2, at("c: result") + .5, [0, 50, 1120]) + hold(1, at("c: result") + 3, None), h=1010) + n1(60, mono("python check_me.py"), 0, "चेक", None, YEL, 46) + n1(190, "a new list, 3 weeks long,<br>in a mixed order", 0, "नई", None, CYA, 42) +
    n1(400, "6 of 7: it is right,<br>after the 13th, too", 1, "छह", None, GRN, 50) + n1(620, "7 = your challenge", 1, "सातवाँ", None, YEL, 46), 6))

# ---- one morning, from the inside
S.append(scene("run", FL.run("run", [(0, "शेड्यूलर", "t", "07:13", "awake"), (0, "लिस्ट", "r", "48 rows", "48 sales"), (1, "एक्सेल", "w", "13 February", "₹11,810"), (1, "सेंड", "s", "report.xlsx", "file + text"), (2, "फ़ोन", "p", "13 February: 11,810 rupees", "📗 report.xlsx")], head="One morning, from the inside"), 6))

card = lambda i, ic, t, p, a: f'<div class="sc" style="top:{270 + i * 210}px" {a}><em>{ic}</em><div><h3>{t}</h3><p>→ {p}</p></div></div>'
S.append(scene("own", ch("YOUR OWN LIST", "The same program, your numbers") + card(0, "🧾", "Date, Product, Units, Price", "new sales go to the end of the list", pop(0, "वही")) + card(1, "📊", "A Google Sheet", "publish it as CSV, and its link into read_csv(...), day first", pop(0, "गूगल")) + card(2, "☁️", "Laptop off? GitHub Actions", "free, in the same project. No names of customers!", pop(1, "गिटहब")), 6))
S.append(scene("challenge", f'<div class="csv"><small>the text now</small><pre>13 February: 11,810 rupees</pre></div><div class="csv" style="top:330px;border-color:{YEL}" {pop(0, "नाम")}><small>your text</small><pre>13 February: 11,810 rupees, <b>best: School bag</b></pre></div>' +
    f'<div class="verdict" style="top:620px" {pop(0, "आई-डी")}><b>products.idxmax()</b>: most money, not most units</div>' + pause("Your turn", "z-index:13;bottom:90px"), 6))
S.append(scene("outro", f'<div class="end1" {pop(0, u=1)}>Do not make reports<small>Read them, and think about them</small></div>' +
    f'<div class="road" {pop(1)}><div class="stn ok"><b>📗</b><h3>Your report</h3><p>every morning, by itself</p></div><svg width="150" height="60" viewBox="0 0 150 60"><path d="M6 30H132M108 8L134 30L108 52" stroke="{YEL}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="stn"><b>🌧️</b><h3>Rain alert</h3><p>a message before it rains</p></div></div>', 6))

finish(f"""
.office{{position:absolute;left:40px;bottom:96px;z-index:12;background:#10203af5;border:4px solid {GRN};border-radius:99px;padding:12px 34px;font:700 36px Inter}}
.band{{position:absolute;left:160px;right:160px;bottom:70px;z-index:12;background:#10203af8;border:6px solid {YEL};border-radius:30px;padding:24px;text-align:center;font:700 54px/1.3 Inter}}.band b{{color:{YEL}}}
.job{{position:absolute;left:120px;width:800px;height:130px;box-sizing:border-box;border:5px solid #2c4570;border-radius:28px;background:#142746;display:flex;align-items:center;gap:34px;padding:0 40px;font:800 54px Inter}}.job span{{font-size:70px}}
.learn{{position:absolute;left:1040px;top:260px;width:760px;height:450px;box-sizing:border-box;border:7px solid {YEL};border-radius:36px;background:#142746;text-align:center;font:800 60px Inter;padding-top:40px}}.learn em{{display:block;font:normal 210px Inter;line-height:1.15}}
.duo{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10}}.duo>div{{position:absolute;top:80px;width:760px;height:620px;box-sizing:border-box;border:7px solid {YEL};border-radius:40px;background:#142746;text-align:center;padding-top:20px;left:140px}}.duo>div+div{{left:1020px}}.duo em{{font:normal 150px Inter;line-height:1.2}}.duo h3{{font:800 72px Inter}}.duo p{{font:600 50px Inter;color:#dbe6f5;margin:10px 0 24px}}.duo code{{font:700 64px JB;color:{YEL};font-variant-ligatures:none}}.duo>b{{position:absolute;left:0;right:0;top:760px;text-align:center;font:800 72px Inter;color:{GRN}}}
.whole.py{{width:1262px!important;font-size:27px!important;line-height:40px!important;padding:36px 50px!important}}.whole.py.small{{font-size:27px!important;line-height:29px!important;padding:22px 50px!important}}.whole.py i{{font-style:normal}}.pS{{color:#ce9178}}.pK{{color:#c586c0}}.pN{{color:#b5cea8}}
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
.dates{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10}}.dates pre{{position:absolute;left:0;right:0;top:70px;text-align:center;font:800 170px JB;color:{YEL};font-variant-ligatures:none}}.half{{position:absolute;top:370px;width:810px;height:440px;box-sizing:border-box;border:7px solid;border-radius:36px;background:#142746;text-align:center;padding-top:36px}}.half small{{font:700 46px Inter;color:#b7c7de}}.half h3{{font:900 104px/1.5 'Inter Display',Inter}}.half p{{font:700 50px JB;color:#dbe6f5}}
.err{{position:absolute;left:1272px;top:60px;width:616px;box-sizing:border-box;background:#3a1720;border:5px solid {RED};border-radius:24px;padding:20px 26px;font:700 36px/1.35 JB;color:#ffd7d7;font-variant-ligatures:none;z-index:9}}""")
