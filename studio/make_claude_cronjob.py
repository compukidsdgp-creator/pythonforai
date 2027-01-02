#!/usr/bin/env python3
"""Builds templates/pfa_claude_cronjob.html, "Automate GitHub with Claude and cron-job.org", version 2: one real film of a Windows screen (studio/film/pfa_claude_cronjob), three practice websites that are broken on camera, and a real bell for GitHub.
Look of its own: the clock that runs late, and next to the terminal always the little internet."""
import re as re_
from pathlib import Path

VID, NAMES = "pfa_claude_cronjob", ["One site", "The list", "Read it", "Go on", "Only news", "The bell"]
exec((Path(__file__).resolve().parent / "film_page.py").read_text(encoding="utf-8"))
KIT = HERE.parent / "projects/night-shift/build_it"
FINAL = (KIT / "steps/step5_news.py").read_text(encoding="utf-8").rstrip("\n").split("\n")
assert sum(1 for x in FINAL if x.strip()) == 20
CODE, WIN, ALL = [0, 62, 1160], [40, 42, 1320], [0, 0, 1920]                      # the code, the window of the coach, the whole screen

left = lambda sid, keys, a="", more="", h=820: F.show(sid, 0, 0, 1240, h, keys, a, more)
win = lambda sid, keys, a="": F.show(sid, 0, 0, 1240, 850, keys, a, "z-index:7;")                     # the picture window, large
full = lambda sid, keys, a="", more="": F.show(sid, 0, 0, 1920, 1010, keys, a, "z-index:7;" + more)
n1 = lambda y, t, s, w=None, u=None, c=YEL, size=38, d=None: note(y, t, pop(s, w, u, d), c, x=1272, w=616, size=size)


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
    now = sorted(p.stem for p in (KIT / "steps").glob("step*.py"))
    i = now.index(f"step{name}")
    old = (KIT / f"steps/{now[i - 1]}.py").read_text(encoding="utf-8").split("\n") if i else None
    new = lambda x: ' class="nw"' if old and x.strip() and x not in old else ""                        # what is new in this step
    return f'<div class="whole py{" small" if len(lines) > 24 else ""}" style="z-index:11;{more}" {a}><div class="ln">{"".join(f"{i}<br>" for i, _ in lines)}</div><div>{"".join(f"<div{new(x)}>{colour(x) or '&nbsp;'}</div>" for _, x in lines)}</div></div>'


typing = lambda sid, name, line, first=0, last=99, more="": listing(name, g(line, d=round(LEN[sid, line] - .3, 2)), first, last, more)       # while the viewer types, the code of the step is on the screen

ALL, CODE = [0, 0, 1920], [0, 62, 1160]
TERM, WEBW, FONE = [0, 486, 900], [1288, 28, 604], [1288, 518, 604]             # the terminal, the practice internet, the practice phone
term = lambda sid, keys, a="", more="": F.show(sid, 0, 0, 1240, 820, keys, a, "z-index:7;" + more)
mini = lambda sid, keys, a="", y=60, h=450: F.show(sid, 1272, y, 616, h, keys, a, "z-index:7;border-radius:18px;")


def both(sid, line, a, b, share=(0, .95), until=None, phone=False, word=None):
    """The terminal large, the little internet beside it, and the phone below it."""
    k = {**({"until": until} if until is not None else {})}
    when = g(line, d=0, **k) if word is None else g(line, w=word, **k)
    return term(sid, piece(sid, line, a, b, TERM, word, share), when) + mini(sid, piece(sid, line, a, b, WEBW, word, share), when) + (mini(sid, piece(sid, line, a, b, FONE, word, share), when, 530, 430) if phone else "")


