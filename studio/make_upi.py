#!/usr/bin/env python3
"""Builds templates/pfa_upi_scams.html, "Build a UPI scam detector with me": one real film of a Windows screen (studio/film/pfa_upi_scams).
Look of its own: code on the left with short notes on the right, and every result as a traffic light over the whole screen."""
import base64
from pathlib import Path

VID, NAMES = "pfa_upi_scams", ["Read", "Take apart", "Red light", "My shop", "Repair", "Any photo", "Yours"]
exec((Path(__file__).resolve().parent / "film_page.py").read_text(encoding="utf-8"))
KIT = HERE.parent / "projects/upi-shield/build_it"
FINAL = (KIT / "steps/step6_any_photo.py").read_text(encoding="utf-8").rstrip("\n").split("\n")
assert sum(1 for x in FINAL if x.strip()) == 17
Z = F.zero
CODE, TERM, SIGN, BOX, PIC = [0, 28, 1110], [0, 420, 810], [118, 62, 1684], [0, 0, 1100], [560, 28, 830]
import subprocess as _s
for n in ("refund", "shop_1", "shop_2", "lucky_offer"):        # small copies for the drawn screens
    _s.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(KIT / f"photos/{n}.png"), "-q:v", "3", str(HERE / f"assets/thumbs/upi_{n}.jpg")], check=True)
img = lambda n, x, y, w, a, more="": f'<img src="data:image/jpeg;base64,{base64.b64encode((HERE / f"assets/thumbs/upi_{n}.jpg").read_bytes()).decode()}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;border-radius:20px;box-shadow:0 26px 70px #000b;{more}" {a}>'

left = lambda sid, keys, a="": F.show(sid, 0, 0, 1240, 1010, sorted(keys, key=lambda k: k[0]), a)
full = lambda sid, keys, a="": F.show(sid, 0, 0, 1920, 1010, keys, a, "z-index:9;background:#0b0f18!important")
n1 = lambda y, t, s, w=None, u=None, c=YEL, size=38, d=None: note(y, t, pop(s, w, u, d), c, x=1272, w=616, size=size)
light = lambda sid, line, ev, sec=4.5, u=None, n=0: full(sid, piece(sid, line, at(ev, n) + .15, min(at(ev, n) + sec, at(ev.split(":")[0] + ": closed") - 1.9), SIGN, share=(0, 1.0)), g(line, d=0, **({"until": u} if u is not None else {})))
strip = lambda t, a, c=YEL: f'<div class="strip" style="border-color:{c}" {a}>{t}</div>'

# ---- the complete flow: the map after the first step, the small map at the steps, three photos through the map at the end
FL = flow_.Flow(SAY, {"photo": (200, 250, "📷", "Photo", "you choose it", "#7d93b5"), "read": (580, 250, "🔍", "Read", "photo.py", CYA), "kind": (960, 250, "🔗", "UPI link?", "first question", YEL), "cut": (1340, 250, "✂️", "Take apart", "who, how much", YEL), "mine": (1720, 250, "🏪", "My shop?", "second question", YEL),
    "light": (1340, 770, "🚦", "One light", "sign.py", GRN), "you": (580, 770, "🧍", "You decide", "PIN or no PIN", RED)},
    {"p": ("photo", "read", 0), "t": ("read", "kind", 0), "yes": ("kind", "cut", 0), "id": ("cut", "mine", 0), "ans": ("mine", "light", 40), "no": ("kind", "light", -40), "see": ("light", "you", 0), "next": ("you", "photo", 40)}, size=(290, 190))
# ---- the opening: would you scan this?
S.append(scene("hook", img("refund", 150, 30, 640, pop(0, d=.1, u=1)) + f'<div class="ask" {pop(0, "रुपये", 1)}>Rs 4,999<br>for you?</div><div class="ask two" {pop(0, "करेंगे", 1)}>Would you<br>scan it?</div>' +
    full("hook", piece("hook", 1, at("a1: choose") + .6, at("a1: sign") - 2.3, [330, 0, 1500], share=(0, .42)) + piece("hook", 1, at("a1: sign") + .15, at("a1: sign") + 5, SIGN, word="लाल") + piece("hook", 2, at("a1: sign") + 5, at("a1: sign") + 7, SIGN), g(1, d=0, until=2)) +
    f'<div class="n17" {pop(2, d=.15)}>17<small>lines of Python, typed by you</small></div>' + img("shop_2", 1240, 50, 500, pop(2, "ठग")) + f'<div class="ask three" {pop(2, "धोखा")}>This one will fool your program</div>').replace(bar(0), '<div class="way"></div>'))
