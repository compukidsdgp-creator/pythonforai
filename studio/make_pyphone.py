#!/usr/bin/env python3
"""Builds templates/pfa_phone_python.html, "A Python app, built only on a phone": left one real film of an Android 14 screen (studio/film/pfa_phone_python), right what a line does and what lies in the list."""
from pathlib import Path

VID, NAMES = "pfa_phone_python", ["Screen", "Adds", "Remembers", "Chart", "Limit", "Link", "Yours"]
exec((Path(__file__).resolve().parent / "film_page.py").read_text(encoding="utf-8"))
KIT = HERE.parent / "projects/kharcha-python-app"
FINAL = (KIT / "steps/step5_limit.py").read_text(encoding="utf-8").rstrip("\n").split("\n")
assert sum(1 for x in FINAL if x.strip()) == 16
H = 1010
CODE, APP, LOW, CARD, ALL = [0, 284, 1080], [-180, 570, 1440], [-180, 1000, 1440], [0, 700, 1080], [-180, 284, 1440]
film = lambda sid, keys, a="": F.show(sid, 0, 0, 1080, H, sorted(keys, key=lambda k: k[0]), a)
n1 = lambda y, t, s, w=None, u=None, c=YEL, size=40, d=None: note(y, t, pop(s, w, u, d), c, size=size)
STEP4 = (KIT / "steps/step4_chart.py").read_text(encoding="utf-8").rstrip("\n").split("\n")
whole = lambda L, s: f'<div class="whole py" {g(s, d=0)}><div class="ln">{"".join(f"{i + 1}<br>" for i in range(len(L)))}</div><div>{"".join(f"<div>{NS['hi'](x) or '&nbsp;'}</div>" for x in L)}</div></div>'
big = lambda y, t, a, c=GRN, size=190: f'<div class="bigt" style="top:{y}px;color:{c};font-size:{size}px" {a}>{t}</div>'
ms = lambda name: round(next(e["ms"] for e in F.log["events"] if e["name"] == name) / 1000)
END = lambda name, d=0: at(name) + d

# ---- the opening
S.append(scene("hook", film("hook", piece("hook", 0, at("a: app"), at("put 40") + 1.2, APP) + piece("hook", 1, at("put 40") + 1.2, at("put 1500") - 2, APP, share=(0, .7)) + piece("hook", 1, at("a: chart"), at("a: limit") + .8, LOW, share=(.71, 1.0)) + hold(2, at("a: limit") + .8, LOW) + hold(2, at("3: typed"), CODE, "सोलह")) +
    n1(90, "An app inside a link", 0, None, 1, YEL, 62, .2) + n1(260, "🔗 send it", 0, "भेजिए", 1, CYA, 56) + n1(400, "✓ runs on the other phone", 0, "चल", 1, GRN, 46) + n1(530, "Nothing to install", 0, "इंस्टॉल", 1, GRN, 50) +
    n1(90, "🐍 Python", 1, "पाइथन", 2, YEL, 70) + n1(270, "📱 written on a phone", 1, "फ़ोन", 2, CYA, 54) + n1(410, "The total and the chart<br>come by themselves", 1, "चार्ट", 2, GRN, 48) +
    f'<div class="big25" {pop(2, "सोलह")}>16<small>lines, typed by you</small></div>' + note(570, "No laptop", pop(2, "लैपटॉप"), YEL, w=350, size=46) + note(700, "The button Undo in this film: your challenge at the end", pop(2, "लिखेंगे"), GRN, w=760, size=36) + note(570, "No account to begin", pop(2, "अकाउंट"), CYA, x=1490, w=390, size=36)).replace(bar(0), '<div class="way"></div>'))
S.append(INTRO)

# ---- two ways
cardv = lambda x, ic, t, rows, c, s, w=None: f'<div class="two" style="left:{x}px;border-color:{c}" {pop(s, w, d=None if w else .15)}><h3 style="color:{c}">{ic} {t}</h3>{"".join(f"<p>{r}</p>" for r in rows)}</div>'
S.append(scene("plan", ch("TWO WAYS TO YOUR OWN APP", "JavaScript or Python?") + cardv(70, "📱", "JavaScript app", ["✓ lives on your phone", "✓ works without internet", "✓ keeps your entries", "– a chart is much work"], CYA, 0) + cardv(990, "🐍", "Python + Streamlit", ["✓ chart, slider, button: one line each", "✓ opens from a link", "– needs internet", "– forgets when the page is closed"], YEL, 1)))

