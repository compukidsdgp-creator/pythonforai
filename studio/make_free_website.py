#!/usr/bin/env python3
"""Builds templates/pfa_free_website.html, "Free website in one evening", version 2: one real film of a Windows screen (studio/film/pfa_free_website), VS Code on the left, the browser on the right.
Look of its own: code and page side by side, the two file names letter by letter, and real pictures of the page on an Android system."""
import re as re_
from pathlib import Path

VID, NAMES = "pfa_free_website", ["First page", "Facts", "Look", "Dial", "Picture", "Repair", "Online"]
exec((Path(__file__).resolve().parent / "film_page.py").read_text(encoding="utf-8"))
KIT = HERE.parent / "projects/evening-website/build_it"
FINAL = (KIT / "steps/step6_repaired.html").read_text(encoding="utf-8").rstrip("\n").split("\n")
assert sum(1 for x in FINAL if x.strip()) == 18 and len(FINAL) == 21
CODE, BIG, TERM, WEB, LOW, ADR = [0, 62, 1030], [0, 60, 1030], [0, 752, 640], [1045, 82, 856], [1045, 330, 856], [1045, 0, 856]

left = lambda sid, keys, a="", more="", h=820: F.show(sid, 0, 0, 1240, h, sorted(keys, key=lambda k: k[0]), a, more)                    # the code; the small map has its place below
tall = lambda sid, keys: left(sid, keys, h=1010)
web = lambda sid, keys, a="", more="": F.show(sid, 0, 0, 1240, 1010, keys, a, "z-index:7;" + more)                    # the browser, large
mini = lambda sid, keys, a="": F.show(sid, 1272, 24, 616, 500, keys, a, "border:5px solid #2c4570;box-sizing:border-box;border-radius:20px;")      # the browser beside the code
both = lambda sid, keys, a="": F.show(sid, 0, 0, 1920, 1010, keys, a, "z-index:9;background:#0b0f18!important")
n1 = lambda y, t, s, w=None, u=None, c=YEL, size=38, d=None: note(y, t, pop(s, w, u, d), c, x=1272, w=616, size=size)
strip = lambda t, a, c=YEL: f'<div class="strip" style="border-color:{c}" {a}>{t}</div>'


def colour(x):
    """One line of HTML in the colours of VS Code."""
    x = html.escape(x, quote=False)
    x = re_.sub(r'(\w+)=("[^"]*")', r'<i class="hA">\1</i>=<i class="hS">\2</i>', x)
    return re_.sub(r"(&lt;[/!]?)(\w+)", r'\1<i class="hT">\2</i>', x)




def listing(name, a):
    lines = (KIT / f"steps/step{name}.html").read_text(encoding="utf-8").rstrip("\n").split("\n")
    return f'<div class="whole htm" {a}><div class="ln">{"".join(f"{i + 1}<br>" for i in range(len(lines)))}</div><div>{"".join(f"<div>{colour(x) or '&nbsp;'}</div>" for x in lines)}</div></div>'


# while the viewer types, the code of the step is on the screen
typing = lambda sid, name, line: listing(name, g(line, d=round(LEN[sid, line] - .3, 2))).replace('style="', 'style="z-index:11;')
whole = lambda s, w: listing("6_repaired", g(s, w=w))

# ---- the complete flow
FL = flow_.Flow(SAY, {"you": (200, 300, "✍️", "You", "your facts", "#7d93b5"), "index": (640, 300, "📄", "index.html", "18 lines", YEL), "look": (420, 790, "🎨", "radio.css", "the look", "#c9a0ff"), "dial": (790, 790, "🎛️", "dial.js", "the movement", "#ffb35c"), "pic": (1150, 790, "🖼️", "Radio.JPG", "a picture", "#7ee7ff"),
    "check": (1060, 300, "🔎", "check_me.py", "private? missing?", RED), "git": (1420, 300, "🐙", "GitHub", "your files", GRN), "pages": (1420, 545, "🌍", "GitHub Pages", "builds the site", GRN), "phone": (1755, 545, "📱", "Any phone", "your address", YEL)},
    {"w": ("you", "index", 0), "l": ("index", "look", 0), "d": ("index", "dial", 0), "p": ("index", "pic", -30), "c": ("index", "check", 0), "u": ("index", "git", -300), "b": ("git", "pages", 0), "ask": ("phone", "pages", -46), "give": ("pages", "phone", -46)}, size=(290, 180))