S.append(INTRO)

# ---- the one rule
S.append(scene("plan", f'<div style="position:absolute;inset:0;z-index:2" {g(0, d=0, until=1)}>{ch("THE ONE RULE", "To receive money")}</div><div style="position:absolute;inset:0;z-index:2" {g(1, d=0)}>{ch("THREE FILES", "Two are ready, one is yours")}</div>' + f'<div class="rule" style="left:120px" {pop(0, "स्कैन", 1)}><b>✗</b>you scan nothing</div><div class="rule" style="left:990px" {pop(0, "पिन", 1)}><b>✗</b>you type no UPI PIN</div>' + note(800, "NPCI, which runs UPI, says so too", pop(0, "एन-पी", 1), CYA, x=460, w=1000, size=46) +
    "".join(f'<div class="job" style="left:{100 + i * 590}px;border-color:{c}" {pop(1, w)}><em>{ic}</em><h3>{t}</h3><p style="color:{c}">{p}</p></div>' for i, (ic, t, p, c, w) in enumerate([("📷", "photo.py", "reads the code: ready", CYA, "फ़ोटो"), ("🧠", "my_shield.py", "decides: you write it", YEL, "आप"), ("🚦", "sign.py", "shows the light: ready", CYA, "बत्ती")]))))

# ---- get ready
need = lambda y, ic, t, p, w: f'<div class="need" style="top:{y}px;z-index:11" {pop(0, w, 1)}><span>{ic}</span><div>{t}<small>{p}</small></div></div>'
S.append(scene("ready", f'<div style="position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10" {g(0, until=1)}></div>' + need(110, "🐍", "Python 3.12 from python.org", "tick “Add python.exe to PATH”", "पाइथन") + need(330, "📝", "VS Code", "free, code.visualstudio.com", "वी-एस") + need(550, "🗂️", "The small ZIP from the description", "Extract All, then VS Code: File › Open Folder › build_it", "ज़िप") +
    left("ready", hold(0, at("0: run") - .1, TERM) + piece("ready", 1, at("0: run") - 1.4, at("0: ready"), TERM) + piece("ready", 2, at("0p: run") + 1, at("0p: end"), PIC, share=(0, .5)) + piece("ready", 2, at("1n: run") - 1.5, at("1n: run") + 4.5, TERM, share=(.52, 1.0))) +
    n1(60, f"<b>1</b> &nbsp;Terminal › New Terminal<br>{mono('.\\start_here.bat')}", 1, "स्टार्ट", 2) + n1(240, "It installs OpenCV, the part that reads photos", 1, "पैकेज", 2, CYA) + n1(400, "All ready ✓", 1, "तैयार", 2, GRN, 54) + n1(560, f"Mac, Linux:<br>{mono('sh start_here.sh')}<br>later {mono('python3 my_shield.py')}", 1, "तैयार", 2, CYA, 32) +
    n1(60, "The message of the thief", 2, None, None, RED, 42, .1) + n1(180, f"{mono('@example')}: nobody can really be paid with it", 2, "काल्पनिक", None, CYA, 34) + n1(360, f"<b>2</b> &nbsp;New file:<br>{mono('code my_shield.py')}", 2, "नई", None) + n1(520, f"or: File › New File, save it as {mono('my_shield.py')} in {mono('build_it')}", 2, "माय", None, CYA, 32)))

