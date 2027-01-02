#!/usr/bin/env python3
"""Builds templates/pfa_jarvis_control.html, "Jarvis opens apps, files and songs", version 2: one real film of a Windows screen (studio/film/pfa_jarvis_control). Jarvis answers with his own voice, and every window was opened by the student's do(...).
Look of its own: two alphabets that meet in one sound, and the red hand that stops him."""
import re as re_
from pathlib import Path

VID, NAMES = "pfa_jarvis_control", ["One app", "A list", "Your voice", "Say no", "Files", "By sound"]
exec((Path(__file__).resolve().parent / "film_page.py").read_text(encoding="utf-8"))
KIT = HERE.parent / "projects/jarvis-control/build_it"
FINAL = (KIT / "steps/step6_sound.py").read_text(encoding="utf-8").rstrip("\n").split("\n")
assert sum(1 for x in FINAL if x.strip()) + 3 == 22 and F.log["final_code"].strip() == "\n".join(FINAL).strip()
ALL, CODE, FACE, TERM = [0, 0, 1920], [0, 62, 1160], [1100, 370, 820], [0, 486, 900]
LEAD = 1.2                                                     # cut_hands.py puts this silence before every answer

left = lambda sid, keys, a="", more="", h=820: F.show(sid, 0, 0, 1240, h, keys, a, more)
full = lambda sid, keys, a="", more="": F.show(sid, 0, 0, 1920, 1010, keys, a, "z-index:7;" + more)
n1 = lambda y, t, s, w=None, u=None, c=YEL, size=40, d=None: note(y, t, pop(s, w, u, d), c, x=1272, w=616, size=size)
ask = lambda sid, line, k, z=ALL: [(line, None, 0, at(f"{k}: question"), at(f"{k}: question ends") + .3, 1, z)]


def answer(line, k, z=None, more=0.0):
    """First the waiting, fast and with its real length, then his answer at real speed."""
    a, b = at(f"{k}: question ends"), at(f"{k}: answers") - .1
    return [(line, None, 0, a, b, (b - a) / (LEAD - .05), z, f"{b - a:.0f} seconds"), (line, None, LEAD, b, at(f"{k}: answered") + 1.5 + more, 1, None)]


talk = lambda sid, line, k, z=ALL, more=0.0: ask(sid, line, k, z) + answer(line + 1, k, None, more)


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
    for y in range(780, 30, -10):
        if all(150 + .6 * px * len(t) < 1240 for i, t in enumerate(x) if y - high < top + i * high < y + 180):
            return pause("Pause and type", f"z-index:13;bottom:auto;right:60px;top:{y}px")
    return pause("Pause and type", "z-index:13")
st = lambda n: "steps/" + next(p.name for p in (KIT / "steps").glob(f"step{n}_*.py"))
PT = pause("Pause and type", "z-index:13")

FL = flow_.Flow(SAY, {"you": (200, 300, "🗣️", "You", "one sentence", YEL), "ears": (600, 300, "👂", "Ears", "Hindi letters", "#8fb4ff"), "jar": (1010, 300, "🤖", "Jarvis", "my_jarvis.py", "#b79bff"), "hands": (1010, 620, "✋", "Hands", "my_hands.py", "#58c17c"), "apps": (600, 800, "📋", "Your apps", "the list APPS", "#ff9d6b"), "files": (1430, 800, "📁", "Your files", "by their sound", "#7ee7ff"), "mouth": (1430, 300, "🔊", "Mouth", "says what he did", "#ff8f8f")},
    {"a": ("you", "ears", 0), "b": ("ears", "jar", 0), "c": ("jar", "hands", 0), "d": ("hands", "apps", .1), "e": ("hands", "files", -.1), "f": ("jar", "mouth", 0)}, size=(300, 185))