# ---- the opening: the finished page
S.append(scene("hook", F.show("hook", 0, 0, 1240, 1010, piece("hook", 0, at("a: turn") - .5, at("a: turned") + 1.3, WEB, share=(0, .5)) + piece("hook", 0, at("a: turned") + 1.3, at("a2: turned") + 1, None, share=(.5, 1)) + piece("hook", 1, at("a: picture") - .8, at("a: picture") + 3, LOW)) +
    f'<div class="trio"><div {pop(1, "अठारह", 2)}><b>18</b>lines, typed by you</div><div {pop(1, "एक शाम", 2)}><b>1</b>evening</div><div {pop(1, "शून्य", 2)}><b>₹0</b>GitHub Pages</div></div>' +
    f'<div class="twop" {pop(2, d=.1)}><div><img src="../../film/{VID}/look_5_picture.jpg"><p>Your laptop <b style="color:{GRN}">✓</b></p></div><div {g(2, w="ग़ायब")}><img src="../../film/{VID}/look_s_gone.jpg"><p>As GitHub answers <b style="color:{RED}">✗</b></p></div></div>').replace(bar(0), '<div class="way"></div>'))
S.append(INTRO)

# ---- three files
layer = lambda x, ic, t, p, c, a: f'<div class="lay" style="left:{x}px;border-color:{c}" {a}><em>{ic}</em><h3>{t}</h3><p>{p}</p></div>'
S.append(scene("plan", ch("WHAT IS A WEBSITE?", "Three files, three jobs") + layer(110, "📄", "HTML", "your words", YEL, pop(0, "एच-टी")) + layer(690, "🎨", "CSS", "the look", "#c9a0ff", pop(0, "सी-एस")) + layer(1270, "🎛️", "JavaScript", "the movement", "#ffb35c", pop(0, "जावा")) +
    f'<div class="who" style="left:110px;background:{YEL};color:{INK}" {pop(1, d=.1)}>You write it today</div><div class="who" style="left:690px;width:1120px;background:#2c4570" {pop(1, "क्लॉड")}>Written by Claude. You get the prompts</div>'))

# ---- get ready
need = lambda y, ic, t, p, w: f'<div class="need" style="top:{y}px;z-index:11" {pop(0, w, 1)}><span>{ic}</span><div>{t}<small>{p}</small></div></div>'
fil = lambda y, ic, t, p, a, c="#2c4570": f'<div class="fil" style="top:{y}px;border-color:{c}" {a}><span>{ic}</span><b>{t}</b><small>{p}</small></div>'
S.append(scene("ready", need(110, "📝", "VS Code and Python", "free. Python setup: tick “Add python.exe to PATH”", "वी-एस") + need(330, "📦", "The small ZIP", "link in the description, then Extract All", "ज़िप") + need(550, "📂", "VS Code: File › Open Folder", "choose build_it", "बिल्ड इट") +
    f'<div class="fold" {pop(1, d=.1)}><h3>📂 my_site</h3></div>' + fil(290, "🎨", "radio.css", "the look", pop(1, "रूप")) + fil(400, "🎛️", "dial.js", "the movement", pop(1, "हरकत")) + fil(510, "🔤", "jost.woff2", "a free font", pop(1, "फ़ॉन्ट")) + fil(620, "🖼️", "Radio.JPG", "a picture, drawn by our program", pop(1, "तस्वीर")) + fil(750, "❓", "index.html", "missing: you make it", pop(1, "बस एक"), YEL)))