# ---- step 1
part = lambda k, v, t, c, w: f'<div class="kv" {pop(2, w, 3)}><code style="color:{c}">{k}</code><b>{v}</b><span>{t}</span></div>'
S.append(scene("one", left("one", piece("one", 0, at("1: typing") - .3, at("1: typing") + 6.3, CODE) + piece("one", 1, at("1: run") - 1.6, at("1: run") + 2.5, [0, 134, 1160], share=(0, .6)) + hold(2, at("1: run") + 3, [0, 134, 1160]) + hold(3, at("1: typing") + 6.3, CODE)) +
    n1(80, f"{mono('import photo')}<br>the ready file photo.py", 0, "फ़ाइल", 1) + n1(250, f"{mono('photo.read( )')}<br>reads the photo", 0, "पढ़वाइए", 1) + n1(420, f"{mono('print')} shows what came out", 0, "प्रिंट", 1) + n1(80, f"<b>Ctrl+S</b>, then<br>{mono('python my_shield.py')}", 1, None, 2, YEL, 40, .1) + n1(260, "Only one line of text", 1, "टेक्स्ट", 2, GRN, 46) +
    f'<div class="anat" {g(2, d=0, until=3)}>{part("upi://pay", "", "it asks you to PAY", RED, "पैसे दो")}{part("pa=", "refund.desk@example", "who gets the money", YEL, "पी-ए")}{part("am=", "4999", "how much", YEL, "ए-एम")}{part("tn=", "Scan to receive your refund", "only a message: the lie", RED, "झूठ")}</div>' + pause(), 1))

# ---- step 2
S.append(scene("flow", FL.map("flow", [(0, "फ़ोटो", ["photo"], []), (0, "क्यूआर", ["read"], ["p"]), (0, "क्या", ["kind"], ["t"]), (1, "टुकड़े", ["cut"], ["yes"]), (1, "दूसरा", ["mine"], ["id"]), (1, "बत्ती", ["light"], ["ans", "no"]), (1, "फ़ैसला", ["you"], ["see"]), (1, "अगली", [], ["next"])]), 1))
S.append(scene("two", FL.here("kind", "cut") + left("two", piece("two", 0, at("2: typing"), at("2: typing") + 10.3, CODE) + piece("two", 1, at("2: typing") + 10.3, at("2: typing") + 19.8, CODE) + piece("two", 2, at("2: run") - 1.6, at("2: run") + 3, TERM) + hold(3, at("2: typing") + 19.9, CODE)) +
    n1(80, f"{mono('urllib')} comes with Python.<br>Nothing to install", 0, "पाइथन", 1, CYA) + n1(260, f"{mono('urlsplit')} breaks the link", 0, "तोड़ता", 1) + n1(390, f"{mono('link.query')}<br>= all after the ?", 0, "तोड़ता", 1, CYA, 34, 1.2) + n1(560, f"{mono('parse_qs')}<br>name → value", 0, "क़ीमत", 1) +
    n1(80, f"{mono('to')} who gets it<br>{mono('cost')} how much", 1, None, 2, YEL, 42, .1) + n1(270, f"{mono('parts[\"am\"]')} is a list:<br>{mono('[\"4999\"]', GRN)}", 1, "लिस्ट", 2) + n1(440, f"{mono('[0]')} = its first item", 1, "पहली", 2, GRN, 44) +
    n1(80, "Who? ✓", 2, "किसे", 3, GRN, 60) + n1(230, "How much? ✓", 2, "कितने", 3, GRN, 60) + n1(80, f"New: line 2, and lines 5 to 10.<br>{mono('print(text)')} is gone", 3, None, None, YEL, 38, .1) + pause(), 2))