# ---- the pad
S.append(scene("ready", film("ready", hold(0, at("a: empty") + .5, CODE) + hold(1, at("a: empty") + .5, CODE)) + big(60, "pythonforai.in/pad", pop(0, "स्लैश"), YEL, 72) + n1(210, "Our App Pad: free, no account", 0, "फ़्री", None, GRN, 44) + n1(330, "▶ Run: starts your app", 0, "रन", None, YEL, 44) + n1(450, f"{mono('⇥ ⇤ ( ) [ ]')} … below", 0, "नीचे", None, YEL, 44) + n1(600, "🔒 Your code stays on this phone", 1, "इसी फ़ोन", None, CYA, 44) + ring(8, 118, pop(0, "रन", 1), 838, 236) + n1(770, "On a computer it works too", 1, None, None, CYA, 36, 1.0)))

# ---- step 1
S.append(scene("one", film("one", piece("one", 0, at("1: typing") - .3, at("1: typed"), CODE) + piece("one", 1, at("1: run") - .4, at("1: runs") - .4, CARD) + piece("one", 2, at("1: runs") - .2, at("1: runs") + 3, APP) + hold(3, at("1: typed"), CODE)) +
    n1(80, f"{mono('import streamlit as st')}<br>get Streamlit, call it {mono('st')}", 0, "एस-टी", 1, YEL, 36) + n1(250, f"{mono('st.title')} = the big title", 0, "टाइटल", 1) + n1(370, f"{mono('st.number_input')}<br>a field for a number", 0, "रक़म", 1) + n1(540, f"{mono('0')} = not below zero", 0, "ज़ीरो", 1, CYA) +
    n1(80, "▶ Run", 1, None, 2, YEL, 60, .1) + n1(230, "The first time, your phone<br>loads Python itself", 1, "डाउनलोड", 2, CYA, 42) + n1(400, "Our test phone lives inside a<br>computer: it is very slow", 1, "रुकिए", 2, CYA, 38) + n1(550, "A normal browser on a computer<br>needed about 10 seconds", 1, "असली", 2, GRN, 38) + f'<div class="stick" {pop(1, u=2, d=.1)}>⏩ {ms("1: runs")} seconds here, sped up.<br>It loads about 70 MB</div>' + n1(700, "About 70 MB: use Wi-Fi", 1, "सेकंड", 2, YEL, 38) + big(90, "3 lines", pop(2, "तीन", 3), GRN, 150) + n1(320, "title, field, plus and minus", 2, "प्लस", 3, GRN, 42) + n1(80, "Enter ⏎ after every line", 3, None, None, YEL, 42, .1) + pause(), 1))

# ---- step 2
S.append(scene("two", film("two", piece("two", 0, at("2: typing"), at("2: typing") + 11, CODE) + piece("two", 1, at("2: typing") + 11, at("2: typed"), CODE, share=(0, .6)) + piece("two", 1, at("2: run"), at("2: runs") + .6, APP, share=(.65, 1.0)) + piece("two", 2, at("2: runs") + .6, at("2: forty") - .3, APP) + piece("two", 3, at("2: forty") - .3, at("2: wrong") + 1, APP, share=(0, .3)) + hold(4, at("2: typed"), CODE)) +
    beads(80, "items", [], pop(0, "ख़ाली", 1)) + n1(230, f"{mono('if st.button')} = when it is pressed", 0, "बटन", 1, YEL, 36) + n1(350, f"{mono('append')} = into the list", 0, "डालो", 1, GRN) + n1(470, "4 spaces: the pad makes them", 0, "डालो", 1, CYA, 36, .8) + n1(80, "Enter twice: back to the left", 1, None, 2, CYA, 40, .1) + n1(210, f"{mono('st.metric')} = a big number", 1, "मेट्रिक", 2) + n1(330, f"{mono('sum(items)')} adds up the list", 1, "जोड़", 2, GRN) +
    big(120, "40 ✓", pop(2, "कुल", 3)) + big(80, "40 + 25 = 25 ?", pop(3, "पैंसठ", 4), RED, 110) + n1(300, "It must be 65.<br>Where are the first 40?", 3, "पुराने", 4, RED, 50) + n1(80, "New: lines 5 to 10", 4, None, None, YEL, 46, .1) + n1(200, "Try it yourself: 40, then 25", 4, "आज़माइए", None, CYA, 42) + pause(), 2))