# ---- step 1
S.append(scene("one", left("one", piece("one", 0, at("1: typing") - .3, at("1: typing") + 11.2, CODE) + piece("one", 1, at("1: typing") + 11.2, at("1: typed"), CODE) + piece("one", 3, at("1b: typing"), at("1b: typed"), CODE, share=(0, .45))) +
    web("one", hold(2, at("1: seen") + 1, ADR), g(2, w="डबल", until=3)) + mini("one", hold(3, at("1b: typing"), [1045, 82, 620]) + piece("one", 3, at("1b: reload"), at("1b: seen") + 2, None, share=(.6, .9)), g(3, d=0)) +
    n1(60, "Right-click my_site › New File<br><b>index.html</b>", 0, None, 1, CYA, 38, .2) + n1(240, "line 2: the language", 0, "भाषा", 1) + n1(350, "line 4: fits the width of a phone", 0, "मोबाइल", 1) + n1(510, "line 5: the name on the tab", 0, "टैब", 1) +
    n1(60, f"{mono('<h1>')} the largest heading", 1, "एच-वन", 2) + n1(220, f"{mono('<p>')} a paragraph", 1, "और पी", 2) + n1(340, f"Open {mono('<p>')} and close {mono('</p>')}", 1, "ऐसे टैग", 2, GRN) + n1(500, "VS Code can write the end for you. Then do not type it twice", 1, "बंद", 2, CYA, 34) +
    n1(80, "Ctrl + S saves", 2, None, 3, CYA, 44, .1) + n1(190, f"Right-click {mono('index.html')} › Reveal in File Explorer", 2, "सेव", 3, YEL, 38) + n1(350, "There: double-click it", 2, "डबल", 3, YEL, 42) + n1(480, "Your first web page!", 2, "बधाई", 3, GRN, 56) +
    n1(560, "1 &nbsp;change", 3, None, None, YEL, 50, .1) + n1(680, "2 &nbsp;Ctrl + S", 3, "सेव", None, YEL, 50) + n1(800, "3 &nbsp;F5", 3, "एफ़", None, YEL, 50) + pause("Pause and type", "left:60px;right:auto"), 1))

S.append(scene("flow", FL.map("flow", [(0, "आप", ["you"], []), (0, "इंडेक्स", ["index"], ["w"]), (0, "रूप", ["look"], ["l"]), (0, "हरकत", ["dial"], ["d"]), (0, "तस्वीर", ["pic"], ["p"]), (1, "जाँच", ["check"], ["c"]), (1, "गिटहब", ["git"], ["u"]), (1, "पेजेस", ["pages"], ["b"]), (1, "फ़ोन", ["phone"], ["ask", "give"])]), 1))

# ---- step 2
S.append(scene("two", FL.here("you", "index") + left("two", piece("two", 0, at("2: typing"), at("2: typing") + 11, CODE) + piece("two", 1, at("2: typing") + 11, at("2: typed"), CODE) + hold(2, at("2: typed"), CODE)) + mini("two", hold(0, at("1: seen") + 1, [1045, 82, 700]) + hold(2, at("2: seen") + 1, None)) +
    n1(560, f"{mono('<section id="me">')}", 0, "सेक्शन", 1, YEL, 36) + n1(680, f"{mono('id')} = its short name", 0, "नाम", 1, CYA) + n1(800, f"{mono('<h2>')} and {mono('<p>')}", 0, "हेडिंग", 1) + n1(560, "Tara is invented.<br>Her page is real", 1, None, 2, CYA, 42, .1) + n1(720, "You: two or three true things", 1, "दो या", 2, YEL, 42) +
    f'<div class="chat" {pop(2, "क्लॉड")}><p>Ask me five short questions about my work or hobby, one after the other. Then write a heading and one short sentence for each of three things I made.</p><b {pop(2, "जो मैंने")}>Do not invent anything that I did not tell you.</b></div>' + typing("two", "2_my_facts", 2) + pause("Pause and type", "z-index:13"), 2))

# ---- step 3
S.append(scene("three", FL.here("index", "look") + left("three", piece("three", 0, at("3: typing"), at("3: typed"), CODE)) + mini("three", hold(0, at("3: typing"), [1045, 82, 700]), g(0, d=0, until=1)) +
    n1(560, f"line 6, new:<br>{mono('<link rel="stylesheet"')}<br>{mono(' href="radio.css">')}", 0, "लिंक", 1, YEL, 34) + web("three", piece("three", 1, at("3: reload") - .6, at("3: seen") + 2, ADR, share=(0, .6)), g(1, d=0)) +
    n1(80, "The same words", 1, "वही", None, CYA, 50) + n1(210, "New colours, a new font", 1, "रंग", None, YEL, 46) + n1(400, "And it came from<br>one single line", 1, "फ़ॉन्ट", None, GRN, 50) + typing("three", "3_the_look", 1) + pause("Pause, type, F5", "z-index:13"), 3))