# ---- the opening: he does the opposite
S.append(scene("hook", full("hook", talk("hook", 0, "3b") + piece("hook", 2, at("3b: answered"), at("3b: answered") + 5, ALL, share=(0, .3)) + piece("hook", 2, at("a3: question ends"), at("a3: answered"), ALL, "ऐप", share=(0, .4)), g(0, d=0)) +
    f'<div class="order" {g(0, d=.1, until=2)}>“Do <b>NOT</b> open Notepad”</div><div class="stamp" {pop(1, d=LEAD, u=2)}>He opened it!</div>' + f'<div class="order" {pop(2, "हाथ")}>Today: hands for Jarvis, and <b>a stop</b></div>'))
S.append(INTRO)
S.append(scene("live", full("live", talk("live", 0, "a1") + hold(2, at("a1: answered") + 2, ALL), g(0, d=0)) + f'<div class="pair" {pop(2, "अंग्रेज़ी")}><span>the file<b>Resume.pdf</b></span><i>?</i><span>he heard<b>{[x["text"] for e in F.log["events"] if e["name"] == "a1: answered" for x in e["said"] if x["who"] == "You"][0]}</b></span></div>' + f'<div class="order" style="top:auto;bottom:100px" {pop(2, "बाईस")}>You type it: <b>22 lines</b></div>'))

need = lambda y, ic, t, p, a: f'<div class="need" style="top:{y}px;z-index:11" {a}><span>{ic}</span><div>{t}<small>{p}</small></div></div>'
S.append(scene("ready", full("ready", piece("ready", 0, at("0: folder") - .5, at("0: folder") + 3, ALL, "ज़िप", share=(0, .2)) + piece("ready", 0, at("0: start"), at("0: ready") + 1, ALL, "स्टार्ट", share=(0, .5)), g(0, w="ज़िप", until=1)) + need(90, "🐍", "Python 3.12 and VS Code", "free. In the Python setup tick “Add python.exe to PATH”", g(0, w="पाइथन", until=1, fx="pop")) +
    note(880, "ZIP: link in the description, then Extract All. First start: about 600 MB", g(0, w="ज़िप", until=1, fx="pop"), CYA, x=40, w=1400, size=36) +
    f'<div class="two7" {g(1, d=0, until=2)}><div {pop(1, "जार्विस")}><em>🤖</em><h3>You have built Jarvis?</h3><p>Copy your own <b>my_jarvis.py</b><br>into the folder build_it</p></div><div {pop(1, "छोटा")}><em>⏰</em><h3>Not yet?</h3><p>A small <b>my_jarvis.py</b> is there.<br>It knows the time, no AI</p></div></div>' +
    full("ready", piece("ready", 2, at("1n: run") - 1.5, at("1n: run") + 3.5, ALL), g(2, d=0)) + note(90, "📂 File › Open Folder: build_it<br>(in this video it is called hands)", pop(2, "बिल्ड"), YEL, x=640, w=1180, size=44) + note(250, f"New File: {mono('my_hands.py')}", pop(2, "माय"), CYA, x=640, w=1180, size=44)))

# ---- step 1
S.append(scene("one", left("one", piece("one", 0, at("1: typing"), at("1: typed"), CODE)) + full("one", piece("one", 1, at("1: run") - 1, at("1: window"), ALL, share=(0, .55)) + piece("one", 1, at("1: window"), at("1: seen") + 2, None, share=(.55, .95)), g(1, d=0)) + n1(60, f"{mono('import os')}<br>talks to the computer", 0, "इम्पोर्ट", 1, CYA) + n1(240, f"{mono('os.startfile')}<br>= a double click", 0, "डबल", 1, YEL) + n1(420, "Mac, Linux: READ_ME_FIRST", 0, "खोलो", 1, "#7d93b5", 36) + note(330, "Ctrl + S, then Terminal › New Terminal", pop(1, "सेव"), CYA, x=1130, w=740, size=36) +
    note(60, mono("python my_hands.py"), pop(1, "पाइथन"), YEL, x=1130, w=740, size=44) + note(180, "Notepad is open ✓", pop(1, "खुल"), GRN, x=1130, w=740, size=52) + typing("one", 1, st(1)) + PT_(st(1)), 1))