# ---- why
S.append(scene("why", film("why", hold(0, at("2: typed"), CODE)) + f'<div class="scan" {pop(0, "ऊपर से", 1)}></div>' + ring(642, 68, pop(1, "यह लाइन")) + n1(100, "You press a button →<br>the whole file runs again", 0, "बटन", 1, YEL, 46) + n1(290, "from line 1 to the end", 0, "नीचे", 1, YEL, 46) +
    beads(80, "items", [40], pop(1, d=.2, u=None).replace('data-until="None"', ""), CYA) + f'<div class="arrow" style="top:220px" {pop(1, "हर बार")}>↓ line 6 again</div>' + beads(320, "items", [], pop(1, "ख़ाली"), RED) + n1(500, "Not a fault. A habit.<br>We give it a place to remember", 1, "जगह", None, GRN, 44), 2))

# ---- step 3
bag = lambda y, t, a: f'<div class="diary" style="top:{y}px" {a}><em>🎒 st.session_state</em>{t}</div>'
S.append(scene("three", film("three", piece("three", 0, at("3: typing"), at("3: typed"), CODE, share=(.12, .95)) + piece("three", 1, at("3: runs") + .4, at("3: works") + 1, APP) + hold(2, at("3: typed"), CODE)) +
    bag(70, "items → [40]", pop(0, "थैला", 1)) + n1(300, "What lies in it is still there next time", 0, "अगली", 1, CYA, 36) + n1(430, f"line 6: {mono('if … not in …')}<br>only at the very first start", 0, "तभी", 1, YEL, 38) + n1(590, f"line 8: take out what is there", 0, "निकालो", 1, GRN, 38) + big(140, "65 ✓", pop(1, "पैंसठ", 2), GRN, 260) + n1(480, "Nothing is lost", 1, "पैंसठ", 2, GRN, 50, .8) +
    n1(80, f"{mono('items = []', RED)} goes.<br>In its place: lines 6, 7, 8", 2, None, None, YEL, 44, .1) + n1(250, "Line 8: first press ⇤", 2, "जगह", None, GRN, 42) + n1(370, f"Same quotes at every {mono('\"items\"')}", 2, "तीन", None, CYA, 38) + pause(), 3))

# ---- help
bug = lambda i, err, fix, a: f'<div class="bug" style="top:{235 + i * 146}px" {a}><b>{i + 1}</b><code>{err}</code><p>{fix}</p></div>'
S.append(scene("help", ch("IF IT DOES NOT WORK", "Five problems, five repairs") + bug(0, "SyntaxError", "A bracket or a quote is missing. The line number stands above it", pop(0, d=.3)) + bug(1, "IndentationError", "Lines below <u>if … :</u> stand 4 spaces further in: key <u>⇥</u>", pop(0, "लाल")) + bug(2, "NameError", "A name is written in two ways: <u>amount</u> or <u>Amount</u>?", pop(0, "वजह")) + bug(3, "no key &quot;items&quot;", "The word in the quotes must be the same three times", pop(0, "लाइन का")) + bug(4, "It does not start", "Internet? Then press ▶ Run once more. An old phone: update Chrome", pop(1, d=.1)) + pause("Pause, take a screenshot", "bottom:auto;right:60px;top:26px"), 3))