# ---- the complete flow
FL = flow_.Flow(SAY, {"clock": (200, 330, "⏰", "cron-job.org", "6:07 AM", YEL), "git": (600, 330, "☁️", "GitHub", "a computer wakes", "#b79bff"), "py": (1010, 480, "🐍", "Your Python", "20 lines", "#58c17c"), "web": (1430, 330, "🌐", "Websites", "one by one", "#ff9d6b"), "mem": (760, 770, "🗒️", "yesterday.txt", "the memory", "#7ee7ff"), "phone": (1430, 770, "📱", "Message", "only news", "#8fb4ff")},
    {"b": ("clock", "git", 0), "s": ("git", "py", .12), "v": ("py", "web", -.12), "m": ("py", "mem", 0), "f": ("py", "phone", 0)}, size=(300, 185))

# ---- the opening: the clock that runs late (the record of our own daily job, 27 December to 1 January)
LATE = [("27 Dec", 6, 33), ("28 Dec", 9, 17), ("29 Dec", 8, 25), ("30 Dec", 7, 36), ("31 Dec", 7, 57), ("1 Jan", 8, 27)]
ticks = "".join(f'<line x1="0" y1="-{318 if i % 3 else 300}" x2="0" y2="-340" stroke="#dbe6f5" stroke-width="{6 if i % 3 else 14}" transform="rotate({i * 30})"/>' for i in range(12))
S.append(scene("hook", f'<div {g(0, d=0, until=1)}><div class="face" data-live="late"><svg viewBox="-380 -380 760 760" width="760" height="760"><circle r="360" fill="#142746" stroke="{YEL}" stroke-width="16"/>{ticks}<line class="hh" x1="0" y1="30" x2="0" y2="-190" stroke="#fff" stroke-width="24" stroke-linecap="round"/><line class="mm" x1="0" y1="40" x2="0" y2="-280" stroke="{YEL}" stroke-width="14" stroke-linecap="round"/><circle r="22" fill="{YEL}"/></svg></div><div class="lt"><small>alarm set for</small><b>10:53 AM</b></div><div class="lt two" {pop(0, "शाम")}><small>it rang at</small><b>7:20 PM</b></div></div>' +
    f'<div class="lbars" {g(1, d=0, until=2)}><h3>One daily job on GitHub’s own clock, planned for 10:53 AM</h3>' + "".join(f'<div class="lbar" {pop(1, d=.3 + i * .25)}><span>{d}</span><i style="width:{round((h + m / 60) * 118)}px"></i><b>{h} h {m:02d} min late</b></div>' for i, (d, h, m) in enumerate(LATE)) + f'<div class="lbar ours" {pop(1, "सेकंडों")}><span>our bell</span><i style="width:8px"></i><b>a few seconds</b></div></div>' +
    full("hook", piece("hook", 2, at("press") - .3, at("a: seen") + 2, ALL), g(2, d=0)) + f'<div class="band" style="bottom:auto;top:120px;left:60px;right:730px" {pop(2, "बीस")}>You type it: <b>20 lines</b></div>'))
S.append(INTRO)
S.append(scene("live", full("live", piece("live", 0, at("press") - 1, at("press") + 1.2, ALL, share=(0, .5)) + piece("live", 0, at("a: run"), at("a: seen") + 2, ALL, "प्रोग्राम", share=(0, .42)), g(0, d=0)) + note(60, "Three practice websites and a practice phone,<br>all on this computer", pop(0, d=.3), CYA, x=60, w=1130, size=44)))

need = lambda y, ic, t, p, a: f'<div class="need" style="top:{y}px;z-index:11" {a}><span>{ic}</span><div>{t}<small>{p}</small></div></div>'
S.append(scene("ready", full("ready", piece("ready", 0, at("0: folder") - .5, at("0: folder") + 3, ALL, "ज़िप", share=(0, .25)) + piece("ready", 0, at("0: start"), at("0: ready") + 1, ALL, "स्टार्ट", share=(0, .3)), g(0, w="ज़िप", until=1)) + need(90, "🐍", "Python and VS Code", "free. Python setup: tick “Add python.exe to PATH”", g(0, w="पाइथन", until=1, fx="pop")) +
    note(900, "ZIP: link in the description, then Extract All. Mac, Linux: sh start_here.sh", g(0, w="ज़िप", until=1, fx="pop"), CYA, x=40, w=1400, size=36) +
    full("ready", piece("ready", 1, at("0w: run") - 3, at("0w: seen") + 3, ALL, "टर्मिनल", share=(0, .6)), g(1, d=0)) + note(60, "📂 File › Open Folder: build_it<br>(in our film it is called night)", pop(1, "बिल्ड"), YEL, x=60, w=1100, size=42) + note(210, f"Terminal › New Terminal: {mono('python practice_web.py')}", pop(1, "टर्मिनल"), CYA, x=60, w=1100, size=36) + note(310, "Break a website with a button", pop(1, "बिगाड़"), RED, x=60, w=1100, size=42) +
    note(410, "＋ a second terminal. The first one stays open", pop(1, "प्लस"), GRN, x=60, w=1100, size=42) + note(510, f"New File: {mono('my_watch.py')}", pop(1, "माय"), YEL, x=60, w=1100, size=42)))