# ---- step 3
S.append(scene("three", FL.here("light") + left("three", piece("three", 0, at("3: typing"), at("3: typing") + 10.3, CODE) + piece("three", 1, at("3: typing") + 8.6, at("3: typing") + 16, CODE, share=(0, .8)) + piece("three", 1, at("3: run") - 1.2, at("3: run") - .1, TERM, share=(.82, 1.0)) + hold(4, at("3: typing") + 16, CODE)) +
    light("three", 2, "3: sign", 6, 3) + full("three", hold(3, at("3: sign") + 5, SIGN), g(3, d=0, until=4)) +
    n1(80, f"line 2: {mono('import sign')}", 0, "साइन", 1) + n1(200, f"line 9: {mono('cost')}, a new version", 0, "बदलिए", 1) + n1(330, f"{mono('if \"am\" in parts', GRN)}<br>an amount is there → Rs 4999", 0, "रक़म", 1, GRN, 34) + n1(500, f"{mono('else \"money\"', CYA)}<br>no amount → money", 0, "मनी", 1, CYA, 34) +
    n1(80, "Both print lines away", 1, None, 2, RED, 40, .1) + n1(190, "1. the colour", 1, "रंग", 2, YEL, 42) + n1(290, "2. the big words", 1, "बड़े", 2, YEL, 42) + n1(390, "3. the small words", 1, "छोटे", 2, YEL, 42) +
    f'<div class="calm" {pop(3, "जल्दी", 4)}><p>“Hurry! Only 10 minutes!”<small>works on people</small></p><p {pop(3, "प्रोग्राम")} style="border-color:{GRN}">upi://pay … am=4999<small>a program only reads what is written</small></p></div>' + n1(80, "New: line 2, 9 and 11", 4, None, None, YEL, 44, .1) + n1(200, "Close the window with the light, then the program goes on", 4, "खिड़की", None, CYA, 36) + pause(), 3))

# ---- when it does not work
bug = lambda i, err, fix, a: f'<div class="bug" style="top:{235 + i * 146}px" {a}><b>{i + 1}</b><code>{err}</code><p>{fix}</p></div>'
S.append(scene("help", ch("IF IT DOES NOT WORK", "Five problems, five repairs") +
    bug(0, "'python' is not recognized", "Install Python again, tick <u>Add to PATH</u>, open a new terminal", pop(0, d=.3)) + bug(1, "No module named cv2", "Run <u>start_here.bat</u> again. my_shield.py stands beside photo.py", pop(0, d=.9)) + bug(2, "KeyError: 'am'", "The code has no amount: use the new line with <u>if \"am\" in parts</u>", pop(0, "सबसे")) + bug(3, "IndentationError", "Lines inside if, else, while: <u>4 spaces</u>, or once Tab", pop(0, "वजह")) +
    bug(4, "The program seems to hang", "The window with the light is open, perhaps behind VS Code", pop(1, d=.1)) + pause("Pause, take a screenshot", "bottom:auto;right:60px;top:26px"), 3))

# ---- step 4
S.append(scene("four", left("four", piece("four", 0, at("4: typing"), at("4: typing") + 4.8, CODE, share=(.25, .98)) + piece("four", 1, at("4: typing") + 4.8, at("4: typing") + 19, CODE, share=(0, .88)) + piece("four", 1, at("4: run") - 1.2, at("4: run") - .1, TERM, share=(.9, 1.0)) + hold(3, at("4: typing") + 19, CODE)) + light("four", 2, "4: sign", 5, 3) +
    img("shop_1", 1330, 60, 500, pop(0, "आशा", 1)) + n1(820, f"line 5: {mono('shop_1.png')}", 0, "बदलिए", 1) + n1(80, f"{mono('pn')} = the name in the code", 1, "पी-एन", 2) + n1(200, f"{mono('==')} means: is it the same?", 1, "आशा टी", 2, CYA) + n1(320, "yes → green", 1, "हरी", 2, GRN, 46) + n1(430, "no → red", 1, "लाल", 2, RED, 46) +
    n1(80, f"Change line 5: {mono('shop_1.png')}", 3, None, None, YEL, 36, .1) + n1(220, f"Line 11 goes. In its place: lines 11 to 14.<br>The colon {mono(':')} and 4 spaces matter", 3, "चार", None, YEL, 36) + pause(), 4))