# ---- step 4
S.append(scene("four", film("four", piece("four", 0, at("4: typing"), at("4: typing") + 19, CODE) + piece("four", 1, at("4: typing") + 19, at("4: typed"), CODE) + piece("four", 2, at("4: runs") + .5, at("put 60") - 2, APP, share=(0, .74)) + piece("four", 2, at("put 60") - 2, at("4: chart") + 1.5, LOW, share=(.75, 1.0)) + hold(3, at("4: chart") + 1.5, LOW)) +
    n1(80, f"line 4: {mono('st.text_input')}", 0, "टेक्स्ट", 1) + f'<div class="pairs" {pop(0, "नाम और रक़म", 1)}><p><b>What</b>Tea</p><p><b>Rs</b>40</p></div>' + n1(430, f"{mono('{ \"What\": … , \"Rs\": … }')}<br>two things in one entry", 0, "साथ", 1, GRN, 38) + n1(60, f"The old {mono('st.metric', RED)} line goes", 1, "पुरानी", 2, RED, 38) + n1(170, f"line 13: take {mono('Rs')} from every entry, add up", 1, "रक़म", 2, YEL, 38) + n1(310, f"{mono('if items:')} a chart needs entries", 1, "बार", 2, CYA, 38) + n1(430, f"{mono('st.bar_chart')}: one line", 1, "एक लाइन", 2, GRN, 44) +
    n1(80, "☕ Tea 40", 2, "चाय", 3, YEL, 54) + n1(210, "🚌 Bus 25", 2, "बस", 3, YEL, 54) + n1(340, "🍛 Lunch 60", 2, "लंच", 3, YEL, 54) + big(500, "125", pop(2, "ख़ुद", 3), GRN, 170) + whole(STEP4, 3) + note(36, "New: line 4, and 13 to 16<br>Changed: line 11", pop(3, d=.3), YEL, x=1220, w=640, size=42) + note(200, "Gone: the old line with sum(items).<br>TypeError? Then it is still there", pop(3, d=.9), RED, x=1220, w=640, size=34) + pause("Pause and type", "z-index:13;bottom:90px"), 4))

# ---- step 5
S.append(scene("five", film("five", piece("five", 0, at("5: typing"), at("5: typed"), CODE) + piece("five", 1, at("5: runs") + .5, at("5: over") - .2, APP, share=(0, .62)) + piece("five", 1, at("5: over") - .2, at("5: alarm") + 1, LOW, share=(.62, 1.0)) + hold(2, at("5: alarm") + 1, LOW)) +
    n1(80, f"{mono('st.slider')}<br>from 100 to 5000, starts at 1000", 0, "स्लाइडर", 1, YEL, 38) + n1(260, f"{mono('if total > limit:')}", 0, "ऊपर", 1, YEL, 44) + n1(380, f"{mono('st.error')} = a red box", 0, "लाल", 1, RED, 44) + n1(90, "40 + 1500 = 1540", 1, "डेढ़", 2, YEL, 60) + big(250, "Over!", pop(1, "पार", 2), RED, 200) +
    whole(FINAL, 2) + note(36, "16 lines, 4 empty ones<br>New: lines 17 to 20", pop(2, d=.3), YEL, x=1300, w=560, size=42) + pause("Pause and compare", "z-index:13;bottom:auto;top:230px"), 5))
S.append(scene("proof", film("proof", piece("proof", 0, at("c: press") - .4, at("c: result"), [0, 284, 1080]) + hold(1, at("c: result") + 1, [0, 560, 1080])) + ring(8, 118, pop(0, "चेक", 1), 388, 256) + n1(80, "✓ Check", 0, "चेक", 1, YEL, 64) + n1(230, "It runs YOUR code<br>and tests seven things", 0, "अपना", 1, GRN, 46) + big(100, "6 of 7", pop(1, "छह"), GRN, 220) + n1(420, "The seventh is yours", 1, "सातवीं", None, YEL, 52), 5))

# ---- step 6
S.append(scene("six", film("six", piece("six", 0, at("l: press") - .8, at("l: press") + 1.2, CODE) + piece("six", 1, at("l: card"), at("l: card") + 2, CODE, share=(0, .3)) + piece("six", 1, at("l: runs") - 1, at("l: works") + 1, APP, share=(.36, 1.0))) +
    n1(80, "Link", 0, "लिंक दबाइए", 1, YEL, 64) + n1(230, "💬 send it to a friend", 0, "भेज", 1, CYA, 48) + n1(360, f"{mono('…/pad/#run=bVFB…')}<br>your code is inside the link", 0, "अंदर", 1, GRN, 40) + n1(530, "Not on our server", 0, "सर्वर", 1, GRN, 44) + n1(80, "The phone of your friend", 1, None, None, YEL, 50, .1) + n1(220, "▶ Start the app", 1, "स्टार्ट", None, YEL, 50) + n1(350, f"There too, the first start takes a while", 1, "स्टार्ट", None, CYA, 38, .9) + n1(500, "Your friend has an own, empty list", 1, "अलग", None, GRN, 44), 6))