# ---- step 4
S.append(scene("four", FL.here("index", "dial") + left("four", piece("four", 0, at("4: typing"), at("4: typed"), CODE)) + mini("four", hold(0, at("4: typing"), WEB), g(0, d=0, until=1)) +
    n1(560, f"last line:<br>{mono('<script src="dial.js">')}<br>{mono('</script>')}", 0, "स्क्रिप्ट", 1, YEL, 34) + n1(780, "Below all sections", 0, "इसलिए", 1, CYA, 42) +
    web("four", piece("four", 1, at("4: seen") - .6, at("4: turn") + .2, WEB, share=(0, .35)) + piece("four", 1, at("4: turn") + .2, at("4: between") + 1, None, share=(.35, .97)) + piece("four", 2, at("4b: turn"), at("4b: turned") + 1, None), g(1, d=0)) +
    n1(80, "1 section = 1 station", 1, "स्टेशन", None, YEL, 46) + n1(210, "Between two stations: noise", 1, "धुँधला", None, CYA, 46) + n1(400, "A third section?<br>A third station, by itself", 2, None, None, GRN, 46, .2) + typing("four", "4_it_moves", 2) + pause("Pause, type, F5", "z-index:13"), 4))

# ---- step 5 and the mistake
S.append(scene("five", FL.here("index", "pic") + left("five", piece("five", 0, at("5: typing"), at("5: typed"), CODE)) + mini("five", hold(0, at("5: typing"), WEB), g(0, d=0, until=1)) +
    n1(560, f"{mono('src="radio.jpg"')}<br>the address of the picture", 0, "पता", 1, YEL, 36) + n1(730, f"{mono('alt="An old green radio"')}<br>for people who cannot see it", 0, "ऑल्ट", 1, CYA, 34) +
    web("five", piece("five", 1, at("5: seen"), at("5: picture") + 3, LOW, share=(0, .6)), g(1, d=0)) + n1(80, "Works on Windows ✓", 1, "आ गई", None, GRN, 50) + n1(220, "And on GitHub?", 1, "गिटहब", None, YEL, 56) + typing("five", "5_a_photo", 1) + pause("Pause, type, F5", "z-index:13"), 5))
names_ = lambda a, b, c: "".join(f'<i style="color:{c if x != y else "#dbe6f5"}">{x}</i>' for x, y in zip(a, b))
S.append(scene("gone", tall("gone", piece("gone", 0, at("s: run") - 1, at("s: page") - 3.6, TERM, share=(0, .45))) + web("gone", piece("gone", 0, at("s: page"), at("s: page") + 1.2, ADR, share=(.45, .7)) + hold(0, at("s: gone") + 2, LOW, "और तस्वीर"), g(0, w="ब्राउज़र")) +
    n1(40, "Terminal › New Terminal", 0, "टर्मिनल", 1, CYA, 40) + n1(140, mono("python serve.py"), 0, "पाइथन", 1, YEL, 46) + n1(250, "It answers like GitHub", 0, "सर्व", 1, CYA, 40) + n1(350, mono("http://localhost:8000"), 0, "लोकलहोस्ट", 1, YEL, 38) + n1(470, "No picture!", 0, "ग़ायब", 1, RED, 74) +
    f'<div class="names" {g(1, d=0)}><div><small>You typed</small><p>radio.jpg</p></div><div><small>The file is called</small><p>Radio.JPG</p></div><div class="says" {pop(1, "दोनों", 2)}>Look at every letter …</div></div>' +
    f'<div class="names" {g(2, d=0)}><div><small>You typed</small><p>{names_("radio.jpg", "Radio.JPG", RED)}</p></div><div><small>The file is called</small><p>{names_("Radio.JPG", "radio.jpg", GRN)}</p></div><div class="says" style="left:60px" {pop(2, "विंडोज़")}>🪟 Windows: the same</div><div class="says" style="left:990px;border-color:{RED}" {pop(2, "गिटहब")}>🐙 GitHub: two different names</div></div>', 5))

# ---- step 6
S.append(scene("six", FL.here("index", "pic") + left("six", piece("six", 0, at("6: typing"), at("6: typed"), CODE, share=(0, .55))) + web("six", piece("six", 0, at("6: seen"), at("6: back") + 2, LOW, share=(.6, .95)), g(0, w="एफ़", until=1)) +
    n1(80, mono('src="Radio.JPG"'), 0, "नाम", 1, GRN, 46) + n1(220, "Write the name exactly<br>as the file has it", 0, "ठीक वैसे", 1, YEL, 44) + n1(400, "The picture is back ✓", 0, "वापस", 1, GRN, 48) + whole(1, "पूरी") + note(60, "18 lines, 3 empty ones", pop(1, "अठारह"), YEL, x=1330, w=550, size=44) + pause("Pause and compare", "z-index:13"), 6))