# ---- a stranger at night
S.append(scene("fooled", f'<div class="night" {g(0, d=0, until=1)}></div>' + img("shop_1", 1330, 60, 500, g(0, d=0, until=1)) + img("shop_2", 1330, 60, 500, pop(0, "स्टिकर", 1)) +
    left("fooled", hold(0, at("4b: typing") + .2, CODE) + piece("fooled", 0, at("4b: typing") + .3, at("4b: typing") + 8, CODE, word="तस्वीर") + hold(1, at("4b: run") - .1, TERM)) + n1(820, f"line 5: {mono('shop_2.png')}", 0, "शॉप", 1) + light("fooled", 1, "4b: sign", 9, 2) +
    f'<div class="wrong" {pop(1, "है ही नहीं", 2)}>WRONG!</div>' + f'<div class="both" {g(2, d=0)}></div>' + img("shop_1", 250, 40, 560, pop(2, d=.05), "z-index:11") + img("shop_2", 1110, 40, 560, pop(2, d=.05), "z-index:11") + pause("What is wrong?", "z-index:13;right:50%;margin-right:-300px"), 4))
tab = lambda x, n, i, c: f'<div class="idc" style="left:{x}px"><p {pop(0, "नाम")}><small>pn = the name</small>{n}</p><p style="border-color:{c}" {pop(1, "आईडी")}><small>pa = the UPI ID</small><b style="color:{c}">{i}</b></p></div>'
S.append(scene("why", img("shop_1", 160, 90, 330, pop(0, d=.05)) + img("shop_2", 1050, 90, 330, pop(0, d=.05)) + tab(160, "Asha Tea Stall", "asha.tea@example", GRN) + tab(1050, "Asha Tea Stall", "quick.cash77@example", RED) +
    f'<div class="eq" {pop(0, "एक ही", 1)}>=</div><div class="eq" style="color:{RED}" {pop(1, "अलग")}>≠</div>' + f'<div class="side" style="left:520px" {pop(0, "लिखता", 1)}>✍️ Anybody can write any name</div><div class="side" style="left:520px;border-color:{GRN}" {pop(1, "जाते हैं")}>💸 The money follows the ID</div>', 4))

# ---- step 5
S.append(scene("five", FL.here("mine") + left("five", piece("five", 0, at("5: typing"), at("5: typing") + 10.4, CODE, share=(.1, .9)) + piece("five", 0, at("5: run") - 1.2, at("5: run") - .1, TERM, share=(.92, 1.0)) + piece("five", 2, at("5b: typing"), at("5b: typing") + 8.2, CODE, share=(0, 1.0)) + hold(4, at("5b: typing") + 8.2, CODE)) + light("five", 1, "5: sign", 5, 2) + light("five", 3, "5b: sign", 6, 4) +
    n1(80, f"line 5: {mono('MY_ID')}<br>your real UPI ID", 0, "माय", 1) + n1(250, "Look it up in the app where your shop’s money arrives", 0, "माय", 1, CYA, 32, 1.2) + n1(400, f"line 13:<br>{mono('if to == MY_ID:', GRN)}", 0, "मिलाइए", 1, GRN, 42) + n1(80, f"line 7: {mono('shop_1.png')}", 2, "शॉप", 3) +
    n1(80, "New: line 5<br>Changed: line 13", 4, None, None, YEL, 44, .1) + n1(270, "Test both: the right code and the wrong one", 4, "बदलनी", None, CYA, 36) + pause(), 5))