# ---- step 1
S.append(scene("one", left("one", piece("one", 0, at("1: typing"), at("1: typed"), CODE)) + both("one", 1, at("1: run") - 1, at("1: seen") + 2) + n1(60, f"{mono('requests.get')}<br>asks for the page", 0, "रिक्वेस्ट्स", 1, CYA, 42) + n1(240, f"{mono('timeout=20')}<br>waits 20 seconds at most", 0, "बीस", 1, YEL, 40) + n1(420, f"{mono('status_code')}<br>the number of the answer", 0, "नंबर", 1, GRN, 40) + n1(600, "Save: Ctrl + S", 0, "प्रिंट", 1, "#7d93b5", 40) +
    n1(560, "200 = OK", 1, "दो सौ", None, GRN, 60) + n1(700, f"in the second terminal:<br>{mono('python my_watch.py')}<br>Mac, Linux: python3", 1, "चलाइए", None, CYA, 36) + listing("1_one", g(1, d=round(LEN["one", 1] - .3, 2)), more="width:1920px!important") + pause("Pause and type", "z-index:13"), 1))
S.append(scene("flow", FL.map("flow", [(0, "क्रॉन", ["clock"], []), (0, "गिटहब", ["git"], ["b"]), (1, "पाइथन", ["py"], ["s"]), (1, "वेबसाइट", ["web"], ["v"]), (1, "याद", ["mem"], ["m"]), (1, "फ़ोन", ["phone"], ["f"])]), 1))

# ---- step 2, and the shop that is for sale
S.append(scene("two", FL.here("web") + left("two", piece("two", 0, at("2: typing"), at("2: typed"), CODE)) + both("two", 1, at("2: run") - .5, at("2: seen") + 2) + f'<div class="code7" {g(0, w="सूची", until=1, fx="pop")}><small>sites.csv, already in the folder</small><pre><i>name,url,words</i>\nShop, …/shop,\n  Fresh mangoes\nSchool, …/school,\n  Admission is open\nBlog, …/blog,\n  My travel diary</pre></div>' + n1(660, f"{mono('DictReader')}: one line,<br>one website", 0, "लूप", 1, CYA, 38) +
    n1(560, "200 200 200 ✓", 1, "दो सौ", None, GRN, 54) + listing("2_list", g(1, d=round(LEN["two", 1] - .3, 2)), more="width:1920px!important") + pause("Pause and type", "z-index:13"), 2))
SHOP = [at("press", i) for i in range(4)]                                       # for sale, fine, for sale, no answer
S.append(scene("sale", full("sale", piece("sale", 0, SHOP[2] - 1.2, SHOP[2] + 1, ALL, share=(0, .3)) + piece("sale", 0, at("2: page") - .5, at("2: page") + 4, ALL, "रिन्यू", share=(0, .6)), g(0, d=0, until=1)) + term("sale", piece("sale", 1, at("2b: run"), at("2b: seen") + 1, TERM, share=(0, .5)) + hold(2, at("2b: seen") + 3, TERM), g(1, d=0)) + mini("sale", piece("sale", 1, at("2b: run"), at("2b: seen") + 1, WEBW, share=(0, .5)) + hold(2, at("2b: seen") + 3, WEBW), g(1, d=0)) +
    n1(560, "Shop 200 ?!", 1, "दो सौ", None, RED, 64) + n1(700, "200 = a page came.<br>The right page? Nobody<br>has looked", 2, "मतलब", None, YEL, 42), 2))

