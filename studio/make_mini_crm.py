#!/usr/bin/env python3
"""Builds templates/pfa_mini_crm.html, "A customer diary that forgets nobody", version 2: one real film of a Windows screen (studio/film/pfa_mini_crm), the code on the left, the real page on the right.
Look of its own: a paper diary, and one card that falls between the pages."""
import re as re_
from pathlib import Path

VID, NAMES = "pfa_mini_crm", ["A page", "Memory", "Today", "No day? No", "+2 days", "Morning"]
exec((Path(__file__).resolve().parent / "film_page.py").read_text(encoding="utf-8"))
KIT = HERE.parent / "projects/mini-crm/build_it"
ALL, CODE, PAGE, TERM = [0, 0, 1920], [0, 62, 1195], [1200, 85, 720], [0, 700, 1000]

left = lambda sid, keys, a="", more="", h=820: F.show(sid, 0, 0, 1240, h, keys, a, more)
full = lambda sid, keys, a="", more="": F.show(sid, 0, 0, 1920, 1010, keys, a, "z-index:7;" + more)
n1 = lambda y, t, s, w=None, u=None, c=YEL, size=40, d=None: note(y, t, pop(s, w, u, d), c, x=1272, w=616, size=size)          # beside the code
n0 = lambda y, t, s, w=None, u=None, c=YEL, size=44, d=None, w_=1080: note(y, t, pop(s, w, u, d), c, x=60, w=w_, size=size)     # over the code, beside the page


def colour(x):
    """One line of Python in the colours of VS Code."""
    out = []
    for t in re_.findall(r'f?"[^"]*"|\w+|\s+|.', x):
        c = "pS" if t.endswith('"') and len(t) > 1 else "pK" if t in ("import", "from", "for", "in", "if", "not", "return", "def", "or", "None", "while", "else", "elif") else "pN" if t.isdigit() else ""
        out.append(f'<i class="{c}">{html.escape(t, quote=False)}</i>' if c else html.escape(t, quote=False))
    return "".join(out)


def listing(file, a, old=None, first=0, last=99, more=""):
    """The code of a step with its real line numbers. Green: new since the file old."""
    lines = list(enumerate((KIT / file).read_text(encoding="utf-8").rstrip("\n").split("\n"), 1))[max(0, first - 1):last]
    was = (KIT / old).read_text(encoding="utf-8").split("\n") if old else None
    new = lambda x: ' class="nw"' if was is not None and x.strip() and x not in was else ""
    small = len(lines) > 22
    px = min(30 if small else 33, int(1700 / (.6 * max(len(x) for _, x in lines))))           # the longest line must fit
    return f'<div class="whole py{" small" if small else ""}" style="z-index:11;--px:{px}px;{more}" {a}><div class="ln">{"".join(f"{i}<br>" for i, _ in lines)}</div><div>{"".join(f"<div{new(x)}>{colour(x) or "&nbsp;"}</div>" for _, x in lines)}</div></div>'


typing = lambda sid, line, file, old=None, **k: listing(file, g(line, d=round(LEN[sid, line] - .3, 2)), old, more="width:1920px!important", **k)


def PT_(file):
    """The box "Pause and type" in the first corner on the right where no line of this step stands."""
    x = (HERE.parent / KIT / file).read_text(encoding="utf-8").rstrip("\n").split("\n")
    top, high, px = (18, 34, 30) if len(x) > 22 else (26, 39, 33)
    px = min(px, int(1700 / (.6 * max(map(len, x)))))
    for y in (770, 40, 180, 320, 460, 600):
        if all(150 + .6 * px * len(t) < 1240 for i, t in enumerate(x) if y - high < top + i * high < y + 180):
            return pause("Pause and type", f"z-index:13;bottom:auto;right:60px;top:{y}px")
    return pause("Pause and type", "z-index:13")
st = lambda n: "steps/" + next(p.name for p in (KIT / "steps").glob(f"step{n}_*.py"))
PT = pause("Pause and type", "z-index:13")
need = lambda y, ic, t, p, a: f'<div class="need" style="top:{y}px;z-index:11" {a}><span>{ic}</span><div>{t}<small>{p}</small></div></div>'
bug = lambda i, err, fix, a: f'<div class="bug" style="top:{235 + i * 146}px" {a}><b>{i + 1}</b><code>{err}</code><p>{fix}</p></div>'
card = lambda i, ic, t, p, a: f'<div class="sc" style="top:{270 + i * 210}px" {a}><em>{ic}</em><div><h3>{t}</h3><p>→ {p}</p></div></div>'