S.append(scene("flow", FL.map("flow", [(0, "आप", ["you"], []), (0, "कान", ["ears"], ["a"]), (0, "जार्विस", ["jar"], ["b"]), (0, "हाथों", ["hands"], ["c"]), (1, "सूची", ["apps"], ["d"]), (1, "फ़ाइलों", ["files"], ["e"]), (1, "मुँह", ["mouth"], ["f"])]), 1))

# ---- step 2
T2, T2E = at("2: typing"), at("2: typed")
S.append(scene("two", FL.here("hands", "apps") + left("two", piece("two", 0, T2, T2 + (T2E - T2) * .42, CODE) + piece("two", 1, T2 + (T2E - T2) * .42, T2E, CODE)) + full("two", piece("two", 2, at("2: run") - 1, at("2: window"), ALL, share=(0, .5)) + piece("two", 2, at("2: window"), at("2: seen") + 2, None, share=(.5, .95)), g(2, d=0)) +
    n1(60, "left: the word you say", 0, "बाईं", 1, YEL, 42) + n1(170, "right: the real name of the app", 0, "दाईं", 1, CYA, 42) + n1(340, "copy Hindi from words.txt", 0, "कॉपी", 1, "#7d93b5", 38) + n1(60, f"{mono('def do(text):')}<br>the sentence goes in", 1, "डू", 2, GRN) + n1(240, f"{mono('if name in text:')}<br>is the word in it?", 1, "वाक्य में", 2, YEL) + n1(420, f"{mono('return')}<br>the answer comes back", 1, "रिटर्न", 2, CYA) +
    note(60, "a test without a microphone", pop(2, "माइक"), YEL, x=1130, w=740, size=44) + note(180, "Paint is open ✓", pop(2, "पेंट खुल"), GRN, x=1130, w=740, size=52) + typing("two", 2, st(2), st(1)) + PT_(st(2)), 2))

# ---- step 3
S.append(scene("three", FL.here("ears", "jar", "hands") + left("three", piece("three", 0, at("3: typing"), at("3: typed"), CODE, share=(0, .4)) + piece("three", 0, at("3j: typing"), at("3j: typing") + (at("3j: typed") - at("3j: typing")) * .4, CODE, "ऊपर", share=(0, .28)) + piece("three", 1, at("3j: typing") + (at("3j: typed") - at("3j: typing")) * .4, at("3j: typed"), CODE, share=(0, .7))) +
    full("three", piece("three", 2, at("3: run") - 1, at("3: listens"), ALL) + talk("three", 3, "3a") + hold(5, at("3a: answered") + 1.5, ALL), g(2, d=0)) + n1(60, f"delete the line<br>{mono('print(do(...))')}", 0, "हटाइए", 1, RED) + n1(240, f"{mono('code my_jarvis.py')}<br>opens the other file", 0, "खोलिए", 1, YEL) + n1(420, mono("import my_hands"), 0, "इम्पोर्ट", 1, GRN, 44) + n1(60, f"{mono('my_hands.do(text)')}<br>first ask the hands", 1, "हाथों", 2, GRN) + n1(240, f"{mono('or')}<br>nothing came back? Then this", 1, "ऑर", 2, YEL) + n1(420, f"{mono('ears.HINT')}<br>what you will often say.<br>Without it: नोटपेट", 1, "हिंट", 2, CYA) +
    note(60, mono("python my_jarvis.py"), pop(2, d=.2, u=3), YEL, x=1130, w=740, size=42) + note(60, "By your own voice ✓", pop(5, d=.1), GRN, x=1130, w=740, size=52) + listing("steps/my_jarvis_with_hands.py", g(5, d=round(LEN["three", 5] - .3, 2)), "my_jarvis.py", more="width:1920px!important") + PT, 3))