# ---- step 3, and the school that is silent
S.append(scene("three", FL.here("py") + left("three", piece("three", 0, at("3: typing"), at("3: typed"), CODE)) + both("three", 1, at("3: run") - .5, at("3: seen") + 2) + n1(60, f"{mono('page.ok')}<br>no error number", 0, "जवाब", 1, CYA, 42) + n1(240, f"{mono('site[“words”] in page.text')}<br>your words are on the page", 0, "शब्द", 1, GRN, 34) + n1(420, "Fresh mangoes: only a real shop says that", 0, "मैंगोज़", 1, YEL, 42) + n1(560, "Shop PROBLEM ✓", 1, "प्रॉब्लम", None, GRN, 54) + listing("3_words", g(1, d=round(LEN["three", 1] - .3, 2)), more="width:1920px!important") + pause("Pause and type", "z-index:13"), 3))
S.append(scene("dead", both("dead", 0, SHOP[3] - 1.5, at("3b: seen") + 1, until=1) + term("dead", hold(1, at("3b: seen") + 3, TERM), g(1, d=0)) + mini("dead", hold(1, at("3b: seen") + 3, WEBW), g(1, d=0)) + n1(560, "ConnectionError:<br>no answer at all", 0, "गिर", None, RED, 50) + n1(720, "Blog? Nobody was there", 1, "ब्लॉग", None, YEL, 46), 3))

# ---- step 4
S.append(scene("four", FL.here("py") + left("four", piece("four", 0, at("4: typing"), at("4: typed"), CODE)) + both("four", 1, at("4: run") - .5, at("4: seen") + 2) + n1(60, f"{mono('try:')}<br>try this", 0, "ट्राय", 1, CYA, 44) + n1(220, f"{mono('except …')}<br>no answer? Then this", 0, "एक्सेप्ट", 1, YEL, 44) + n1(380, f"{mono('fine = False')}", 0, "फ़ॉल्स", 1, RED, 46) + n1(490, "Mark both lines, press Tab:<br>they move to the right", 0, "अंदर जाएँगी", 1, GRN, 40) + n1(560, "School PROBLEM<br>Blog fine ✓", 1, "ब्लॉग", None, GRN, 52) + listing("4_no_answer", g(1, d=round(LEN["four", 1] - .3, 2)), more="width:1920px!important") + pause("Pause and type", "z-index:13"), 4))

# ---- step 5
T5, T5E = at("5: typing"), at("5: typed")
S.append(scene("five", FL.here("mem", "phone") + left("five", piece("five", 0, T5, T5 + (T5E - T5) * .52, CODE) + piece("five", 1, T5 + (T5E - T5) * .52, T5E, CODE)) + both("five", 2, at("5: run"), at("5: seen") + 2, share=(0, .4), phone=True) + term("five", piece("five", 2, at("5b: run") - .5, at("5b: seen") + 3, TERM, "सुबह", share=(0, .4)), g(2, w="सुबह")) + mini("five", piece("five", 2, at("5b: run") - .5, at("5b: seen") + 3, WEBW, "सुबह", share=(0, .4)), g(2, w="सुबह")) + mini("five", piece("five", 2, at("5b: run") - .5, at("5b: seen") + 3, FONE, "सुबह", share=(0, .4)), g(2, w="सुबह"), 530, 430) +
    n1(60, f"{mono('memory')}: the file<br>yesterday.txt", 0, "मेमोरी", 1, CYA, 42) + n1(240, f"{mono('before')}: the problems<br>of yesterday", 0, "बिफ़ोर", 1, YEL, 42) + n1(420, f"{mono('bad')}: the problems<br>of today", 0, "बैड", 1, RED, 42) + n1(60, f"{mono('if not fine:')}<br>into the list bad", 1, "बैड", 2, RED, 42) + n1(240, f"{mono('if name not in before:')}<br>only then a message", 1, "सिर्फ़", 2, GRN, 38) + n1(420, f"{mono('write_text')}: today<br>becomes yesterday", 1, "लिख", 2, CYA, 42) +
    f'<div class="quiet" {pop(2, "वही")}>📱 0 messages ✓<small>nothing new, so the phone is silent</small></div>' + listing("5_news", g(2, d=round(LEN["five", 2] - .3, 2)), more="width:1920px!important") + pause("Pause and type", "z-index:13"), 5))