FL = flow_.Flow(SAY, {"you": (200, 300, "✍️", "You", "write it once", YEL), "page": (600, 300, "🖥️", "The page", "my_diary.py", "#8fb4ff"), "db": (1030, 300, "🗄️", "Database", "diary.db", "#7ee7ff"), "today": (1030, 760, "📋", "Today", "who is due?", "#58c17c"), "btn": (600, 760, "🔁", "+2 days", "one click", "#b79bff"), "phone": (1450, 760, "📱", "Phone", "every morning", "#ff9d6b")},
    {"a": ("you", "page", 0), "s": ("page", "db", 0), "t": ("db", "today", 0), "u": ("today", "btn", 0), "d": ("btn", "db", -.1), "p": ("today", "phone", 0)}, size=(300, 185))
# ---- the paper diary of the opening: one card falls between the pages
ROWS = [("Ravi", "send photos", "today"), ("Meera", "tell the price", "today"), ("Kabir", "it is here", "today")]
book = f'<div class="book"><h2>Today</h2>' + "".join(f'<p><b>{a}</b>{b}<i>{c}</i></p>' for a, b, c in ROWS) + "</div>"
S.append(scene("hook", f'<div class="desk" {g(0, d=0, until=1)}>{book}<div class="slip" data-live="slip"><b>Neha</b>sherwani<em>14,500</em><i>day: ______</i></div></div>' + f'<div class="order" {pop(0, "कहीं")}>Written down. And on <b>no list</b></div>' + full("hook", piece("hook", 1, at("3b: save") - 2, at("3b: seen") + 5, ALL), g(1, d=0)) + f'<div class="order" {pop(1, "एरर")}>No error. No warning. <b>Where is Neha?</b></div>'))
S.append(INTRO)
S.append(scene("live", full("live", piece("live", 0, at("5: buttons"), at("5: moved") + 3, ALL, share=(0, .95)) + piece("live", 1, at("6: sent") - 1, at("6: phone") + 4, None, share=(0, .7)), g(0, d=0)) + n0(80, "Today’s work", 0, "आज का", 1, GRN, 50) + n0(200, "One click: again in 2 days", 0, "क्लिक", 1, YEL, 50) + n0(80, "Every morning on the phone", 1, "सुबह", None, GRN, 54) + n0(210, "You type it: 25 lines", 1, "पच्चीस", None, YEL, 54)))
S.append(scene("ready", full("ready", piece("ready", 1, at("0: folder") - .5, at("0: folder") + 3, ALL, share=(0, .45)) + piece("ready", 1, at("0: start"), at("0: ready") + 1, ALL, "स्टार्ट", share=(0, .4)), g(1, d=0, until=2)) + need(90, "🐍", "Python 3.12 and VS Code", "free. In the Python setup tick “Add python.exe to PATH”", g(0, w="पाइथन", until=1, fx="pop")) + need(300, "🔒", "No AI, no account", "it stays on this computer, unless you connect Telegram", g(0, w="अकाउंट", until=1, fx="pop")) +
    note(880, "ZIP: link in the description, then Extract All. Mac, Linux: sh start_here.sh", g(1, w="ज़िप", until=2, fx="pop"), CYA, x=40, w=1600, size=36) + full("ready", piece("ready", 2, at("1n: run") - 1, at("1n: run") + 3.5, ALL), g(2, d=0)) + note(90, "📂 File › Open Folder: build_it<br>(in this video it is called diary)", pop(2, "बिल्ड"), YEL, x=640, w=1180, size=44) + note(250, f"New File: {mono('my_diary.py')}", pop(2, "माय"), CYA, x=640, w=1180, size=44)))