# ---- step 6
S.append(scene("six", FL.here("photo", "kind", "you") + left("six", piece("six", 0, at("6: typing"), at("6: moved"), [0, 28, 1110], share=(.2, 1.0)) + piece("six", 1, at("6: moved"), at("6: moved") + 15.6, CODE) + piece("six", 2, at("6: run") - 1.4, at("61: choose") - .6, TERM, share=(0, .2)) + piece("six", 2, at("61: choose") + .3, at("61: sign") - 1.3, BOX, share=(.22, 1.0))) +
    light("six", 3, "61: sign", 6, 4) + full("six", hold(4, at("62: sign") + 1.5, SIGN) + hold(4, at("63: sign") + 1.5, None, "असली") + hold(4, at("64: sign") + 1.5, None, "रिफ़ंड"), g(4, d=0, until=5)) +
    n1(80, f"{mono('while True:')}<br>again and again", 0, "व्हाइल", 1) + n1(250, "Select all lines below it", 0, "चुनिए", 1) + n1(370, "<b>Tab ⇥</b> once:<br>all move 4 spaces in", 0, "टैब", 1, GRN) + n1(80, f"line 8: {mono('photo.choose()')}<br>a window to choose", 1, "चूज़", 2) + n1(250, f"lines 10 to 12, the guard:<br>not {mono('upi')} → yellow light", 1, "पहरा", 2, "#ffc400") + n1(430, f"{mono('continue')} = skip the rest, next photo", 1, "कंटिन्यू", 2, CYA) +
    n1(80, "Click a photo, then Open", 2, "चुनिए", 3) + n1(200, "“Your power will be cut tonight”", 2, "बिजली", 3, RED) + n1(370, "Cancel = stop the program", 2, "चुनिए", 3, CYA, 38, 1.0) + strip("Type no PIN and no card number there", pop(3, "न पिन", 4), "#ffc400") + strip("One program, the truth of every photo", pop(4, "एक ही", 5), GRN) +
    f'<div class="whole py" {g(5, d=0)}><div class="ln">{"".join(f"{i + 1}<br>" for i in range(len(FINAL)))}</div><div>{"".join(f"<div>{NS['hi'](x) or '&nbsp;'}</div>" for x in FINAL)}</div></div>' + note(36, "17 lines, 3 empty ones", pop(5, d=.3), YEL, x=1300, w=560, size=42) + pause("Pause and compare", "z-index:13;bottom:auto;top:176px"), 6))

# ---- yours
S.append(scene("run", FL.run("run", [(0, "बिजली", "p", "electricity.png", ""), (0, "वेबसाइट", "t", "https://example.com/pay-…", "No!"), (0, "सीधे", "no", "not a UPI link", "🟡 yellow"),
    (1, "अगली", "see", "🟡", "nothing typed there"), (1, "स्टिकर", "next", "next photo", "shop_2.png"), (1, "यूपीआई", "p", "shop_2.png", ""), (1, "लिंक", "t", "upi://pay?pa=quick.cash77…", "Yes"), (1, "टुकड़े", "yes", "upi link", "quick.cash77@example"), (1, "किसी", "id", "quick.cash77@example", "No!"), (1, "लाल", "ans", "another ID", "🔴 red"),
    (2, None, "see", "🔴", "not paid"), (2, "असली", "next", "next photo", "shop_1.png"), (2, "वही", "p", "shop_1.png", ""), (2, "रास्ता", "t", "upi://pay?pa=asha.tea…", "Yes"), (2, "पर इस", "yes", "upi link", "asha.tea@example"), (2, "आईडी", "id", "asha.tea@example", "Yes"), (2, "हरी", "ans", "my own ID", "🟢 green"), (2, "हर फ़ोटो", "see", "🟢", "all right")], zoom=1.25, head="Three photos, one way", fresh="next"), 7))
S.append(scene("yours", left("yours", piece("yours", 0, at("8: typing") + .5, at("8: typing") + 9, [0, 100, 1110]) + hold(2, at("8: typing") + 9, [0, 100, 1110])) + light("yours", 1, "8: sign", 7, 2) + n1(80, "At home: Hindi words", 0, "घर", 1, YEL, 46) + n1(330, "Only line 20 changes", 0, "एक लाइन", 1, CYA, 40) + n1(210, f"{mono('\"पैसे कटेंगे: \"')} + cost", 0, "हिंदी", 1, GRN, 42) + strip("Somebody sent you a code? Take a screenshot, choose it", pop(1, "स्क्रीनशॉट", 2)) +
    n1(80, "🏪 Your shop", 2, "दुकान", None, YEL, 54) + n1(220, f"{mono('MY_ID')} = your own ID", 2, "माय", None, GRN, 42) + n1(350, "Every morning: one photo of the code on the counter", 2, "सुबह", None, CYA, 42), 7))