S.append(scene("check", FL.here("py") + left("check", piece("check", 0, at("c: run") - .2, at("c: result") + .5, [0, 50, 980]) + hold(1, at("c: result") + 3, [0, 50, 980]), h=1010) + n1(60, mono("python check_me.py"), 0, "चेक", None, YEL, 46) + n1(190, "six invented mornings", 0, "छह", None, CYA, 46) + n1(310, "sold, silent, error 500", 0, "बिका", None, RED, 42) + n1(480, "6 of 7: your watch<br>is right", 1, "छह", None, GRN, 50) + n1(660, "7 = your challenge", 1, "सातवाँ", None, YEL, 46), 5))

# ---- Claude and the night question
S.append(scene("claude", f'<div class="ask" {g(0, d=0, until=1)}><h3>The prompt for Claude <small>prompts.txt, number 1</small></h3><p>I have a Python program <b>my_watch.py</b>. Write a GitHub Actions workflow for it.</p><p>It starts only by <b>workflow_dispatch</b>. It stops after <b>10 minutes</b>. Two runs <b>never work at the same time</b>.</p><p>It commits <b>yesterday.txt</b>, only when it changed. The keys come from the <b>Secrets</b>.</p><p>Explain every line in simple words.</p></div>' + f'<div class="nightq" {g(1, d=0)}><em>🌙</em><p>“This program runs at night, when nobody is looking. <b>What can go wrong?</b>”</p><small {pop(1, "जवाब")}>Read the answer first. Then run it.</small></div>', 5))

# ---- step 6: the bell
stepc = lambda y, n, t, p, a: f'<div class="stp" style="top:{y}px" {a}><b>{n}</b><div>{t}<small>{p}</small></div></div>'
S.append(scene("six", FL.here("git") + left("six", piece("six", 0, at("6: typing"), at("6: typed"), [0, 62, 1000], share=(0, .6)), g(0, d=0, until=1)) + n1(60, "Your own websites, and<br>words that are only there", 0, "असली", 1, YEL, 40) + n1(240, "github.com: New repository", 0, "रिपॉज़िटरी", 1, CYA, 42) + n1(390, "Add file › Upload files:<br>my_watch.py, send.py,<br>sites.csv", 0, "तीन", 1, GRN, 42) + n1(620, "Public repository: everybody<br>can read your list", 0, "फ़ाइलें", 1, "#7d93b5", 36) +
    F.show("six", 0, 0, 1240, 1010, hold(1, at("6: file") + 4, [0, 62, 1130]), g(1, d=0, until=2), "z-index:7;") + n1(60, "Add file › Create new file,<br>its name:<br>" + mono(".github/workflows/") + "<br>" + mono("night.yml"), 1, "वर्कफ़्लोज़", 2, YEL, 38) + n1(330, f"{mono('workflow_dispatch')}<br>= the button of the bell", 1, "डिस्पैच", 2, GRN, 40) + n1(510, "Secrets: BOT_TOKEN and<br>CHAT_ID of your Telegram<br>bot. Steps: READ_ME_FIRST", 1, "घंटी", 2, CYA, 36) +
    f'<div class="cards" {g(2, d=0, until=3)}><h3>A small key: github.com › Settings › Developer settings › Fine-grained tokens</h3>' + stepc(200, "1", "Only select repositories", "this one, no other", g(2, w="रिपॉज़िटरी", until=3, fx="pop")) + stepc(400, "2", "Permissions › Actions: Read and write", "nothing else", g(2, w="एक्शंस", until=3, fx="pop")) + stepc(600, "3", "Expiration", "write the date into your calendar", g(2, w="तारीख़", until=3, fx="pop")) + "</div>" +
    full("six", piece("six", 3, at("6r: run") - 3, at("6: rang") + 3, [0, 40, 1150], share=(0, .42)) + piece("six", 3, at("6: green"), at("6: green") + 5, [430, 215, 1300], "असली", share=(0, .5)), g(3, d=0)) + note(860, "Yours: python ring.py you/your-repo", g(3, d=.4, fx="pop"), YEL, x=60, w=1000, size=44) + pause("Do it now", "z-index:13"), 6))