# ---- when it does not work
bug = lambda i, err, fix, a: f'<div class="bug" style="top:{235 + i * 146}px" {a}><b>{i + 1}</b><code>{err}</code><p>{fix}</p></div>'
S.append(scene("help", ch("IF IT DOES NOT WORK", "Five problems, five repairs") + bug(0, "Nothing changes", "<u>Ctrl + S</u> in VS Code, then <u>F5</u> in the browser", pop(0, d=.3)) + bug(1, "I see the code, not a page", "The file is called <u>index.html.txt</u>. Rename it in VS Code", pop(0, d=.9)) + bug(2, "No look, no dial", "index.html must be <u>in my_site</u>, next to radio.css", pop(0, d=1.5)) +
    bug(3, "Everything after one line is huge", "An end tag is missing: <u>&lt;/h1&gt;</u>", pop(0, d=2.1)) + bug(4, "serve.py: already running", "Close it in the other terminal: <u>Ctrl + C</u>", pop(0, d=2.7)) + pause("Pause, take a screenshot", "bottom:auto;right:60px;top:26px"), 6))

# ---- a look of your own
idea = lambda x, ic, t, a: f'<div class="idea" style="left:{x}px" {a}><em>{ic}</em>{t}</div>'
S.append(scene("look", f'<div style="position:absolute;inset:0" {g(0, d=0, until=1)}>' + ch("A LOOK OF YOUR OWN", "One thing from your work") + idea(110, "📏", "The tape of a tailor", pop(0, "दर्ज़ी")) + idea(700, "🫙", "A kitchen shelf", pop(0, "रसोई")) + idea(1290, "🏏", "A cricket scoreboard", pop(0, "क्रिकेट")) + "</div>" +
    f'<div class="bad" {pop(1, "सुंदर", 2)}><small>Everybody types this</small>“Make it modern and beautiful”</div><div class="good" {pop(1, "चीज़", 2)}><small>Prompt 2 in prompts.txt</small>Write one file <b>my_look.css</b>. It must look like an <b>old radio</b>: green cabinet, lit amber glass, red needle. It must work on a phone that is <b>390 pixels</b> wide.<small style="margin:26px 0 0">Paste with it: index.html, dial.js, radio.css</small></div>' +
    f'<div class="swap" style="position:absolute;inset:0" {g(2, d=0)}><p>line 6</p><pre {pop(2, d=.1)}>&lt;link rel="stylesheet" href="<s>radio.css</s>"&gt;</pre><pre style="border-color:{GRN}" {pop(2, "छठी")}>&lt;link rel="stylesheet" href="<b>my_look.css</b>"&gt;</pre><h3 {pop(2, "आपकी बातें")}>Your words stay. Only the look changes</h3></div>', 6))

# ---- the check
S.append(scene("check", FL.here("check") + tall("check", piece("check", 0, at("c: run") - 1, at("c: result") + .5, [0, 60, 1040]) + hold(1, at("c: result") + 3, None)) + n1(60, "Ctrl + C stops serve.py", 0, "रोकिए", None, CYA, 40) + n1(180, mono("python check_me.py"), 0, "चेक", None, YEL, 46) +
    n1(310, "🔗 every link, as GitHub sees it", 1, "हर लिंक", None, CYA, 40) + n1(480, "📵 a phone number, a date of birth, a key", 1, "फ़ोन", None, RED, 40) + n1(680, "6 of 7: ready", 1, "छह", None, GRN, 64), 7))