S.append(scene("one", left("one", piece("one", 0, at("1: typing"), at("1: typed"), CODE)) + full("one", piece("one", 1, at("1: run") - 1, at("1: run") + 3, ALL, share=(0, .35)) + piece("one", 1, at("1: fill"), at("1: saved") + 2, None, "रवि", share=(0, .5)), g(1, d=0)) + n1(60, f"{mono('streamlit')}<br>makes web pages", 0, "स्ट्रीमलिट", 1, CYA) + n1(240, f"{mono('text_input')}<br>a field to write in", 0, "खाना", 1, YEL) + n1(420, f"{mono('if st.button(…)')}<br>when Save is pressed", 0, "सेव दबे", 1, GRN) + n0(330, "Asks for an email? Leave it empty, press Enter", 1, "स्ट्रीमलिट", None, CYA, 42) + n0(440, "Ctrl + S, then Terminal › New Terminal", 1, "सेव", None, CYA, 44) + n0(80, mono("streamlit run my_diary.py"), 1, "स्ट्रीमलिट", None, YEL, 46) + n0(200, "Ravi is on the page ✓", 1, "दिख", None, GRN, 56) + typing("one", 1, st(1)) + PT_(st(1)), 1))
S.append(scene("gone", full("gone", piece("gone", 0, at("1: reload") - 1, at("1: gone") + 3, ALL)) + n0(80, "F5, and Ravi is gone!", 0, "ग़ायब", None, RED, 64) + n0(230, "A page only shows. It remembers nothing", 0, "याद", None, YEL, 48), 1))
S.append(scene("flow", FL.map("flow", [(0, "आप", ["you", "page"], ["a"]), (0, "डेटाबेस", ["db"], ["s"]), (1, "आज किसकी", ["today"], ["t"]), (1, "बटन", ["btn"], ["u", "d"]), (1, "फ़ोन", ["phone"], ["p"])]), 1))
T2, T2E = at("2: typing"), at("2: typed")
S.append(scene("two", FL.here("page", "db") + left("two", piece("two", 0, T2, T2 + (T2E - T2) * .45, CODE) + piece("two", 1, T2 + (T2E - T2) * .45, T2E, CODE)) + full("two", piece("two", 2, at("2: save") - 1, at("2: still") + 3, ALL), g(2, d=0)) + n1(60, f"{mono('sqlite3')}<br>comes with Python", 0, "एस-क्यू-लाइट", 1, CYA) + n1(240, f"{mono('connect')}<br>opens the file diary.db", 0, "कनेक्ट", 1, YEL) + n1(420, f"{mono('CREATE TABLE')}<br>name, what, step, day", 0, "क्रिएट", 1, GRN) + n1(60, f"{mono('INSERT … (?, ?)')}<br>your words go to the ?", 1, "निशान", 2, YEL) + n1(240, f"{mono('db.commit()')}<br>now it is really saved", 1, "कमिट", 2, RED) +
    n0(80, f"{mono('SELECT')}: read it all again", 2, "सिलेक्ट", None, CYA, 50) + n0(200, "F5, and Ravi is still here ✓", 2, "यहीं", None, GRN, 56) + typing("two", 2, st(2), st(1)) + PT_(st(2)), 2))
T3, T3E = at("3: typing"), at("3: typed")
S.append(scene("three", FL.here("db", "today") + left("three", piece("three", 0, T3, T3 + (T3E - T3) * .5, CODE) + piece("three", 1, T3 + (T3E - T3) * .5, T3E, CODE)) + full("three", piece("three", 2, at("3p: run") - 1, at("3p: run") + 2.5, ALL, share=(0, .2)) + piece("three", 2, at("3: fill"), at("3: saved") + 2, None, "आशा", share=(0, .6)), g(2, d=0)) + n1(60, f"{mono('date_input')}<br>a little calendar", 0, "किस दिन", 1, CYA) + n1(240, f"{mono('VALUES (?, ?, ?, ?)')}<br>now all four", 0, "चारों", 1, YEL) + n1(60, f"{mono('day <= today')}<br>today, or already late", 1, "छोटा", 2, GRN) + n1(240, "Later customers are not shown", 1, "निकल", 2, "#7d93b5") +
    n0(320, "Terminal: + opens a second one", 2, "प्लस", None, CYA, 44) + n0(80, mono("python practice.py"), 2, "प्रैक्टिस", None, YEL, 46) + n0(200, "Asha is on today’s list ✓", 2, "वो लिस्ट", None, GRN, 54) + typing("three", 2, st(3), st(2)) + PT_(st(3)), 3))