# ---- a short address
st = lambda y, n, t, a, c=YEL: f'<div class="stp" style="top:{y}px;border-color:{c}" {a}><b style="background:{c}">{n}</b><span>{t}</span></div>'
S.append(scene("cloud", film("cloud", piece("cloud", 0, at("g: folder") - 1.5, at("g: end") - .5, [0, 284, 1080]), g(0, d=0, until=1)) +
    st(40, 1, f"github.com: {mono('New repository')}, Public", pop(0, "रिपॉज़िटरी", 1)) + st(190, 2, f"{mono('app.py')}: Add file › Create new file, paste, Commit changes", pop(0, "ऐप डॉट", 1)) + st(340, 3, f"{mono('requirements.txt')}: one word, {mono('streamlit', GRN)}", pop(0, "रिक्वायरमेंट्स", 1)) + n1(510, "Our repository, as an example:<br>projects/kharcha-python-app", 0, "स्ट्रीमलिट", 1, CYA, 36) +
    f'<div class="acc" {g(1, d=0)}><h2>share.streamlit.io</h2>{st(150, 4, "Sign in with GitHub and allow access", pop(1, "साइन")) + st(290, 5, "Create app › Yup, I have an app", pop(1, "क्रिएट")) + st(430, 6, "Repository, Branch main, Main file app.py", pop(1, "चुनिए")) + st(570, 7, "Deploy", pop(1, "डिप्लॉय"), GRN)}<p {pop(1, "फ़्री")}>Both accounts are free. Then your app has an address like <u>my-expenses.streamlit.app</u></p><p {pop(1, "पासवर्ड")} style="color:{RED}">🔒 Type your password only on github.com and streamlit.io</p></div>', 6))

# ---- yours
S.append(scene("yours", film("yours", piece("yours", 0, at("8: typing"), at("8: typed"), CODE) + piece("yours", 1, at("8: runs") + .5, at("8: party") - 1.6, APP, share=(0, .68)) + piece("yours", 1, at("8: party") - 1.5, at("8: party") + .1, ALL, share=(.68, 1.0)) + piece("yours", 2, at("8: party") + .1, at("8: party") + 2, ALL)) +
    n1(80, f"{mono('\"Shop sales\"')}", 0, "शॉप", 1, YEL, 46) + n1(200, f"{mono('\"My goal\"')}", 0, "गोल", 1, YEL, 46) + n1(320, f"{mono('st.error(…)', RED)} → {mono('st.balloons()', GRN)}", 0, "बलून्स", 1, GRN, 40) + n1(90, "700 + 900 = 1600", 1, "नौ सौ", 2, YEL, 60) + big(250, "Goal! 🎈", pop(1, "जश्न", 2), GRN, 150) + n1(60, f"{mono('st.title(\"Shop sales\")')}", 2, None, None, YEL, 32, .2) + n1(160, f"{mono('limit = st.slider(\"My goal\",')}<br>{mono('&nbsp;&nbsp;&nbsp;&nbsp;100, 5000, 1000)')}", 2, None, None, YEL, 32, .5) + n1(310, f"{mono('&nbsp;&nbsp;&nbsp;&nbsp;st.balloons()', GRN)}", 2, None, None, GRN, 32, .8) + n1(440, "📚 hours of study", 2, "पढ़ाई", None, CYA, 48) + n1(560, "🏏 runs in cricket", 2, "क्रिकेट", None, YEL, 48) + n1(680, "Anything you can count", 2, "गिनिए", None, GRN, 44) + pause("Pause and change"), 7))