# ---- online: cards, because this part needs an account
gh = lambda n, t, rows, a: f'<div class="gh" {a}><h3><b>{n}</b>{t}</h3>{rows}</div>'
S.append(scene("online", '<div class="tagc">Drawn by us: this part needs your own account</div>' + gh(1, "New repository", f'<p>github.com: <b>+</b> › <b>New repository</b></p><div class="inp" {pop(0, "यूज़रनेम", 1)}>your-username.github.io</div><p class="opt" {pop(0, "पब्लिक", 1)}>◉ <b>Public</b></p><div class="ghb">Create repository</div><small>Small letters, and your own username</small>', g(0, w="कार्ड", until=1)) +
    gh(2, "Upload", f'<p>Press “<b>uploading an existing file</b>”</p><div class="drop" {pop(1, d=.3)}><i>📄 index.html</i><i>🎨 radio.css</i><i>🎛️ dial.js</i><i>🖼️ Radio.JPG</i><i>🔤 jost.woff2</i><i>📜 jost-LICENSE.txt</i></div><p {pop(1, "फ़ोल्डर नहीं")}>The files from <b>inside</b> my_site, <b style="color:#ff8f8f">not the folder</b></p><div class="ghb" {pop(1, "कमिट")}>Commit changes</div>', g(1, d=0, until=2)) +
    gh(3, "Settings › Pages", f'<p>Source: <b>Deploy from a branch</b></p><p {pop(2, "ब्रांच")}>Branch: <b>main</b> &nbsp; <b>/ (root)</b></p><div class="ghb" {pop(2, "सेव")}>Save</div><div class="inp" style="border-color:#58c17c" {pop(2, "आपका पता")}>https://your-username.github.io</div><small {pop(2, "दस")}>It can take up to 10 minutes</small>', g(2, d=0)) + F.show("online", 340, 110, 1240, 850, hold(1, at("g: files") + .5, [1045, 240, 860]), g(1, w="कमिट", until=2), "z-index:9;border:6px solid #58c17c;box-sizing:border-box;border-radius:30px;") + strip("Filmed: our own files on GitHub", pop(1, "कमिट", 2, 1), GRN) + pause("Pause, take a screenshot", "z-index:13"), 7))

# ---- one word travels
S.append(scene("run", FL.run("run", [(0, "शब्द बदला", "w", "✏️ one new word", "very old radios"), (0, "चेक", "c", "index.html", "nothing private ✓"), (0, "अपलोड", "u", "upload again", "index.html, new"), (1, "नई", "b", "the new file", "builds again"),
    (2, "पता खोला", "ask", "index.html?", "", "your address"), (2, "इंडेक्स", "give", "index.html", ""), (2, "रूप", "ask", "radio.css? dial.js?", ""), (2, "तस्वीर", "give", "look, dial, picture", "“… very old radios”")], head="One changed word travels"), 7))

# ---- on a phone
PH = [f"../../film/{VID}/phone/{n}.jpg" for n in ["01_site"] + [f"{i + 1:02d}_turn{i}" for i in range(1, 9)]]
S.append(scene("phone", f'<div class="tel"><img src="{PH[0]}">' + "".join(f'<img src="{x}" {g(1, d=round(1.6 + i * .32, 2))}>' for i, x in enumerate(PH[1:])) + f'<img src="../../film/{VID}/phone/10_picture.jpg" {g(1, w="देख लिया")}></div>' +
    "".join(f'<div class="note" style="left:760px;top:{y}px;width:1080px;box-sizing:border-box;border-color:{c};font-size:{z}px" {a}>{t}</div>' for y, t, c, z, a in [(110, mono("python serve.py phone"), YEL, 54, pop(0, "सर्व")), (250, f"It shows an address such as<br>{mono('http://192.168.1.7:8000')}", CYA, 46, pop(0, "पता")), (430, "The same Wi-Fi, only at home. Windows asks? Allow", GRN, 46, pop(0, "वो फ़ोन में")),
        (560, "Android 14 in an emulator, pictures of 1 January 2027.<br>There our computer has the address 10.0.2.2", "#7d93b5", 34, pop(1, "असली")), (710, "Ctrl + C: closed again", RED, 46, pop(1, "कंट्रोल"))]), 7))

card = lambda i, ic, t, p, a: f'<div class="sc" style="top:{260 + i * 170}px" {a}><em>{ic}</em><div><h3>{t}</h3><p>→ {p}</p></div></div>'
S.append(scene("limits", ch("GOOD TO KNOW", "Before the world reads it") + card(0, "👀", "Everybody can read it, the old versions too", "no phone number, no address, no key", pop(0, "सबको")) + card(1, "🛒", "Not for an online shop or business", "GitHub Pages does not allow it", pop(0, "दुकान")) + card(2, "✅", "A portfolio, a project, a club", "exactly right", pop(0, "पोर्टफ़ोलियो")) + card(3, "📦", "Up to 1 GB, about 100 GB of visits a month", "much more than you need", pop(0, "एकदम")), 7))