S.append(scene("lost", full("lost", piece("lost", 0, at("3b: fill"), at("3b: seen") + 4, ALL), g(0, d=0, until=1)) + n0(80, "Saved. And not on the list!", 0, "लिस्ट में", 1, RED, 62) + f'<div class="nul" {g(1, d=0)}><h2>Is an empty day …</h2>' + "".join(f'<p {pop(1, w)}><b>{s}</b> today? <u>no answer</u></p>' for w, s in (("छोटी", "&lt;"), ("बराबर", "="), ("बड़ी", "&gt;"))) + f'<small {pop(1, "चुपचाप")}>Every comparison skips her, silently</small></div>' + pause("Pause and think", "z-index:13"), 3))
T4, T4E = at("4: typing"), at("4: typed")
S.append(scene("four", FL.here("page", "today") + left("four", piece("four", 0, T4, T4 + (T4E - T4) * .7, CODE) + piece("four", 1, T4 + (T4E - T4) * .7, T4E, CODE)) + full("four", piece("four", 2, at("4: scroll") - 1, at("4: back") + 4, ALL, share=(0, .97)), g(2, d=0)) + F.show("four", 0, 0, 1240, 820, piece("four", 0, at("4: save") - 1, at("4: refused") + 2, [1200, 545, 720], "वरना", share=(0, .9)), g(0, w="वरना", until=1), "z-index:8;") + n1(60, f"{mono('if step and day:')}<br>both are there? Then save", 0, "दोनों", 1, GRN) + n1(240, f"{mono('else: st.error(…)')}<br>otherwise it asks", 0, "वरना", 1, RED) + n1(60, f"{mono('day IS NULL OR …')}<br>an empty day is due, too", 1, "इज़ नल", 2, YEL) + n0(80, "Neha is back ✓", 2, "नेहा वापस", None, GRN, 64) + n0(230, "And Ravi: he had no day, either", 2, "रवि", None, YEL, 48) + typing("four", 2, st(4), st(3)) + PT_(st(4)), 4))
T5, T5E = at("5: typing"), at("5: typed")
S.append(scene("five", FL.here("btn", "db") + left("five", piece("five", 0, T5, T5 + (T5E - T5) * .45, CODE) + piece("five", 1, T5 + (T5E - T5) * .45, T5E, CODE)) + full("five", piece("five", 2, at("5: press") - 2, at("5: moved") + 3, ALL), g(2, d=0)) + n1(60, f"{mono('rowid')}<br>the number of the line", 0, "रो", 1, CYA) + n1(240, f"{mono('key=rowid')}<br>every button gets its own key", 0, "अलग", 1, YEL) + n1(60, f"{mono('UPDATE … SET day')}<br>two days from today", 1, "अपडेट", 2, GRN) + n1(240, f"{mono('WHERE rowid = ?')}<br>only this one customer!", 1, "वेयर", 2, RED) + n1(420, f"{mono('st.rerun()')}<br>build the page again", 1, "री-रन", 2, "#7d93b5") + n0(80, "Neha comes back in 2 days ✓", 2, "लौट", None, GRN, 56) + typing("five", 2, st(5), st(4)) + PT_(st(5)), 5))
S.append(scene("six", FL.here("today", "phone") + full("six", piece("six", 0, at("6: run") - 1, at("6: phone") + 5, ALL), g(0, d=0, until=1)) + n0(80, f"{mono('python morning.py')}: ready", 0, "तैयार", 1, CYA, 48) + n0(200, "The same question. The answer: on the phone", 0, "फ़ोन", 1, GRN, 46) + f'<div class="sched" {g(1, d=0)}><h2>Windows: Task Scheduler</h2><ol><li {pop(1, "रोज़")}>Create Basic Task › Daily › 9:00</li><li {pop(1, "टास्क")}>Start a program: the path from <b>where python</b></li><li {pop(1, "रीड मी")}>Arguments: <b>morning.py</b></li><li {pop(1, "कंप्यूटर")}>Start in: the folder build_it. The computer is on</li></ol></div>', 6))
S.append(scene("check", FL.here("page", "db", "today") + left("check", piece("check", 0, at("c: run") - .2, at("c: result") + .5, [0, 50, 1100]) + hold(1, at("c: result") + 3, [0, 50, 1100]), h=1010) + n1(60, mono("python check_me.py"), 0, "चेक", None, YEL, 46) + n1(190, "Invented customers, one of them without a day", 0, "बिना", None, CYA, 44) + n1(480, "6 of 7: nobody<br>is forgotten", 1, "छह", None, GRN, 50) + n1(660, "7 = your challenge", 1, "सातवाँ", None, YEL, 46), 6))
S.append(scene("help", ch("IF IT DOES NOT WORK", "Five usual places") + bug(0, "'streamlit' is not recognized", mono("python -m streamlit run my_diary.py"), pop(0, "पाँच")) + bug(1, "Gone after F5", "<u>db.commit()</u> is missing below INSERT or UPDATE", pop(0, "कमिट")) + bug(2, "no such column", "Stop the page (Ctrl + C), copy diary.db, delete it, start again", pop(0, "देखिए")) + bug(3, "database is locked", "Close the other program that has diary.db open", pop(0, "रिफ़्रेश")) + bug(4, "IndentationError", "Lines inside if, else and for: <u>press Tab</u>", pop(0, "सूची")) + pause("Pause, take a screenshot", "bottom:auto;right:60px;top:26px"), 6))
S.append(scene("run", FL.run("run", [(0, "पेज", "a", "Neha, sherwani", "which day?"), (0, "लिखा", "s", "take the measure, 3 Jan", "1 new line"), (1, "आज किसकी", "t", "day <= today?", "Neha"), (1, "मैसेज", "p", "Neha (take the measure)", "the phone rings"), (2, "क्लिक", "u", "talked to her", "+2 days"), (2, "तारीख़", "d", "UPDATE day", "5 Jan")], head="One customer, from the inside"), 6))
S.append(scene("own", ch("ANOTHER SHOP", "Any shop that follows up") + f'<div class="list5" style="top:290px">' + "".join(f'<span {pop(0, w)}>{t}</span>' for w, t in (("दर्ज़ी", "🧵 tailor"), ("सलून", "💇 salon"), ("कोचिंग", "📚 coaching"), ("मरम्मत", "🔧 repair shop"))) + "</div>" + f'<div class="honest" {g(1, d=.1, fx="pop")}><h3>Honest: what is still missing</h3><p {pop(1, "इंसान")}>👤 one computer, one person</p><p {pop(1, "लॉगिन")}>🔓 no login, no phone number field</p><p {pop(1, "बैकअप")}>💾 backup: copy diary.db every evening</p><p {pop(1, "ज़रूरी")}>✂️ write only what the work needs</p></div>', 6))
S.append(scene("challenge", ch("YOUR TURN", "Sold!") + f'<div class="duo3"><div {pop(0, "आज की")}><small>today’s list</small><s>Mona, scarf</s></div><div class="ok" {pop(0, "डायरी में")}><small>in the diary</small>Mona, scarf ✓</div></div>' + f'<pre class="add" style="top:700px" {pop(0, "पैटर्न")}>if st.button(<i>"Sold"</i>, key=<b>your own</b>):   <i># a day far away</i></pre>' + pause("Your turn", "z-index:13"), 6))
S.append(scene("outro", f'<div class="end1" {pop(0, u=1)}>Every open job gets a day.<small>No day, no reminder</small></div>' + f'<div class="road" {pop(1)}><div class="stn ok"><b>📒</b><h3>The customer diary</h3><p>forgets nobody</p></div><svg width="150" height="60" viewBox="0 0 150 60"><path d="M6 30H132M108 8L134 30L108 52" stroke="{YEL}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="stn"><b>💬</b><h3>The WhatsApp helper</h3><p>answers for the shop</p></div></div>', 6))