# ---- he does the opposite: why?
S.append(scene("stuck", full("stuck", talk("stuck", 0, "3b") + hold(2, at("3b: answered") + 1, [1130, 600, 770]) + hold(2, at("3b: answered") + 1, ALL, "पर हमारा", 0), g(0, d=0)) + f'<div class="order" {g(0, d=.1, until=2)}>“Do <b>NOT</b> open Notepad”</div>' + note(60, "He heard मत. The ears are fine", pop(2, "साफ़", 3), GRN, x=60, w=980, size=48) +
    f'<div class="see" {pop(2, "कोड")}><p>जार्विस <u>नोटपैड</u> मत खोलो</p><code>if name in text:</code><small>Is “नोटपैड” in it? Yes! That is all he asks</small></div>' + pause("Pause and think", "z-index:13"), 3))

# ---- step 4
T4, T4E = at("4: typing"), at("4: typed")
S.append(scene("four", FL.here("hands") + left("four", piece("four", 0, T4, T4 + (T4E - T4) * .33, CODE) + piece("four", 1, T4 + (T4E - T4) * .33, T4E, CODE, share=(0, .7))) + full("four", talk("four", 2, "4a") + hold(4, at("4a: answered") + 1.5, ALL), g(2, d=0)) +
    n1(60, f"{mono('OPEN')}<br>open, show, play", 0, "ओपन", 1, GRN) + n1(240, f"{mono('NO')}<br>मत, नहीं", 0, "नो,", 1, RED) + n1(60, "1. No opening word?<br>" + mono("return None"), 1, "खोलने", 2, GRN) + n1(240, "2. मत or नहीं?<br>Open nothing", 1, "मत या", 2, RED) + n1(420, f"{mono('text.split()')}<br>whole words: the मत in<br>क़िस्मत does not count", 1, "स्प्लिट", 2, CYA, 38) +
    note(60, "He stops ✓", pop(3, d=LEAD), GRN, x=1130, w=740, size=56) + f'<div class="rule" {pop(4, "पहले")}><b>1</b> Is there a “no”? <b>2</b> Then the hands move</div>' + typing("four", 4, st(4), st(3)) + PT_(st(4)), 4))

# ---- step 5
T5, T5E = at("5: typing"), at("5: typed")
S.append(scene("five", FL.here("files") + left("five", piece("five", 0, T5, T5 + (T5E - T5) * .2, CODE) + piece("five", 1, T5 + (T5E - T5) * .2, T5E, CODE, share=(0, .8))) + full("five", talk("five", 2, "5a"), g(2, d=0)) +
    n1(60, f"{mono('my_files')}, ready to use<br>Documents, Downloads,<br>Desktop, Music", 0, "माय", 1, CYA, 38) + n1(290, "the newest file first", 0, "नई", 1, YEL) + n1(400, "never a program (.exe)", 0, "पहले", 1, RED) + n1(60, f"{mono('for file in …')}<br>every file, one by one", 1, "लूप", 2, CYA) + n1(240, f"{mono('file.stem')}<br>Resume, without .pdf", 1, "स्टेम", 2, YEL) + n1(420, "the same four lines<br>as for the apps", 1, "खोल", 2, GRN) + note(60, "Not found?!", pop(3, d=LEAD), RED, x=1130, w=740, size=60), 5))

# ---- two alphabets, one sound
S.append(scene("why", f'<div class="alph"><div class="al" {pop(0, "हिंदी")}><small>Jarvis wrote</small><b>रिज़्यूमे</b></div><div class="al r" {pop(0, "अंग्रेज़ी")}><small>the file is called</small><b>Resume</b></div><div class="eq" {g(0, w="अक्षर एक", until=1, fx="pop")}>0 letters are the same</div><svg class="wave" viewBox="0 0 1600 200" width="1600" height="200" {pop(1, "आवाज़ एक")}><path d="M0 100 Q50 0 100 100 T200 100 T300 100 T400 100 T500 100 T600 100 T700 100 T800 100 T900 100 T1000 100 T1100 100 T1200 100 T1300 100 T1400 100 T1500 100 T1600 100" fill="none" stroke="{YEL}" stroke-width="14" stroke-linecap="round"/></svg><div class="sk" {pop(1, "र, ज़")}>र ज़ म</div><div class="sk r" {pop(1, "आर")}>r s m</div><div class="eq ok" {pop(1, "एस, एम")}>the same sound ✓</div></div>', 5))