S.append(scene("clock", FL.here("clock") + '<div class="cards"><h3>cron-job.org, a free account</h3>' + stepc(140, "1", mono("python ring.py you/your-repo --line"), "prints one line, still without your token", pop(0, "छापता")) + stepc(330, "2", "Create cronjob › Import from cURL", "paste the line, write your token in the place of YOUR_TOKEN", pop(0, "इम्पोर्ट")) + stepc(520, "3", "Every day 6:07, Asia/Kolkata", "not 6:00: at the full hour everybody rings", pop(1, "छह")) + stepc(710, "4", "Test run, then save", "switch on the message for failures", pop(1, "टेस्ट")) + "</div>" + pause("Do it now", "z-index:13"), 6))

bug = lambda i, err, fix, a: f'<div class="bug" style="top:{235 + i * 146}px" {a}><b>{i + 1}</b><code>{err}</code><p>{fix}</p></div>'
S.append(scene("help", ch("IF IT DOES NOT WORK", "Read the number") + bug(0, "401", "The token is wrong or too old: make a <u>new one</u>", pop(0, "एक")) + bug(1, "403", "Permissions, Actions: <u>Read and write</u>", pop(0, "तीन")) + bug(2, "404", "A wrong name, or the token is not for <u>this repository</u>", pop(0, "चार सौ चार")) +
    bug(3, "422", "No <u>workflow_dispatch</u> in the file, or a branch that is not main", pop(0, "बाईस")) + bug(4, "PROBLEM, but the page is fine", "Open it yourself. The way was cut for a moment: <u>it happened to us, too</u>", pop(0, "सबूत")) + pause("Pause, take a screenshot", "bottom:auto;right:60px;top:26px"), 6))
S.append(scene("run", FL.run("run", [(0, "घंटी", "b", "6:07 AM", "workflow_dispatch"), (0, "कंप्यूटर", "s", "a computer", "laptop off"), (1, "दरवाज़े", "v", "GET /shop", "200, no mangoes"), (1, "कल", "m", "yesterday?", "Shop was fine"), (2, "मैसेज", "f", "Problem: Shop", "1 message"), (2, "याददाश्त", "m", "today", "Shop")], head="One morning, from the inside"), 6))

card = lambda i, ic, t, p, a: f'<div class="sc" style="top:{270 + i * 210}px" {a}><em>{ic}</em><div><h3>{t}</h3><p>→ {p}</p></div></div>'
S.append(scene("own", ch("ONE BELL, MANY JOBS", "What else can work at night?") + card(0, "☔", "The rain alert", "now the umbrella comes on time", pop(0, "रेन")) + card(1, "📊", "The daily Excel report, a backup", "every Python program that needs no screen", pop(0, "एक्सेल")) + card(2, "🤝", "Only your own websites", "or those that you take care of, once a day", pop(1, "अपनी")), 6))
S.append(scene("challenge", f'<div class="csv"><small>before memory.write_text(...)</small><pre>for name in <b>______</b>:\n    if name not in <b>___</b>:\n        send(f"Fine again: &#123;name&#125;")</pre></div><div class="duo2"><div {pop(0, "बिफ़ोर")}>before<b>Shop, School</b></div><div {pop(0, "बैड")}>bad<b>School</b></div><div class="ok" {pop(0, d=round(LEN["challenge", 0] * .97, 2))}>message<b>Fine again: ?</b></div></div>' + pause("Your turn", "z-index:13;bottom:90px"), 6))
S.append(scene("outro", f'<div class="end1" {pop(0, u=1)}>The same work every day? Give it to the machine.<small>New every time? Keep it for yourself.</small></div>' +
    f'<div class="road" {pop(1)}><div class="stn ok"><b>🌙</b><h3>Your night watch</h3><p>looks, remembers, says only news</p></div><svg width="150" height="60" viewBox="0 0 150 60"><path d="M6 30H132M108 8L134 30L108 52" stroke="{YEL}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="stn"><b>🎙️</b><h3>Jarvis</h3><p>your voice opens the apps</p></div></div>', 6))