# ---- what it cannot see
card = lambda i, ic, t, p, a: f'<div class="sc" style="top:{240 + i * 144}px" {a}><em>{ic}</em><div><h3>{t}</h3><p>→ {p}</p></div></div>'
S.append(scene("limits", f'<div style="position:absolute;inset:0;z-index:2" {g(0, d=0, until=1)}>{ch("GOOD TO KNOW", "What the lights mean")}</div><div style="position:absolute;inset:0;z-index:2" {g(1, d=0)}>{ch("WHAT IT CANNOT SEE", "Five scams without a QR code")}</div>' + note(270, "🔴 Red = money will go out. Not always a scam", pop(0, "ठगी नहीं", 1), RED, x=120, w=1680, size=60) + note(430, "In a shop: read the name and the amount, then the PIN", pop(0, "नाम और", 1), YEL, x=120, w=1680, size=54) + note(590, "🟢 Green = the ID in MY_ID &nbsp; 🟡 Yellow = no UPI link found", pop(0, "रक़म", 1), GRN, x=120, w=1680, size=50) + note(750, "🤝 It cannot say if a person is honest", pop(0, "ईमानदार", 1), CYA, x=120, w=1680, size=54) +
    card(0, "🔔", "A payment request you do not expect", "cancel it", pop(1, "अनजान")) + card(1, "🧾", "A screenshot of a payment", "look into your own bank app", pop(1, "स्क्रीनशॉट")) + card(2, "📞", "“I sent you money by mistake”", "talk to your bank, do not pay it back yourself", pop(1, "ग़लती")) + card(3, "🎧", "A helpline number from the internet", "take the number from the bank’s app", pop(2, "हेल्पलाइन")) + card(4, "📦", "An app file in a chat (.apk)", "never open it", pop(2, "ऐप फ़ाइल")), 7))
S.append(scene("lost", f'<div class="n1930" {pop(0, "एक नौ")}>1930<small>the cyber helpline of the government</small></div>' + note(600, "2. &nbsp;Tell your bank", pop(0, "बैंक"), YEL, x=330, w=1260, size=60) + note(750, "3. &nbsp;cybercrime.gov.in", pop(0, "शिकायत"), CYA, x=330, w=1260, size=60), 7))

# ---- the proof, and your turn
S.append(scene("challenge", F.show("challenge", 0, 0, 1240, 1010, piece("challenge", 0, at("c: run") - 1.2, at("c: result") + 4, [0, 50, 1110]) + hold(1, at("c: result") + 5, None)) + light("challenge", 2, "a2: sign", 7) + img("lucky_offer", 1375, 150, 400, pop(1, "इनाम", 2)) +
    n1(80, mono("python check_me.py"), 0, "चेक", 1, YEL, 44) + n1(200, "Five codes, seven checks,<br>your own file", 0, "पाँच", 1, CYA) + n1(330, "6 ✓", 1, None, 2, GRN, 60, .1).replace("top:330px", "top:24px") + n1(790, f"{mono('upi://mandate')}<br>autopay: money can go later", 1, "मैंडेट", 2, RED, 40) +
    strip(f"{mono('if link.netloc == \"mandate\":')} red, “It can take money LATER”<br>then {mono('if to == MY_ID:')} becomes {mono('elif', GRN)} {mono('to == MY_ID:')} &nbsp;<b style='color:{GRN}'>7 of 7?</b>", pop(2, "इशारा")) + pause("Your turn", "z-index:13;bottom:auto;top:40px"), 7))

# ---- the way on
S.append(scene("outro", f'<div class="end1" {pop(0, u=1)}>A thief is always in a hurry.<br>Your program never is.<small>Show it to one person at home today</small></div>' +
    f'<div class="road" {pop(1)}><div class="stn ok"><b>🚦</b><h3>Your shield</h3><p>17 lines, on your computer</p></div><svg width="150" height="60" viewBox="0 0 150 60"><path d="M6 30H132M108 8L134 30L108 52" stroke="{YEL}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="stn"><b>📱</b><h3>A Python app</h3><p>built only on a phone, one link for everybody</p></div></div>', 7))