# ---- step 6
S.append(scene("six", FL.here("files") + left("six", piece("six", 0, at("6: typing"), at("6: typed"), CODE)) + full("six", talk("six", 1, "6a") + talk("six", 3, "6b", more=3.5) + hold(5, at("6b: answered") + 3, ALL), g(1, d=0)) + n1(60, f"{mono('import sounds')}<br>ready to use", 0, "साउंड्स", 1, CYA) + n1(240, "two lines with if change", 0, "दोनों इफ़", 1, YEL) + n1(360, f"{mono('sounds.same(')}<br>{mono('text, file.stem)')}<br>the same sound?", 0, "सेम", 1, GRN) +
    note(60, "Resume.pdf ✓", pop(2, d=LEAD, u=3), GRN, x=1130, w=740, size=56) + note(60, "Barish.wav ✓ a song is a file, too", pop(4, d=LEAD), GRN, x=1130, w=740, size=46) + typing("six", 5, st(6), st(5)) + PT_(st(6)), 6))
S.append(scene("check", FL.here("hands") + left("check", piece("check", 0, at("c: run") - .2, at("c: result") + .5, [0, 50, 980]) + hold(1, at("c: result") + 3, [0, 50, 980]), h=1010) + n1(60, mono("python check_me.py"), 0, "चेक", None, YEL, 46) + n1(190, "13 sentences.<br>Nothing is really opened", 0, "तेरह", None, CYA, 44) + n1(480, "6 of 7: your hands<br>are right", 1, "छह", None, GRN, 50) + n1(660, "7 = your challenge", 1, "सातवाँ", None, YEL, 46), 6))

bug = lambda i, err, fix, a: f'<div class="bug" style="top:{235 + i * 146}px" {a}><b>{i + 1}</b><code>{err}</code><p>{fix}</p></div>'
S.append(scene("help", ch("IF IT DOES NOT WORK", "First: what did he hear?") + bug(0, "यह मुझे अभी नहीं आता", "Look into his window. Say <u>खोलो, दिखाओ</u> or <u>चलाओ</u>", pop(0, "सुना")) + bug(1, "No module named 'my_hands'", "Save the file. It must be <u>next to my_jarvis.py</u>", pop(0, "माय")) + bug(2, "FileNotFoundError: 'calc.exe'", "Windows key + R: <u>try the name</u> there first", pop(0, "सेव")) +
    bug(3, "IndentationError", "Mark the lines inside def, for and if, <u>press Tab</u>", pop(0, "सूची")) + bug(4, "He stays on Listening", "Settings › Privacy › Microphone: <u>allow desktop apps</u>", pop(0, "फ़ोटो")) + pause("Pause, take a screenshot", "bottom:auto;right:60px;top:26px"), 6))
S.append(scene("run", FL.run("run", [(0, "बिजली", "a", "🎙️ sound", "listens"), (0, "लिखा", "b", "बिजली का बिल दिखाओ", "not the time"), (1, "हाथों", "c", "do(text)", "दिखाओ ✓ no मत"), (1, "ऐप", "d", "बिजली?", "not in APPS"), (1, "आवाज़", "e", "b·s·l = b·s·l", "Bijli_Bill_January"), (2, "मुँह", "f", "मिल गया", "he tells you")], head="One command, from the inside"), 6))