JS += r"""window.LIVE.slip=function(el,t,s){const u=Math.max(0,Math.min(1,(t-s.steps[0]-s.lens[0]*.52)/(s.lens[0]*.3))),e=u*u;el.style.transform=`translateY(${e*900}px) rotate(${4+u*34}deg)`;el.style.opacity=1-Math.max(0,u-.8)*5;};"""
finish(f"""
.note{{z-index:9}}.whole.py.small{{font-size:var(--px)!important;line-height:34px!important;padding:18px 50px!important}}
.order{{position:absolute;left:60px;top:900px;z-index:12;background:#10203af8;border:6px solid {YEL};border-radius:28px;padding:16px 40px;font:800 50px Inter}}.order b{{color:{YEL}}}
.whole.py:not(.small){{font-size:var(--px)!important;line-height:39px!important;padding:26px 50px!important}}.whole.py i{{font-style:normal}}.pS{{color:#ce9178}}.pK{{color:#c586c0}}.pN{{color:#b5cea8}}.whole.py .nw{{background:#58c17c2e;box-shadow:-14px 0 0 #58c17c,14px 0 0 #58c17c2e}}

.desk{{position:absolute;inset:0 0 70px 0;background:radial-gradient(1200px 800px at 40% 40%,#3b2a1c,#1a120c);overflow:hidden}}.book{{position:absolute;left:140px;top:70px;width:860px;height:800px;box-sizing:border-box;background:#fdf6e3;color:#3a2b18;border-radius:18px;box-shadow:0 40px 90px #000a;padding:50px 60px;border-left:26px solid #b0482f}}.book h2{{font:900 74px 'Inter Display',Inter;margin-bottom:30px}}.book p{{font:600 44px/1 Inter;border-bottom:3px solid #d9cba6;padding:34px 0;display:flex;gap:26px;align-items:center}}.book p b{{width:170px}}.book p i{{margin-left:auto;font:700 36px Inter;color:#2f7d4a}}
.slip{{position:absolute;left:1130px;top:180px;width:600px;height:420px;box-sizing:border-box;background:{YEL};color:#3a2b18;border-radius:16px;padding:44px;font:700 54px/1.35 Inter;box-shadow:0 30px 70px #000a}}.slip b{{display:block;font:900 92px 'Inter Display',Inter}}.slip em{{float:right;font:900 70px Inter}}.slip i{{display:block;margin-top:26px;font:700 46px Inter;color:#b0482f}}
.nul{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10;padding:80px 160px}}.nul h2{{font:900 80px 'Inter Display',Inter}}.nul p{{font:800 66px Inter;background:#142746;border-radius:26px;padding:30px 50px;margin-top:30px}}.nul p b{{display:inline-block;width:110px;color:{CYA};font-size:84px}}.nul u{{float:right;color:{RED};text-decoration:none}}.nul small{{display:block;font:800 52px Inter;color:{YEL};margin-top:46px}}
.sched{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10;padding:90px 160px}}.sched h2{{font:900 76px 'Inter Display',Inter;color:{YEL}}}.sched ol{{list-style:none;counter-reset:a;margin-top:30px}}.sched li{{counter-increment:a;font:800 54px Inter;background:#142746;border-radius:26px;padding:34px 40px;margin-top:26px}}.sched li:before{{content:counter(a);display:inline-grid;place-items:center;width:76px;height:76px;border-radius:50%;background:{YEL};color:{INK};margin-right:34px}}.sched b{{font-family:JB;color:{GRN}}}
.list5{{position:absolute;left:120px;right:120px;display:flex;flex-wrap:wrap;gap:30px}}.list5 span{{background:#142746;border:5px solid #2c4570;border-radius:28px;padding:30px 44px;font:800 52px Inter}}
.honest{{position:absolute;left:120px;right:120px;top:460px;height:490px;box-sizing:border-box;border:6px solid {YEL};border-radius:34px;background:#142746;padding:34px 54px}}.honest h3{{font:900 54px Inter;color:{YEL}}}.honest p{{font:700 46px/1 Inter;margin-top:36px}}
.duo3{{position:absolute;left:120px;right:120px;top:320px;display:flex;gap:60px}}.duo3 div{{flex:1;background:#142746;border:6px solid {RED};border-radius:32px;padding:50px;font:800 64px Inter;text-align:center}}.duo3 .ok{{border-color:{GRN}}}.duo3 small{{display:block;font:700 42px Inter;color:#b7c7de;margin-bottom:24px}}
.add{{position:absolute;left:120px;right:120px;background:#181818;border-radius:28px;padding:44px 50px;font:700 56px/1.4 JB;font-variant-ligatures:none;white-space:pre}}.add i{{color:#ce9178;font-style:normal}}.add b{{color:{INK};background:{GRN};border-radius:12px;padding:4px 14px}}
""")