finish(f"""
.ask{{position:absolute;left:900px;top:130px;font:900 150px/1.05 'Inter Display',Inter;color:#fff}}.ask.two{{top:560px;font-size:110px;color:#ffd43b}}.ask.three{{left:1130px;top:830px;width:720px;font-size:44px;color:{RED};text-align:center}}
.n17{{position:absolute;left:150px;top:140px;font:900 520px/1 'Inter Display',Inter;color:#ffd43b}}.n17 small{{display:block;font:800 60px Inter;color:#fff;margin-top:20px}}
.rule{{position:absolute;top:330px;width:810px;height:380px;box-sizing:border-box;border:6px solid {RED};border-radius:34px;background:#2b1a26;display:grid;place-content:center;text-align:center;font:800 62px Inter}}.rule b{{display:block;font-size:170px;line-height:1;color:{RED}}}
.job{{position:absolute;top:320px;width:540px;height:430px;box-sizing:border-box;border:6px solid;border-radius:34px;background:#142746;text-align:center;padding-top:40px}}.job em{{font:normal 130px Inter;line-height:1.1}}.job h3{{font:800 54px JB;margin-top:16px}}.job p{{font:700 38px Inter;margin-top:16px}}
.anat{{position:absolute;inset:0 0 70px 0;z-index:9;background:#0b1424;padding:70px 90px;display:flex;flex-direction:column;gap:34px;box-sizing:border-box}}.kv{{display:flex;align-items:center;gap:34px;background:#142746;border-radius:28px;height:180px;padding:0 50px;font:700 46px Inter}}.kv code{{font:800 66px JB;font-variant-ligatures:none}}.kv b{{font:700 50px JB;color:#fff}}.kv span{{margin-left:auto;color:#b7c7de}}
.strip{{position:absolute;left:210px;right:210px;bottom:78px;z-index:12;background:#10203af5;border:5px solid;border-radius:24px;padding:10px 30px;text-align:center;font:800 44px/1.35 Inter,'Noto Sans Devanagari';box-shadow:0 20px 60px #000c}}
.calm{{position:absolute;inset:0 0 70px 0;z-index:11;background:#0b1424f7;display:flex;flex-direction:column;justify-content:center;gap:50px;padding:0 200px}}.calm p{{border-left:18px solid {RED};background:#142746;border-radius:28px;padding:44px 60px;font:800 74px Inter}}.calm small{{display:block;font:600 42px Inter;color:#b7c7de;margin-top:14px}}
.night{{position:absolute;left:1240px;right:0;top:0;bottom:70px;background:radial-gradient(420px 420px at 78% 12%,#3b4f86,#0a1022)}}.both{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10}}
.wrong{{position:absolute;left:140px;top:380px;z-index:12;transform:rotate(-9deg);font:900 150px 'Inter Display',Inter;color:#fff;background:#d8433b;border-radius:26px;padding:14px 50px;box-shadow:0 26px 80px #000c}}
.idc{{position:absolute;top:610px;width:740px}}.idc p{{background:#142746;border:5px solid #2c4570;border-radius:24px;padding:16px 32px;font:800 50px Inter;margin-bottom:22px;box-sizing:border-box}}.idc small{{display:block;font:600 30px Inter;color:#b7c7de}}.idc b{{font:800 46px JB}}
.eq{{position:absolute;left:0;right:0;top:700px;text-align:center;font:900 130px Inter;color:{GRN};width:1950px}}.side{{position:absolute;top:190px;width:480px;background:#10203a;border-left:14px solid #ffd43b;border-radius:20px;padding:30px 34px;font:800 48px/1.3 Inter}}
.sc{{position:absolute;left:120px;width:1680px;height:130px;box-sizing:border-box;background:#142746;border:4px solid #2c4570;border-radius:26px;display:flex;align-items:center;gap:36px;padding:0 40px}}.sc em{{font:normal 74px Inter}}.sc h3{{font:800 46px Inter}}.sc p{{font:700 38px Inter;color:{GRN};margin-top:4px}}
.n1930{{position:absolute;left:0;right:0;top:70px;text-align:center;font:900 380px/1 'Inter Display',Inter;color:#ffd43b}}.n1930 small{{display:block;font:800 50px Inter;color:#fff;margin-top:14px}}
.whole.py{{width:1920px!important;font-size:33px!important;line-height:42px!important;padding:30px 60px!important;z-index:10}}.note{{z-index:8}}.whole~.note{{z-index:12}}""")