card = lambda i, ic, t, p, a: f'<div class="sc" style="top:{270 + i * 210}px" {a}><em>{ic}</em><div><h3>{t}</h3><p>→ {p}</p></div></div>'
S.append(scene("safe", ch("HE ONLY OPENS", "What he can never do") + card(0, "🚫", "Delete, send, switch off", "there is no such line in the code", pop(0, "डिलीट")) + card(1, "📋", "Start any program", "only what stands in your list APPS", pop(0, "प्रोग्राम")) + card(2, "🎙️", "A wrong file? Say one more word", "and close his window: then the microphone is off", pop(1, "शब्द")), 6))
S.append(scene("own", ch("MAKE IT YOURS", "One new word, one new thing") + f'<pre class="add" {pop(0, "स्कूल")}>APPS = {{<i>"नोटपैड"</i>: <i>"notepad.exe"</i>, …\n        <b>"स्कूल": "https://your-school.example"</b>}}</pre>' + f'<div class="shops"><span {pop(0, "दुकान")}>🏪 bill, rate list</span><span {pop(0, "दादी")}>👵 her bhajans</span></div>' +
    f'<div class="aij" {g(1, d=0)}><h3>In the Jarvis with AI, below else:</h3><pre>answer = <b>my_hands.do(text)</b>\n<b>if not answer:</b>\n    talk = [ … ]      <small># the AI, as before</small></pre><p>steps › my_ai_jarvis_with_hands.py</p></div>', 6))
S.append(scene("challenge", full("challenge", piece("challenge", 0, at("6e: question") - 1.5, at("6e: question"), ALL) + talk("challenge", 1, "6e") + hold(3, at("6e: answered") + 1, ALL), g(0, d=0)) + f'<div class="chx" {pop(3, "बताता")}><h3>Your turn: the truth</h3><p>now: यह मुझे अभी नहीं आता।</p><p class="ok">better: “I did not find it”</p><small {pop(3, "हिंट")}>One line, when both loops are over</small></div>' + pause("Your turn", "z-index:13;bottom:auto;right:60px;top:40px"), 6))
S.append(scene("outro", f'<div class="end1" {pop(0, u=1)}>Giving hands is easy.<small>The real work: when must they stay still?</small></div>' +
    f'<div class="road" {pop(1)}><div class="stn ok"><b>✋</b><h3>Jarvis with hands</h3><p>apps, files, songs, and a stop</p></div><svg width="150" height="60" viewBox="0 0 150 60"><path d="M6 30H132M108 8L134 30L108 52" stroke="{YEL}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="stn"><b>🏪</b><h3>A real shop</h3><p>Python sorts every enquiry</p></div></div>', 6))