S.append(scene("challenge", tall("challenge", hold(0, at("c: result") + 3, [0, 60, 1040])) + n1(80, "7 &nbsp;contact.html", 0, "दूसरा", 1, YEL, 54) + n1(220, "index.html → contact.html", 0, "लिंक", 1, CYA, 42) + n1(340, "contact.html → index.html", 0, "वापस", 1, CYA, 42) +
    f'<div class="code7" {pop(1, d=.1)}><small>In index.html, above the script:</small><pre>&lt;p&gt;&lt;a href="<i>?</i>"&gt;\n  Write to me&lt;/a&gt;&lt;/p&gt;</pre><small>In contact.html: the first 8 lines again, your words, and a link to {mono("index.html")}</small><b>7 of 7?</b></div>' + pause("Your turn", "z-index:13;bottom:90px"), 7))

S.append(scene("outro", f'<div class="end1" {pop(0, u=1)}>Do not say “I made this”.<br>Send the address.<small>A job, a college, a first client</small></div>' +
    f'<div class="road" {pop(1)}><div class="stn ok"><b>📻</b><h3>Your website</h3><p>18 lines, free, online</p></div><svg width="150" height="60" viewBox="0 0 150 60"><path d="M6 30H132M108 8L134 30L108 52" stroke="{YEL}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="stn"><b>📦</b><h3>Low stock alert</h3><p>before the shelf is empty</p></div></div>', 7))