S.append(scene("limits", ch("GOOD TO KNOW", "Two things to know") + note(270, "🧠 The list lives only while the page is open", pop(0, "तभी तक", 1), YEL, x=60, w=1760, size=60) + note(420, "😴 A free cloud app sleeps when nobody comes, then it starts at 0", pop(0, "सो जाता", 1), CYA, x=60, w=1760, size=52) + note(570, "To keep entries: a database, or the JavaScript app of video 2", pop(0, "डेटाबेस", 1), GRN, x=60, w=1760, size=54) + note(270, "🌍 Everybody with the link can open the app and read the code", pop(1, "कोई भी", None), YEL, x=60, w=1790, size=52) + note(440, "✗ no password &nbsp; ✗ no phone number inside", pop(1, "पासवर्ड"), RED, x=60, w=1760, size=60), 7))
S.append(scene("challenge", film("challenge", hold(0, at("a: app") + .5, APP) + hold(1, at("5: typed"), [0, 420, 1080])) + f'<div class="chal" style="left:1110px;width:770px;top:40px;height:925px" {pop(0, "अनडू")}><h3>Your challenge 🏆</h3><p>A second button: <b>Undo</b></p><p>It takes the last entry away</p><pre {pop(1, "पॉप")}><b style="color:{YEL}">if st.button("Undo") and</b> <i>?</i>:\n    <b style="color:{YEL}">items.pop()</b></pre><small style="font-size:31px" {pop(1, "ख़ाली")}>The list is empty: then pop() is an error.<br>So ask both things in the if.</small><small style="font-size:33px;color:#6adb97" {pop(1, "ठीक नीचे")}>📍 Right below Add, before total</small><div class="seven" style="bottom:24px" {pop(1, "सात में")}>7 of 7<small>Tell me in the comments</small></div></div>' + pause("Your turn", "left:60px;right:auto"), 7))
S.append(scene("outro", f'<div class="end1" {pop(0, u=1)}>You did not only build an app.<br>You know why it forgets.<small>Who knows the reason, builds the next one alone</small></div>' + f'<div class="road" {pop(1)}><div class="stn ok"><b>📱</b><h3>Your Python app</h3><p>16 lines and an own link</p></div><svg width="150" height="60" viewBox="0 0 150 60"><path d="M6 30H132M108 8L134 30L108 52" stroke="{YEL}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="stn"><b>📨</b><h3>A form for a shop</h3><p>it answers every customer at once</p></div></div>', 7))

finish(f"""
.bigt{{position:absolute;left:1120px;width:760px;font-weight:900;font-family:'Inter Display',Inter;line-height:1.05;z-index:7;text-shadow:0 10px 40px #000}}
.two{{position:absolute;top:250px;width:860px;height:640px;box-sizing:border-box;border:6px solid;border-radius:34px;background:#142746;padding:40px 54px}}.two h3{{font:800 62px Inter;margin-bottom:30px}}.two p{{font:700 43px/1.3 Inter;margin:26px 0}}
.stick{{position:absolute;left:30px;top:650px;width:1020px;height:170px;box-sizing:border-box;background:#ffd43b;color:#14223a;border-radius:22px;display:grid;place-content:center;text-align:center;font:800 46px/1.35 Inter;z-index:6}}
.scan{{position:absolute;left:0;width:1080px;top:0;height:1010px;border-bottom:8px solid #ffd43b;background:linear-gradient(#ffd43b00,#ffd43b30);z-index:5}}
.pairs{{position:absolute;left:1120px;top:210px;display:flex;gap:24px;z-index:6}}.pairs p{{width:358px;box-sizing:border-box;background:#142746;border:5px solid {CYA};border-radius:24px;padding:18px 28px;font:800 66px JB}}.pairs b{{display:block;font:700 34px JB;color:#ffd43b}}
.stp{{position:absolute;left:1110px;width:780px;box-sizing:border-box;min-height:126px;display:flex;align-items:center;gap:24px;background:#10203aee;border:4px solid;border-radius:24px;padding:14px 26px;font:700 37px/1.3 Inter;z-index:6}}.stp>b{{flex:none;width:62px;height:62px;border-radius:50%;color:{INK};display:grid;place-items:center;font:800 36px Inter}}
.acc{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:9}}.acc h2{{position:absolute;left:260px;top:34px;font:900 78px 'Inter Display',Inter;color:#ffd43b}}.acc .stp{{left:260px;width:1400px;font-size:50px;min-height:120px}}.acc p{{position:absolute;left:260px;top:722px;width:1500px;font:700 42px Inter;color:{GRN}}}.acc p+p{{top:860px}}
.whole.py{{width:1920px!important;font-size:33px!important;line-height:43px!important;padding:30px 60px!important;z-index:10}}.whole~.note{{z-index:12}}.note{{z-index:8}}.chal b{{color:#ffd43b}}""")