finish(f"""
.note{{z-index:9}}.sc{{position:absolute;left:120px;width:1680px;height:180px;box-sizing:border-box;background:#142746;border:4px solid #2c4570;border-radius:26px;display:flex;align-items:center;gap:36px;padding:0 40px}}.sc em{{font:normal 84px Inter}}.sc h3{{font:800 52px Inter}}.sc p{{font:600 44px Inter;color:#b7c7de}}.whole.py.small{{font-size:var(--px)!important;line-height:34px!important;padding:18px 50px!important}}
.order{{position:absolute;left:60px;top:900px;z-index:12;background:#10203af8;border:6px solid {YEL};border-radius:28px;padding:16px 40px;font:800 50px Inter}}.order b{{color:{YEL}}}
.stamp{{position:absolute;left:1180px;top:110px;z-index:12;background:{RED};color:#2a0c0c;font:900 84px 'Inter Display',Inter;border-radius:24px;padding:20px 50px;rotate:-4deg;box-shadow:0 24px 70px #000b}}
.pair{{position:absolute;left:1120px;top:50px;width:760px;z-index:12;display:flex;align-items:center;gap:20px;background:#10203af8;border:5px solid {CYA};border-radius:28px;padding:22px 26px;box-sizing:border-box}}.pair span{{flex:1;font:600 32px Inter;color:#b7c7de}}.pair b{{display:block;font:800 40px/1.25 Inter,'Noto Sans Devanagari';color:#fff;margin-top:8px}}.pair i{{font:900 90px Inter;color:{YEL}}}
.two7{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10}}.two7>div{{position:absolute;left:110px;top:140px;width:820px;height:640px;box-sizing:border-box;border:6px solid {GRN};border-radius:36px;background:#142746;text-align:center;padding-top:40px}}.two7>div+div{{left:990px;border-color:{YEL}}}.two7 em{{font:normal 170px Inter;line-height:1.2}}.two7 h3{{font:800 60px Inter;margin-top:20px}}.two7 p{{font:600 44px/1.5 Inter;color:#dbe6f5;margin-top:24px}}.two7 b{{font-family:JB;color:{YEL}}}
.see{{position:absolute;left:60px;top:190px;width:980px;box-sizing:border-box;z-index:12;background:#10203af8;border:6px solid {YEL};border-radius:30px;padding:36px 46px;text-align:center}}.see p{{font:700 66px 'Noto Sans Devanagari'}}.see u{{background:{YEL};color:{INK};text-decoration:none;border-radius:14px;padding:0 16px}}.see code{{display:block;font:700 54px JB;color:{CYA};margin:26px 0;font-variant-ligatures:none}}.see small{{font:700 40px Inter,'Noto Sans Devanagari'}}
.rule{{position:absolute;left:60px;top:890px;z-index:12;background:#10203af8;border:6px solid {GRN};border-radius:28px;padding:18px 40px;font:800 48px Inter}}.rule b{{display:inline-grid;place-items:center;width:64px;height:64px;border-radius:50%;background:{GRN};color:{INK};margin:0 14px 0 24px}}
.alph{{position:absolute;inset:0 0 70px 0;background:#0b1424}}.al{{position:absolute;left:160px;top:110px;width:700px;text-align:center}}.al.r{{left:1060px}}.al small{{display:block;font:700 44px Inter;color:#b7c7de}}.al b{{display:block;font:900 170px/1.4 'Noto Sans Devanagari',Inter;color:{CYA}}}.al.r b{{color:{YEL}}}.eq{{position:absolute;left:0;right:0;top:500px;text-align:center;font:900 90px Inter;color:{RED}}}.eq.ok{{top:810px;color:{GRN}}}.wave{{position:absolute;left:160px;top:430px}}.sk{{position:absolute;left:160px;top:620px;width:700px;text-align:center;font:900 130px 'Noto Sans Devanagari',JB;color:#fff}}.sk.r{{left:1060px;font-family:JB}}
.add{{position:absolute;left:120px;right:120px;top:290px;background:#181818;border-radius:28px;padding:44px 50px;font:700 50px/1.7 JB,'Noto Sans Devanagari';font-variant-ligatures:none;white-space:pre}}.add i{{color:#ce9178;font-style:normal}}.add b{{color:{INK};background:{GRN};border-radius:12px;padding:4px 14px}}
.shops{{position:absolute;left:120px;right:120px;top:640px;display:flex;gap:40px}}.shops span{{flex:1;background:#142746;border:5px solid #2c4570;border-radius:28px;padding:36px;text-align:center;font:800 56px Inter}}
.aij{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10;padding:110px 160px}}.aij h3{{font:800 64px Inter}}.aij pre{{background:#181818;border-radius:28px;padding:50px;margin-top:50px;font:700 54px/1.7 JB;font-variant-ligatures:none}}.aij b{{color:{GRN}}}.aij pre small{{color:#7d93b5;font-size:40px}}.aij p{{font:700 48px JB;color:{YEL};margin-top:50px}}
.chx{{position:absolute;left:60px;top:110px;width:1000px;box-sizing:border-box;z-index:12;background:#10203af8;border:6px solid {YEL};border-radius:34px;padding:40px 50px}}.chx h3{{font:900 66px Inter;color:{YEL}}}.chx p{{font:700 48px/1.4 Inter,'Noto Sans Devanagari';margin-top:26px;color:#dbe6f5}}.chx .ok{{color:{GRN}}}.chx small{{display:block;font:700 42px Inter;margin-top:30px;color:{CYA}}}
.whole.py:not(.small){{font-size:var(--px)!important;line-height:39px!important;padding:26px 50px!important}}.whole.py i{{font-style:normal}}.pS{{color:#ce9178}}.pK{{color:#c586c0}}.pN{{color:#b5cea8}}.whole.py .nw{{background:#58c17c2e;box-shadow:-14px 0 0 #58c17c,14px 0 0 #58c17c2e}}
""")