JS += r"""window.LIVE.late=function(el,t,s){const L=s.lens[0],u=Math.max(0,Math.min(1,(t-s.steps[0]-L*.42)/(L*.42))),e=u*u*(3-2*u),m=10*60+53+e*(8*60+27);el.querySelector('.hh').setAttribute('transform',`rotate(${m/2%360})`);el.querySelector('.mm').setAttribute('transform',`rotate(${m*6%360})`);};"""
finish(f"""
.face{{position:absolute;left:150px;top:120px}}.lt{{position:absolute;left:1040px;top:230px;font:900 130px/1.1 'Inter Display',Inter;color:#fff;white-space:nowrap}}.lt small{{display:block;font:700 54px Inter;color:#b7c7de}}.lt.two{{top:540px}}.lt.two b{{color:{RED}}}
.lbars{{position:absolute;inset:0 0 70px 0;background:#0b1424;padding:60px 100px;z-index:8}}.lbars h3{{font:800 50px Inter;margin-bottom:34px}}.lbar{{display:flex;align-items:center;gap:26px;height:100px;font:700 46px Inter}}.lbar span{{width:200px;color:#b7c7de}}.lbar i{{display:block;height:58px;background:{RED};border-radius:12px;flex:none}}.lbar.ours i{{background:{GRN}}}.lbar.ours b{{color:{GRN}}}
.quiet{{position:absolute;left:1272px;top:560px;width:616px;box-sizing:border-box;z-index:9;background:#0f3322;border:6px solid {GRN};border-radius:28px;padding:34px;font:900 58px Inter;text-align:center}}.quiet small{{display:block;font:600 36px/1.3 Inter;color:#dbe6f5;margin-top:14px}}
.ask{{position:absolute;left:140px;right:140px;top:80px;background:#142746;border:6px solid {YEL};border-radius:36px;padding:44px 64px}}.ask h3{{font:900 62px Inter;color:{YEL}}}.ask h3 small{{font:600 38px Inter;color:#b7c7de;margin-left:20px}}.ask p{{font:600 46px/1.45 Inter;margin-top:26px}}.ask b{{color:{CYA}}}
.nightq{{position:absolute;inset:0 0 70px 0;background:#070d1a;text-align:center;padding:60px 200px;z-index:8}}.nightq em{{font:normal 200px Inter}}.nightq p{{font:800 78px/1.35 Inter;margin-top:20px}}.nightq b{{color:{YEL}}}.nightq small{{display:inline-block;font:700 52px Inter;color:{INK};background:{GRN};border-radius:99px;padding:18px 54px;margin-top:50px}}
.cards{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:8;padding:50px 120px}}.cards h3{{font:800 50px/1.3 Inter;color:{YEL}}}.stp{{position:absolute;left:120px;width:1680px;height:168px;box-sizing:border-box;background:#142746;border:4px solid #2c4570;border-radius:28px;display:flex;align-items:center;gap:40px;padding:0 44px;font:800 54px/1.2 Inter}}.stp>b{{flex:none;width:92px;height:92px;border-radius:50%;background:{YEL};color:{INK};display:grid;place-items:center}}.stp small{{display:block;font:600 40px Inter;color:#b7c7de;margin-top:8px}}
.duo2{{position:absolute;left:120px;right:120px;top:470px;display:flex;gap:40px}}.duo2 div{{flex:1;background:#142746;border:5px solid #2c4570;border-radius:28px;padding:30px;text-align:center;font:700 44px JB;color:{CYA}}}.duo2 b{{display:block;font:800 50px Inter;color:#fff;margin-top:16px}}.duo2 .ok{{border-color:{GRN};color:{GRN}}}
.cov{{position:absolute;left:40px;top:606px;width:1200px;height:46px;background:#181818;z-index:5}}.low .note{{z-index:3!important}}
.huge{{position:absolute;left:120px;top:190px;width:900px;text-align:center;font:900 420px/1 'Inter Display',Inter;color:{RED};z-index:9;text-shadow:0 20px 80px #000,0 0 40px #000,0 0 12px #000}}.huge small{{display:block;font:800 64px Inter;color:#fff;margin-top:10px}}
.old{{position:absolute;left:170px;top:130px;width:330px;height:680px;box-sizing:border-box;border:14px solid #2c4570;border-radius:54px;background:#0d1a2e;text-align:center;padding-top:190px}}.old i{{position:absolute;left:135px;top:22px;width:30px;height:30px;border-radius:50%;background:{RED}}}.old b{{font-size:150px}}.old small{{display:block;font:700 34px/1.3 Inter;color:#dbe6f5;margin-top:30px;padding:0 20px}}
.addr{{position:absolute;left:110px;right:110px;bottom:110px;z-index:12;background:#10203af8;border:6px solid {YEL};border-radius:30px;padding:26px;text-align:center;font:700 44px/1.5 JB;font-variant-ligatures:none}}.addr small{{display:block;font:600 36px/1.5 Inter;color:#dbe6f5}}.addr b{{color:{YEL}}}.addr u{{color:{CYA};text-decoration:none}}
.whole.py .nw{{background:#58c17c2e;box-shadow:-14px 0 0 #58c17c,14px 0 0 #58c17c2e}}
.pc{{position:absolute;left:60px;right:60px;top:760px;text-align:center;background:#10203af5;border:4px solid {GRN};border-radius:30px;padding:22px;font:700 48px Inter;z-index:12}}
.office{{position:absolute;left:40px;bottom:96px;z-index:12;background:#10203af5;border:4px solid {GRN};border-radius:99px;padding:12px 34px;font:700 36px Inter}}
.band{{position:absolute;left:160px;right:160px;bottom:70px;z-index:12;background:#10203af8;border:6px solid {YEL};border-radius:30px;padding:24px;text-align:center;font:700 54px/1.3 Inter}}.band b{{color:{YEL}}}
.job{{position:absolute;left:120px;width:800px;height:130px;box-sizing:border-box;border:5px solid #2c4570;border-radius:28px;background:#142746;display:flex;align-items:center;gap:34px;padding:0 40px;font:800 54px Inter}}.job span{{font-size:70px}}
.learn{{position:absolute;left:1040px;top:260px;width:760px;height:450px;box-sizing:border-box;border:7px solid {YEL};border-radius:36px;background:#142746;text-align:center;font:800 60px Inter;padding-top:40px}}.learn em{{display:block;font:normal 210px Inter;line-height:1.15}}
.duo{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10}}.duo>div{{position:absolute;top:80px;width:760px;height:620px;box-sizing:border-box;border:7px solid {YEL};border-radius:40px;background:#142746;text-align:center;padding-top:20px;left:140px}}.duo>div+div{{left:1020px}}.duo em{{font:normal 150px Inter;line-height:1.2}}.duo h3{{font:800 72px Inter}}.duo p{{font:600 50px Inter;color:#dbe6f5;margin:10px 0 24px}}.duo code{{font:700 64px JB;color:{YEL};font-variant-ligatures:none}}.duo>b{{position:absolute;left:0;right:0;top:760px;text-align:center;font:800 72px Inter;color:{GRN}}}
.whole.py{{width:1262px;font-size:27px!important;line-height:40px!important;padding:36px 50px!important}}.whole.py.small{{font-size:30px!important;line-height:32px!important;padding:18px 50px!important}}.whole.py i{{font-style:normal}}.pS{{color:#ce9178}}.pK{{color:#c586c0}}.pN{{color:#b5cea8}}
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