finish(f"""
.strip{{position:absolute;left:210px;right:210px;bottom:84px;z-index:12;background:#10203af5;border:5px solid;border-radius:24px;padding:12px 30px;text-align:center;font:800 46px/1.35 Inter}}
.trio{{position:absolute;left:1290px;right:50px;top:60px;z-index:12;display:grid;gap:30px}}.trio>div{{background:#10203af5;border:5px solid {YEL};border-radius:28px;text-align:center;font:700 40px Inter;padding:14px}}.trio b{{display:block;font:900 170px/1.1 'Inter Display',Inter;color:{YEL}}}
.twop{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:13;display:flex;gap:60px;justify-content:center;align-items:center}}.twop>div{{width:820px;text-align:center}}.twop img{{width:820px;height:760px;object-fit:cover;object-position:100% 0;border-radius:24px;border:5px solid #2c4570;box-sizing:border-box}}.twop p{{font:800 56px Inter;margin-top:14px}}
.lay{{position:absolute;top:290px;width:540px;height:400px;box-sizing:border-box;border:6px solid;border-radius:34px;background:#142746;text-align:center;padding:36px 20px}}.lay em{{font:normal 130px Inter;line-height:1.1}}.lay h3{{font:800 64px Inter;margin-top:10px}}.lay p{{font:600 42px Inter;color:#dbe6f5;margin-top:8px}}
.who{{position:absolute;top:730px;width:540px;box-sizing:border-box;border-radius:24px;padding:24px;text-align:center;font:800 42px Inter}}
.fold{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:11}}.fold h3{{position:absolute;left:300px;top:140px;font:800 84px Inter}}.fil{{position:absolute;left:300px;width:1320px;height:96px;box-sizing:border-box;border:4px solid;border-radius:22px;background:#142746;display:flex;align-items:center;gap:30px;padding:0 34px;z-index:12}}.fil span{{font-size:54px}}.fil b{{font:700 46px JB;width:420px}}.fil small{{font:600 38px Inter;color:#dbe6f5}}
.chat{{position:absolute!important;bottom:auto!important;right:auto!important;height:auto!important;left:60px;top:90px;width:1130px;box-sizing:border-box;background:#fff;color:#1d2b45;border-radius:34px;padding:44px 54px;font:600 46px/1.4 Inter;z-index:10;box-shadow:0 30px 90px #000}}.chat b{{display:block;margin-top:30px;background:#ffd43b;border-radius:20px;padding:18px 26px}}
.names{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:12}}.names>div:not(.says){{margin:60px auto 0;width:1500px;background:#142746;border:5px solid #2c4570;border-radius:34px;padding:22px 50px;box-sizing:border-box}}.names small{{font:700 42px Inter;color:#b7c7de}}.names p{{font:800 190px/1.15 JB;letter-spacing:12px;font-variant-ligatures:none}}.names i{{font-style:normal}}
.says{{position:absolute;left:60px;bottom:40px;width:870px;box-sizing:border-box;border:5px solid {GRN};border-radius:26px;background:#10203a;text-align:center;font:800 46px Inter;padding:24px}}
.whole.htm{{width:1300px!important;font-size:33px!important;line-height:43px!important;padding:40px 50px!important;z-index:10}}.whole.htm i{{font-style:normal}}.hT{{color:#569cd6}}.hA{{color:#9cdcfe}}.hS{{color:#ce9178}}
.idea{{position:absolute;top:320px;width:520px;height:420px;box-sizing:border-box;border:6px solid {YEL};border-radius:34px;background:#142746;text-align:center;font:800 46px/1.2 Inter;padding:40px 30px}}.idea em{{display:block;font:normal 180px Inter;line-height:1.2}}
.bad,.good{{position:absolute;left:160px;right:160px;box-sizing:border-box;border:6px solid {RED};border-radius:34px;background:#142746;padding:34px 50px;font:700 56px/1.35 Inter}}.bad{{top:80px}}.good{{top:330px;border-color:{GRN};font-size:52px;line-height:1.5}}.good b{{color:{YEL}}}.bad small,.good small{{display:block;font:700 36px Inter;color:#b7c7de;margin-bottom:10px}}
.swap p{{position:absolute;left:160px;top:130px;font:700 42px Inter;color:#b7c7de}}.swap pre{{position:absolute;left:160px;right:160px;top:200px;background:#181818;border:5px solid {RED};border-radius:26px;padding:36px 44px;font:600 48px JB;font-variant-ligatures:none}}.swap pre+pre{{top:390px}}.swap pre b{{color:{GRN}}}.swap pre s{{color:{RED}}}.swap h3{{position:absolute;left:160px;top:640px;font:800 72px Inter;color:{YEL}}}
.tagc{{position:absolute;right:40px;top:30px;background:#2c4570;border-radius:99px;padding:12px 34px;font:700 34px Inter;z-index:12}}
.gh{{position:absolute;left:200px;right:200px;top:110px;height:850px;box-sizing:border-box;background:#0d1a2e;border:6px solid #2c4570;border-radius:36px;padding:44px 70px;z-index:8}}.gh h3{{font:800 74px Inter;display:flex;align-items:center;gap:30px;margin-bottom:30px}}.gh h3 b{{width:100px;height:100px;border-radius:50%;background:{YEL};color:{INK};display:grid;place-items:center}}.gh p{{font:600 48px/1.4 Inter;margin:18px 0}}.gh small{{display:block;font:600 40px Inter;color:#b7c7de;margin-top:26px}}
.inp{{border:5px solid {YEL};border-radius:18px;background:#181818;padding:22px 34px;font:700 54px JB;display:inline-block;font-variant-ligatures:none}}.ghb{{display:table;background:#238636;border-radius:18px;padding:20px 44px;font:800 48px Inter;margin:26px 0}}.drop{{border:5px dashed #7d93b5;border-radius:26px;padding:24px;display:flex;flex-wrap:wrap;gap:20px}}.drop i{{font:700 40px JB;font-style:normal;background:#142746;border-radius:14px;padding:12px 24px}}
.tel{{position:absolute;left:190px;top:40px;width:424px;height:920px;border:14px solid #24344f;border-radius:54px;overflow:hidden;background:#000;box-shadow:0 30px 90px #000}}.tel img{{position:absolute;left:0;top:0;width:100%}}
.code7{{position:absolute;left:1272px;top:60px;width:616px;box-sizing:border-box;background:#0d1a2e;border:5px solid {YEL};border-radius:26px;padding:24px 30px;z-index:7}}.code7 small{{display:block;font:700 32px/1.4 Inter;color:#dbe6f5}}.code7 pre{{font:600 36px/1.5 JB;margin:16px 0;font-variant-ligatures:none}}.code7 i{{color:{YEL};font-style:normal}}.code7 b{{display:block;font:900 70px Inter;color:{YEL};margin-top:20px}}
.sc{{position:absolute;left:120px;width:1680px;height:150px;box-sizing:border-box;background:#142746;border:4px solid #2c4570;border-radius:26px;display:flex;align-items:center;gap:36px;padding:0 40px}}.sc em{{font:normal 84px Inter}}.sc h3{{font:800 50px Inter}}.sc p{{font:600 40px Inter;color:#b7c7de}}
.note{{z-index:8}}""")
