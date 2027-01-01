#!/usr/bin/env python3
"""Builds templates/pfa_jarvis.html, "Build Jarvis with me". Nearly the whole video is one real screen film (studio/film/pfa_jarvis): an empty file, every line typed,
every run real, Jarvis's real voice. Drawings only for the plan, the two pairs of ears, the limits and the way on. Waiting time carries its real seconds."""
import html
import json
import re
from pathlib import Path

import flow as flow_
from film import FILMCSS, FILMJS, Film

HERE = Path(__file__).resolve().parent
VID, PRO = "pfa_jarvis", HERE.parent / "projects/jarvis-hindi/build_it"
src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, ch, g, hi, INTRO, LIVEJS = (NS[k] for k in ("CSS", "ch", "g", "hi", "INTRO", "LIVEJS"))
SPEC = json.loads((HERE / f"specs/{VID}.json").read_text(encoding="utf-8"))
val = lambda x: x if isinstance(x, str) else next(iter(x.values()))
SAY = {s["id"]: [val(x) for x in s["say"]] for s in SPEC["scenes"]}
F = Film(VID, SAY)
ANS = F.log["answers"]
RED, GRN, YEL, CYA, INK = "#ff8f8f", "#58c17c", "#ffd43b", "#7ee7ff", "#13213a"
STEP6 = (PRO / "steps/step6_thinks.py").read_text(encoding="utf-8").rstrip("\n").split("\n")
assert len([x for x in STEP6 if x.strip()]) == 24 and F.log["final_code"].strip() == (PRO / "steps/step7_your_own.py").read_text(encoding="utf-8").strip()
S = []

# ---- the parts of the screen: [left, top, width]
CODE, LOW, FACE, ALL = [0, 28, 1290], [0, 120, 1290], [710, 376, 1210], [0, 18, 1920]
TERM, BIG, CHECK = [0, 522, 960], [0, 66, 1060], [0, 66, 1250]
H = 1010
at = F.at
NAMES = ["Speaks", "Hears", "Tells time", "Repair", "Opens", "Thinks", "Yours"]


def bar(on=0):
    """The way through the lesson. It also covers the Windows bar of the rented computer."""
    return '<div class="way">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 < on else ""}"><b>{"✓" if i + 1 < on else i + 1}</b>{n}</span>' for i, n in enumerate(NAMES)) + "</div>"


def wait(k):
    """Seconds between the end of the question and the first word of the answer, as filmed."""
    return at(f"{k}: Jarvis starts to speak") - at(f"{k}: question ends")


def ask(line, k, z=FACE):
    return [(line, None, 0, at(f"{k}: question"), at(f"{k}: question ends") + .4, 1, z)]


def answer(line, k, z=None):
    """First the waiting, fast and with its real length, then the answer at real speed."""
    lead, end, sp = ANS[k]["lead"], at(f"{k}: question ends"), at(f"{k}: Jarvis starts to speak") - .5
    return [(line, None, 0, end, sp, (sp - end) / (lead - .1), z, f"{wait(k):.0f} seconds"), (line, None, lead, sp, at(f"{k}: Jarvis has spoken") + 1.2, 1, None)]


def piece(line, a, b, sec, z=None, word=None, d=0.0):
    """Film from second a to b, shown in sec seconds."""
    return [(line, word, d, a, b, max(.05, (b - a) / sec), z)]


hold = lambda line, t, z=None, word=None, d=0.0: [(line, word, d, t, t, 1, z)]
scene = lambda sid, body, on=0, bg="": f'<section class="scene" data-scene="{sid}">{bg}{body}{bar(on)}</section>'
full = lambda sid, keys: F.show(sid, 0, 0, 1920, H, sorted(keys, key=lambda k: k[0]), "")
note = lambda x, y, t, a, c=YEL, w=0, size=36: f'<div class="note" style="left:{x}px;top:{y}px;{f"width:{w}px;" if w else ""}border-color:{c};font-size:{size}px" {a}>{t}</div>'
mono = lambda t, c="#fff": f'<span style="font-family:JB,Noto Sans Devanagari;color:{c};font-variant-ligatures:none">{html.escape(t)}</span>'
pause = lambda t="Pause and type", more="": f'<div class="pause" style="{more}" data-live="pause"><svg viewBox="0 0 120 120" width="120" height="120"><circle cx="60" cy="60" r="50" fill="none" stroke="#ffffff30" stroke-width="12"/><circle class="arc" cx="60" cy="60" r="50" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round" stroke-dasharray="314" transform="rotate(-90 60 60)"/><rect x="42" y="38" width="12" height="44" rx="4" fill="{INK}"/><rect x="66" y="38" width="12" height="44" rx="4" fill="{INK}"/></svg><div>{t}<small>then press play</small></div></div>'
ring = lambda x, y, w, h, a: f'<div class="ring" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {a}></div>'
# where line n of the editor stands on the screen, for a part z and the first visible line
row = lambda n, z=CODE, top=1: (86 + (n - top) * 40.5 - 19.5 - z[1]) * 1920 / z[2]

# ---- the opening: the finished Jarvis answers
# ---- the complete flow: the map after the first step, the small map at the steps, two real questions through the map
FL = flow_.Flow(SAY, {"you": (190, 510, "🧍", "You", "speak Hindi", "#7d93b5"), "ears": (560, 215, "👂", "Ears", "voice to text", CYA), "py": (1080, 215, "🐍", "Python", "do I know this?", YEL), "clock": (700, 510, "🕒", "Clock", "the exact time", GRN), "web": (1100, 510, "🌐", "Browser", "opens YouTube", GRN), "ai": (1500, 510, "🧠", "AI", "Gemma, on this PC", RED), "mouth": (1100, 810, "🔊", "Mouth", "text to voice", CYA)},
    {"talk": ("you", "ears", 0), "text": ("ears", "py", 0), "time": ("py", "clock", 0), "open": ("py", "web", 0), "think": ("py", "ai", 0), "a1": ("clock", "mouth", 0), "a2": ("web", "mouth", 0), "a3": ("ai", "mouth", 0), "say": ("mouth", "you", 50)}, size=(300, 186))

S.append(scene("hook", full("hook", ask(0, "y", ALL) + answer(1, "y") + [(2, None, 0, at("y: page") - .6, at("y: page") + 1.5, 1, [0, 18, 1000]), (2, "तो मैंने", -.2, at("off: offline") + .3, at("off: offline") + 5, 1.6, BIG), (2, "क्या यह", -.1, at("6: question") + .3, at("6: question") + 3.6, 1, FACE)] + hold(3, at("5: saved") - 1, [0, 28, 1500])) +
    note(60, 830, "My own Jarvis, in Hindi", g(0, d=.15, fx="pop", until=2), YEL, size=52) +
    f'<div class="off" {g(2, w="इंटरनेट ही", fx="pop", until=3)}>🔌 INTERNET OFF</div>' + note(60, 130, "Will he still answer?", g(2, w="क्या यह", fx="pop", until=3), YEL, 520, 54) +
    f'<div style="position:absolute;inset:0 0 70px 0;background:#0b1424cc;z-index:5" {g(3)}></div>' + f'<div class="big19" {g(3, w="चौबीस", fx="pop")}>24<small>lines of code</small></div>' +
    "".join(note(1330, 170 + i * 150, t, g(3, w=w, fx="pop"), c, 520, 44) for i, (t, w, c) in enumerate((("₹0", "न पैसे", GRN), ("No API key", "न एपीआई", CYA), ("Start: an empty file", "ख़ाली", YEL), ("You type it yourself", "ख़ुद", YEL))))).replace(bar(0), '<div class="way"></div>'))
S.append(INTRO)

# ---- what is ready, and what you write
part = lambda x, w, ic, name, t, c, a, more="": f'<div class="part" style="left:{x}px;width:{w}px;border-color:{c};{more}" {a}><div style="font-size:120px;line-height:1.1">{ic}</div><h3 style="color:{c}">{name}</h3><p>{t}</p></div>'
go = lambda x, a: f'<svg style="position:absolute;left:{x}px;top:470px" width="90" height="80" viewBox="0 0 90 80" {a}><path d="M6 40H76M48 10L78 40L48 70" stroke="{YEL}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
S.append(scene("plan", ch("THE PLAN", "Listen, understand, speak") +
    part(60, 430, "🎧", "ears.py", "speech becomes text", CYA, g(0, w="सुनो", fx="pop")) + go(505, g(0, w="समझो", fx="pop")) +
    part(610, 700, "🧠", "my_jarvis.py", "what to understand, what to answer", YEL, g(0, w="समझो", fx="pop"), "background:#2a2a16;") + go(1325, g(0, w="बोलो", fx="pop")) +
    part(1430, 430, "🗣️", "mouth.py", "text becomes a voice", GRN, g(0, w="बोलो", fx="pop")) +
    note(110, 640, "✓ ready for you", g(0, w="तैयार", fx="pop"), CYA, size=40) + note(1480, 640, "✓ ready for you", g(0, w="तैयार", d=.2, fx="pop"), GRN, size=40) +
    note(700, 640, "✍️ you write this: 24 lines", g(0, w="वो आप", fx="pop"), YEL, size=42) +
    f'<div class="lockd" {g(1, w="तीसरे", fx="pop")}><span>🔒</span><div>After step 3: one easy question stops our Jarvis<small>Why? You will find out yourself.</small></div></div>', 0))

# ---- get ready
cmdline = lambda i, t, a: f'<div class="cmdl" style="top:{70 + i * 118}px" {a}><b>{i + 1}</b>{t}</div>'
need = lambda i, ic, t, p, w: f'<div class="need" style="top:{110 + i * 210}px" {g(0, w=w, fx="pop", until=1)}><span>{ic}</span><div>{t}<small>{p}</small></div></div>'
T0 = at("0: Jarvis starts to speak")
S.append(scene("ready", full("ready", hold(0, at("0: start") - .5, ALL) + piece(1, at("0: start") - .5, at("0: start") + 3, 5, TERM) + piece(2, at("0: stop") - 1.5, at("0: stop") + 1.5, 4.4, TERM) + piece(2, at("0: ready") - 1.6, at("0: ready") + 1.5, 2.2, TERM, "उसे चालू") +
        [(3, None, 0, T0 - .5 - ANS["0"]["lead"], at("0: Jarvis has spoken") + .8, 1, FACE)]) +
    f'<div style="position:absolute;inset:0 0 70px 0;background:#0b1424d9;z-index:5" {g(0, until=1)}></div>' +
    need(0, "🐍", "Python 3.12", "python.org, tick: Add python.exe to PATH", "पाइथन") + need(1, "📝", "VS Code", "code.visualstudio.com", "वी-एस") + need(2, "🦙", "Ollama", "ollama.com, runs the AI model", "ओलामा") + need(3, "💾", "8 GB RAM, better 16", "and about 8 GB of free space", "आठ जीबी") +
    note(1010, 60, "1. Download the ZIP and unzip it", g(1, w="कोड", fx="pop", until=2), CYA, 850, 44) + note(1010, 180, f'2. Folder {mono("build_it", YEL)}:<br>double-click {mono("start_here.bat", YEL)}<br><small>Mac, Linux: {mono("sh start_here.sh")}</small>', g(1, w="स्टार्ट", fx="pop", until=2), YEL, 850, 44) + note(1010, 440, "One time only: about 5 GB", g(1, w="डाउनलोड करती", fx="pop", until=2), "#9db3d8", 850, 40) +
    note(1010, 90, "STOP: what is wrong", g(2, w="गड़बड़", fx="pop", until=3), RED, 850, 50) + note(1010, 215, "DO THIS: the repair", g(2, w="इलाज", fx="pop", until=3), GRN, 850, 50) + note(1010, 340, "Ollama was not running", g(2, w="ओलामा बंद", fx="pop", until=3), YEL, 850, 44)))

# ---- step 1
S.append(scene("one", full("one", hold(0, at("1: typing") - .5, CODE) + piece(1, at("1: typing"), at("1: saved") - .1, 7.5) + piece(2, at("1: run") - 1.6, at("1: run") + 2.2, 2.6, ALL) +
        [(3, None, 0, at("1: Jarvis starts to speak") - .4, at("1: Jarvis starts to speak") + 1.5, 1, ALL)] + hold(4, at("1: saved"), [0, 28, 900])) +
    note(900, 150, "File › Open Folder › <b style=\"color:#ffd43b\">build_it</b>", g(0, w="वी-एस", fx="pop", until=1), CYA, size=48) + note(900, 290, f'New empty file: {mono("my_jarvis.py", YEL)}', g(0, w="नई ख़ाली", fx="pop", until=1), YEL, size=48) + note(60, 330, f'Terminal › New Terminal<br>{mono("python my_jarvis.py", YEL)}', g(2, w="टर्मिनल", fx="pop", until=3), GRN, 900, 56) + note(1180, 300, f'{mono("import mouth", YEL)}<br>brings the ready voice', g(1, w="इम्पोर्ट", fx="pop", until=2), CYA, 640, 40) +
    note(1180, 480, f'{mono("mouth.say(...)", YEL)}<br>speaks the text in quotes', g(1, w="माउथ डॉट", fx="pop", until=2), GRN, 640, 40) + pause(), 1))

# ---- step 2
T2 = at("2: typing")
S.append(scene("flow", FL.map("flow", [(0, "आप बोलते", ["you"], []), (0, "कान", ["ears"], ["talk"]), (0, "पाइथन", ["py"], ["text"]), (1, "घड़ी", ["clock"], ["time"]), (1, "ब्राउज़र", ["web"], ["open"]), (1, "एआई", ["ai"], ["think"]), (1, "मुँह", ["mouth"], ["a1", "a2", "a3"]), (1, "फिर", [], ["say"])]), 1))
S.append(scene("two", FL.here("you", "ears") + full("two", piece(0, T2 + .4, T2 + 3.3, 5.2, CODE) + piece(1, T2 + 3.3, T2 + 6.4, 4.6) + piece(2, T2 + 6.4, at("2: saved"), 4.8) + ask(3, "2") + answer(4, "2") + hold(5, at("2: Jarvis has spoken") + .8) + hold(6, at("2: saved"), [0, 28, 1100])) +
    ring(120, row(5), 480, 58, g(1, w="चुप", fx="pop", until=2)) + note(1050, 330, "🎧 waits until you stop talking", g(1, w="चुप", fx="pop", until=2), CYA, size=42) + note(1050, 450, "→ your words as Hindi text", g(1, w="हिंदी में", fx="pop", until=2), GRN, size=42) + note(1050, 570, f'→ kept in the name {mono("text", YEL)}', g(1, w="इस लिखी", fx="pop", until=2), YEL, size=42) +
    note(60, 130, "First check: what did it hear?", g(5, w="सबसे पहले", fx="pop", until=6), YEL, size=50) + note(960, 130, "🎧 Hindi ears by ARTPARK at IISc, Bengaluru", g(6, w="बेंगलुरु", fx="pop"), CYA, 900, 42) + note(960, 290, "7 of 7 questions understood", g(6, w="सातों", fx="pop"), GRN, 900, 46) + pause("Pause and try your own words"), 2))

# ---- when it does not work
bug = lambda i, err, fix, a: f'<div class="bug" style="top:{235 + i * 146}px" {a}><b>{i + 1}</b><code>{err}</code><p>{fix}</p></div>'
S.append(scene("help", ch("IF IT DOES NOT WORK", "Five problems, five repairs") +
    bug(0, "'python' is not recognized", "Install Python again.<br>Tick: Add python.exe to PATH", g(0, w="पाइथन न", fx="pop")) + bug(1, "No module named 'ollama'", "Run <u>start_here.bat</u> again", g(0, w="मॉड्यूल", fx="pop")) +
    bug(2, "It stays on “Listening”", "Settings › Privacy › Microphone:<br>allow desktop apps", g(1, w="लिसनिंग", fx="pop")) + bug(3, "IndentationError", "Select the lines inside if, else, while. Press Tab", g(1, w="इजाज़त", d=.5, fx="pop")) + bug(4, "Failed to connect to Ollama", "Open the Ollama app, then run it again", g(1, w="इजाज़त", d=.9, fx="pop")) +
    pause("Pause, take a photo", "bottom:auto;right:60px;top:26px"), 2))

# ---- step 3
T3 = at("3: typing")
S.append(scene("three", FL.here("py", "clock") + full("three", piece(0, T3 + .3, T3 + 4.0, 8.5, CODE) + piece(1, T3 + 4.0, T3 + 11.2, 11) + piece(2, T3 + 11.2, at("3: saved") - .1, 7, LOW) + ask(3, "3") + answer(4, "3") + hold(5, at("3: saved"), LOW)) +
    note(1050, 130, "🤖 An AI model has no clock", g(0, w="घड़ी नहीं", fx="pop", until=1), RED, size=44) + note(1050, 250, f'🐍 Python has: {mono("datetime.now()", YEL)}', g(0, w="पाइथन", fx="pop", until=1), GRN, size=40) +
    note(980, 360, "✂️ first, the old line goes away", g(1, w="पुरानी", fx="pop", until=2), RED, size=42) + note(980, 120, f'Is "समय" in the text?', g(1, w="समय", fx="pop", until=2), YEL, size=46) + note(980, 240, "Yes → read the clock", g(1, w="घड़ी", fx="pop", until=2), GRN, size=46) + note(980, 720, f'{mono(chr(102) + chr(34) + "..." + chr(34), YEL)} puts the real hour and<br>minute into the {mono("{ }", YEL)}', g(1, w="एफ़ है", fx="pop", until=2), CYA, size=42) + note(1000, 690, 'No → "यह मुझे नहीं आता।"', g(2, w="नहीं आता", fx="pop", until=3), RED, size=42) +
    note(1130, 640, "4 spaces inside the if", g(5, w="चार स्पेस", fx="pop"), YEL, size=46) + pause(), 3))

# ---- it fails
S.append(scene("stuck", full("stuck", piece(0, at("3b: run") + 1.6, at("3b: question") - .2, 4.4, ALL) + ask(1, "3b") + answer(2, "3b") + hold(3, at("3b: Jarvis has spoken") + .6, ALL)) +
    f'<div class="what" {g(3, w="ग़लती", fx="pop")}>Where is the mistake?</div>' + note(60, 200, "The ears? The clock? The code?", g(3, w="ग़लती", fx="pop"), YEL, size=46) + pause("Look for it yourself", "right:auto;left:60px"), 3))
S.append(scene("why", full("why", hold(0, at("3b: Jarvis has spoken") + .6, FACE) + hold(1, at("3: saved"), CODE)) +
    note(50, 130, f'{mono("text", YEL)} =<br>"जार्विस टाइम<br>बताओ"', g(0, w="सुना", fx="pop", until=1), GRN, 520, 52) + note(50, 400, "✓ The ears are right", g(0, w="कान ठीक", fx="pop", until=1), GRN, 520, 46) +
    ring(120, row(9), 480, 58, g(1, w="एक शब्द", fx="pop")) + note(980, 330, 'The code knows one word: "समय"', g(1, w="एक शब्द", fx="pop"), RED, size=44) + note(980, 620, "People say it in ten ways", g(1, w="दस तरीक़ों", fx="pop"), YEL, size=48), 3))

# ---- step 4
T4 = at("4: typing")
S.append(scene("four", full("four", piece(0, T4 + .6, T4 + 3.9, 6, CODE) + piece(1, T4 + 4.3, at("4: saved") - .1, 6.5, CODE) + ask(2, "4") + answer(3, "4") + hold(4, at("4: saved"), CODE)) +
    note(1010, 210, "A list of words", g(0, w="लिस्ट", fx="pop", until=1), YEL, size=54) +
    note(1180, 150, f'<b>any(...)</b><br>"समय" in the text? &nbsp;<b style="color:{RED}">no</b><br>"टाइम" in the text? &nbsp;<b style="color:{GRN}">yes</b><br><b style="color:{YEL}">one is enough → True</b>', g(1, w="कोई भी", fx="pop", until=2), CYA, 640, 42) +
    note(1010, 210, 'Add more: "कितने बजे"', g(4, w="कितने", fx="pop"), YEL, size=48) + pause("Pause and add your words"), 4))

# ---- step 5: it does something
TY = at("y: typing")
S.append(scene("act", FL.here("py", "web", style="left:auto;right:30px;bottom:auto;top:46px") + full("act", piece(0, TY + .4, TY + 9.0, 11, CODE) + piece(1, TY + 9.2, at("y: saved") - .1, 10, LOW) + ask(2, "y", ALL) + answer(3, "y") + piece(4, at("y: page") - .6, at("y: page") + 1.5, 2.1, [0, 18, 1000]) + hold(4, at("y: saved"), CODE, "एक लिस्ट", -.5)) +
    note(1090, 250, f'{mono("webbrowser", YEL)}<br>Python can open any page', g(0, w="वेब-ब्राउज़र", fx="pop", until=1), CYA, 720, 44) + note(1090, 460, "A second list: OPEN", g(0, w="नई लिस्ट", fx="pop", until=1), YEL, 720, 48) +
    note(1180, 60, f'{mono("elif", YEL)} = or else, if ...', g(1, w="एलिफ़", fx="pop", until=2), YEL, size=48) + note(1180, 180, "Heard it? Open the page", g(1, w="ओपन", fx="pop", until=2), GRN, size=48) +
    "".join(note(1080, 60 + i * 118, t, g(4, w=w, fx="pop"), c, 760, 46) for i, (t, w, c) in enumerate((("1. one list", "एक लिस्ट", YEL), ("2. one elif", "एक एलिफ़", CYA), ("3. one new job", "एक नया", GRN), ("Any website, music, dates", "बहुत कुछ", "#9db3d8")))) + pause(), 5))

# ---- step 6
T5, LOOP = at("5: typing"), at("5: loop")
END5 = [0, 28, 1560]
S.append(scene("five", FL.here("py", "ai", style="left:auto;right:30px;bottom:auto;top:46px") + full("five", piece(0, T5 + .4, T5 + 3.0, 7.5, CODE) + piece(1, T5 + 3.6, T5 + 9.5, 6.5) + piece(2, T5 + 10.4, T5 + 22.2, 15, END5) + hold(3, T5 + 22.2, [0, 330, 1000]) + piece(4, LOOP + .2, at("5: saved") - .5, 7, CODE) + hold(5, at("5: saved"))) +
    note(1080, 360, "What we do not know, we ask the AI", g(0, w="एआई से", fx="pop", until=1), CYA, 700, 48) + note(1040, 470, "RULE: who are you, and how much do you say?", g(1, w="वो कौन", fx="pop", until=2), YEL, 760, 46) +
    note(1040, 110, f'{mono("system", CYA)} = the rule', g(2, w="सिस्टम", fx="pop", until=3), CYA, size=46) + note(1040, 225, f'{mono("user", GRN)} = the question', g(2, w="यूज़र", fx="pop", until=3), GRN, size=46) + note(1040, 340, "Gemma 4 answers, on this computer", g(2, w="जेम्मा", fx="pop", until=3), YEL, size=44) +
    note(1100, 60, f'{mono("think=False", YEL)}<br>no long thinking, a faster answer', g(3, fx="pop", until=4), YEL, 700, 44) + note(1100, 700, f'{mono(chr(91) + chr(34) + "message" + chr(34) + chr(93) + chr(91) + chr(34) + "content" + chr(34) + chr(93), YEL)}<br>here is the answer itself', g(3, w="मैसेज", fx="pop", until=4), GRN, 700, 44) + note(1010, 150, "Select the lines, press Tab", g(4, w="टैब", fx="pop", until=5), YEL, size=48) + note(1010, 270, "🔁 answer, then listen again", g(4, w="फिर सुनेगा", fx="pop", until=5), GRN, size=48) + note(1010, 390, "✖️ close the window to stop", g(4, w="विंडो", fx="pop", until=5), CYA, size=48) +
    f'<div class="whole" {g(5, fx="pop")}><div class="ln">{"".join(f"{i + 1}<br>" for i in range(len(STEP6)))}</div><div>{"".join(f"<div>{hi(x)}</div>" for x in STEP6)}</div></div>' + note(1330, 40, "24 lines of code<br><small>+ 4 empty lines</small>", g(5, d=.3, fx="pop"), YEL, size=42) + pause("Pause and compare", "bottom:auto;top:150px"), 6))

# ---- talk to it
S.append(scene("talk", full("talk", ask(0, "5") + answer(1, "5") + ask(2, "7") + answer(3, "7") + hold(4, at("7: Jarvis has spoken") + .7)) +
    note(60, 130, "🐍 must be exact → Python", g(4, w="पाइथन दे", d=-.9, fx="pop"), GRN, size=54) + note(60, 260, "🤖 needs explaining → AI", g(4, w="समझानी", fx="pop"), CYA, size=54), 6))

# ---- the internet goes off
S.append(scene("run", FL.run("run", [(0, "चाँद", "talk", "चाँद क्यों चमकता है?", "चाँद क्यों चमकता है"), (0, "पाइथन", "text", "text", "No, not this one"), (0, "सवाल", "think", "RULE + question", "सूर्य का प्रकाश …"), (0, "जवाब", "a3", "answer", "speaks"), (0, "बोला", "say", "“… जिससे वह चमकता है”", ""),
    (1, "टाइम", "talk", "टाइम बताओ", "टाइम बताओ"), (1, "शब्द", "text", "text", "Yes! टाइम"), (1, "सीधे", "time", "what time is it?", "4:07"), (1, "आया", "a1", "answer", "speaks"), (1, "पूछा", "say", "“अभी 4 बजकर 7 मिनट …”", "")], zoom=1.25, head="Two questions, two ways", fresh="talk"), 6))
S.append(scene("offline", full("offline", piece(0, at("off: online") - 1.5, at("off: cut") - .1, 5, BIG) + hold(0, at("off: cut") - .1, None, "अब मैंने", 0) + piece(1, at("off: offline") - 1.5, at("off: offline") + 3.5, 4.5, BIG) + piece(1, at("off: run") + .2, at("6: question") - .2, 2.4, ALL, "अब जार्विस", 0) + ask(2, "6") + answer(3, "6") + hold(4, at("6: Jarvis has spoken") + .7)) +
    note(1010, 560, "✓ Google answers: internet on", g(0, w="गूगल", fx="pop", until=1), GRN, 850, 46) + note(1010, 690, "Now I switch the network off", g(0, w="अब मैंने", fx="pop", until=1), RED, 850, 46) +
    note(40, 560, f'{mono("Could not resolve host")}<br>nothing gets out any more', g(1, w="कोई जवाब", fx="pop", until=2), RED, 850, 44) + f'<div class="off" {g(1, w="बंद है", fx="pop")}>🔌 INTERNET OFF</div>' +
    "".join(note(50, 160 + i * 125, t, g(4, w=w, fx="pop"), c, 600, 44) for i, (t, w, c) in enumerate((("✗ no internet", "न इंटरनेट", RED), ("✗ no company server", "सर्वर", RED), ("🔒 your voice stays here", "बाहर", GRN), ("Only YouTube itself needs internet", "गई ही", "#9db3d8"))) ), 6))

# ---- yours
T8 = at("8: typing")
S.append(scene("yours", full("yours", piece(0, T8 + .3, at("8: saved") - .2, 9, [0, 28, 1500]) + ask(1, "8") + answer(2, "8") + hold(3, at("8: Jarvis has spoken") + .7)) +
    note(1000, 640, "One line changes, one is new", g(0, w="नई लाइन", fx="pop", until=1), YEL, size=52) +
    "".join(note(60, 110 + i * 125, t, g(3, w=w, fx="pop"), c, size=46) for i, (t, w, c) in enumerate((("🧑‍🏫 Python teacher", "टीचर", YEL), ("🏪 shop helper", "दुकान", CYA), ("💼 interview partner", "इंटरव्यू", GRN), ("👵 grandmother who tells stories", "कहानी", "#ffb35c")))), 7))

# ---- good to know
S.append(scene("limits", ch("GOOD TO KNOW", "Two honest things") +
    note(60, 330, "🤖 An AI can be wrong, and sound very sure", g(0, w="पूरे भरोसे", fx="pop", until=1), RED, 1560, 60) + note(60, 500, "✓ Check every answer that matters", g(0, w="जाँचिए", fx="pop", until=1), GRN, 1300, 60) +
    note(60, 330, "🎤 Window open = microphone open", g(1, w="माइक", fx="pop"), YEL, 1100, 56) + note(60, 500, "✖️ Close the window to stop Jarvis", g(1, w="बंद कर", fx="pop"), CYA, 1100, 56), 7))

# ---- the proof, and your turn
S.append(scene("challenge", full("challenge", piece(0, at("c: run") - 1.4, at("c: result"), 6, CHECK) + hold(1, at("c: result"), CHECK) + hold(1, at("c: result"), ALL, "सातवीं", -.3) + hold(2, at("c: result"), ALL)) +
    note(1200, 330, '<span style="font-family:JB">python check_me.py</span>', g(0, w="चेक मी", fx="pop", until=1), GRN, size=44) + note(1200, 60, "It tests YOUR file", g(0, w="अपनी फ़ाइल", fx="pop", until=1), YEL, size=52) + note(1200, 190, "Seven checks", g(0, w="सात बातें", fx="pop", until=1), CYA, size=52) +
    f'<div class="chal" {g(1, w="सातवीं", fx="pop")}><h3>Your challenge 🏆</h3><p>"जार्विस, आज तारीख क्या है?"</p><pre {g(2, w="एक लिस्ट", fx="pop")}>{hi(chr(68) + "ATE = [" + chr(34) + "तारीख" + chr(34) + ", ...]")}\n\n{hi("elif any(word in text for word in DATE):")}\n    {hi("now = datetime.now()")}\n    answer = <i>?</i></pre><div class="seven" {g(2, w="सात में", fx="pop")}>7 of 7<small>You can build this alone</small></div><small {g(2, w="अकेले", fx="pop")}>Stuck? steps/step8_date.py</small></div>', 7))

# ---- the way on
S.append(scene("outro", f'<div class="end1" {g(0, fx="pop", until=1)}>You wrote it.<br>You got stuck.<br>You repaired it.<small>That is what programmers do every day.</small></div>' +
    f'<div class="road" {g(1, fx="pop")}><div class="stn ok"><b>✓</b><h3>1 · Build Jarvis</h3><p>it hears, acts, thinks, speaks</p></div><svg width="150" height="60" viewBox="0 0 150 60"><path d="M6 30H132M108 8L134 30L108 52" stroke="{YEL}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="stn"><b>🖐️</b><h3>2 · Jarvis gets hands</h3><p>opens apps, files and songs</p></div></div>' +
    note(560, 760, "Keep your my_jarvis.py ready", g(1, w="तैयार रखिए", fx="pop"), YEL, size=52), 7))

JS = FILMJS + flow_.JS + r"""(function(){const cl=x=>Math.max(0,Math.min(1,x));
window.LIVE.pause=function(el,t,s){const n=s.steps.length-1,a=s.steps[n]+s.lens[n]-.25,b=s.dur-.15,u=cl((t-a)/.35),e=1-Math.pow(1-u,3);el.style.opacity=e;el.style.transform=`translateY(${(1-e)*40}px)`;el.querySelector('.arc').style.strokeDashoffset=314*cl((t-a)/(b-a));};})();"""
CSS2 = f"""{FILMCSS}<style>.film .fast{{top:auto;bottom:40px;right:auto;left:50%;transform:translateX(-50%);font-size:46px;padding:14px 34px}}
.way{{position:absolute;left:0;right:0;bottom:0;height:70px;background:#0b1a2d;border-top:2px solid #243a5e;display:flex;align-items:center;gap:12px;padding-left:36px;z-index:20}}.way span{{display:flex;align-items:center;gap:10px;font:700 25px Inter;color:#8fa3c0;padding:8px 20px 8px 10px;border-radius:99px;background:#16263f}}.way b{{width:34px;height:34px;border-radius:50%;background:#2c4268;color:#dbe6f5;display:grid;place-items:center;font-size:20px}}.way .on{{background:#ffd43b;color:#13213a}}.way .on b{{background:#13213a;color:#ffd43b}}.way .done{{color:#58c17c}}.way .done b{{background:#58c17c;color:#0c2a17}}
.note{{position:absolute;background:#10203aee;color:#fff;border-left:12px solid;border-radius:16px;padding:18px 30px;font:700 36px/1.35 Inter,'Noto Sans Devanagari';box-shadow:0 18px 50px #000a;z-index:6}}.ring{{position:absolute;border:6px solid #ffd43b;border-radius:14px;box-shadow:0 0 0 6px #ffd43b33;z-index:5}}
.pause{{position:absolute;right:60px;bottom:110px;display:flex;align-items:center;gap:26px;background:#ffd43b;color:{INK};border-radius:30px;padding:22px 44px 22px 26px;font:800 58px/1.1 'Inter Display',Inter;box-shadow:0 24px 70px #000b;opacity:0;z-index:12}}.pause small{{display:block;font:600 30px Inter;margin-top:6px;opacity:.75}}.pause circle:first-child{{stroke:#13213a30}}
.big19{{position:absolute;left:560px;top:250px;font:900 420px/1 'Inter Display',Inter;color:#ffd43b;text-shadow:0 20px 80px #000,0 0 30px #000;z-index:7}}.big19 small{{display:block;font:800 64px Inter;color:#fff;margin-top:-10px}}
.part{{position:absolute;top:290px;height:330px;border:5px solid;border-radius:30px;background:#142746;text-align:center;padding:26px 20px;box-sizing:border-box}}.part h3{{font:800 48px JB;margin-top:10px}}.part p{{font:600 33px Inter;color:#dbe6f5;margin-top:10px}}
.lockd{{position:absolute;left:330px;top:770px;width:1260px;box-sizing:border-box;display:flex;align-items:center;gap:34px;background:#3a1720;border:5px solid {RED};border-radius:28px;padding:24px 44px;font:800 45px/1.2 Inter}}.lockd span{{font-size:90px}}.lockd small{{display:block;font:600 36px Inter;color:#ffd7d7;margin-top:8px}}
.cmdl{{position:absolute;left:1000px;width:860px;box-sizing:border-box;background:#0b1424f2;border:3px solid #ffd43b;border-radius:18px;padding:18px 26px;font:700 38px JB;color:#fff;font-variant-ligatures:none;box-shadow:0 18px 50px #000a;z-index:6}}.cmdl b{{display:inline-grid;place-items:center;width:52px;height:52px;border-radius:50%;background:#ffd43b;color:{INK};font:800 30px Inter;margin-right:20px}}
.need{{position:absolute;left:380px;width:1160px;height:180px;box-sizing:border-box;background:#142746;border:4px solid #2c4570;border-radius:28px;display:flex;align-items:center;gap:40px;padding:0 44px;font:800 60px/1.15 Inter;z-index:6}}.need span{{font-size:90px}}.need small{{display:block;font:600 36px Inter;color:#b7c7de;margin-top:8px}}
.earc{{position:absolute;top:240px;width:880px;height:720px;box-sizing:border-box;border:5px solid;border-radius:30px;background:#142746;padding:34px 44px}}.earc h3{{font:800 52px Inter}}.earc .s{{font:600 32px Inter;color:#b7c7de;margin:6px 0 26px}}.q{{display:inline-block;background:#ffd43b;color:{INK};border-radius:18px;padding:14px 26px;font:700 42px 'Noto Sans Devanagari',Inter}}.earc .hd{{font:700 58px 'Noto Sans Devanagari';margin-top:34px}}.earc .ai{{margin-top:36px;background:#1f3a68;border-radius:20px;padding:22px 28px;font:600 40px/1.45 'Noto Sans Devanagari',Inter}}.earc .six{{margin-top:40px;font:900 130px 'Inter Display',Inter;color:{GRN}}}.earc .six small{{display:block;font:700 42px Inter;color:#dbe6f5}}
.what{{position:absolute;left:60px;top:70px;font:900 84px 'Inter Display',Inter;color:#fff;background:#d8433b;border-radius:24px;padding:12px 40px;z-index:7;box-shadow:0 20px 60px #000a}}
.whole{{position:absolute;inset:0 0 70px 0;background:#181818;display:flex;gap:30px;padding:26px 40px;font:500 28px/34.4px JB,'Noto Sans Devanagari';white-space:pre;font-variant-ligatures:none;z-index:4}}.whole .ln{{color:#6e7681;text-align:right;width:50px}}
.moon{{position:absolute;top:400px;width:580px;height:330px;box-sizing:border-box;border:5px solid;border-radius:26px;background:#142746;padding:26px 34px;font:600 44px/1.4 'Noto Sans Devanagari'}}.moon b{{display:block;font-size:64px;line-height:1.1}}
.tick{{position:absolute;left:60px;width:720px;box-sizing:border-box;background:#142746;border-radius:24px;padding:22px 34px;font:800 50px Inter}}.tick b{{color:{GRN};margin-right:24px}}
.chal{{position:absolute;left:840px;top:250px;width:1020px;height:630px;box-sizing:border-box;background:#0d1a2e;border:5px solid #ffd43b;border-radius:30px;padding:34px 44px}}.chal h3{{font:800 54px Inter;color:#ffd43b}}.chal p{{font:700 46px 'Noto Sans Devanagari',Inter;margin:18px 0 24px}}.chal pre{{font:600 35px/1.5 JB,'Noto Sans Devanagari';font-variant-ligatures:none;background:#181818;border-radius:18px;padding:20px 26px}}.chal pre i{{font:900 44px Inter;color:#ffd43b}}.chal small{{display:block;font:700 34px/1.35 JB;color:{CYA};margin-top:18px}}
.end1{{position:absolute;inset:0 0 70px 0;display:grid;place-content:center;text-align:center;font:900 82px/1.3 'Inter Display',Inter;padding:0 160px}}.end1 small{{display:block;font:700 48px Inter;color:#ffd43b;margin-top:30px}}
.road{{position:absolute;left:0;right:0;top:230px;display:flex;justify-content:center;align-items:center;gap:40px}}.stn{{width:660px;height:420px;box-sizing:border-box;border-radius:34px;background:#142746;border:6px solid #ffd43b;text-align:center;padding-top:40px}}.stn.ok{{border-color:{GRN}}}.stn b{{font-size:130px;line-height:1.1}}.stn.ok b{{color:{GRN}}}.stn h3{{font:800 54px Inter;margin-top:14px}}.stn p{{font:600 36px Inter;color:#dbe6f5;margin-top:12px}}
.off{{position:absolute;left:50%;top:18px;transform:translateX(-50%);background:#d8433b;color:#fff;font:900 40px Inter;border-radius:99px;padding:12px 36px;z-index:8;box-shadow:0 14px 40px #000a}}
.bug{{position:absolute;left:60px;width:1800px;height:130px;box-sizing:border-box;background:#142746;border:4px solid #2c4570;border-radius:24px;display:flex;align-items:center;gap:34px;padding:0 34px}}.bug b{{flex:none;width:64px;height:64px;border-radius:50%;background:#ffd43b;color:{INK};display:grid;place-items:center;font:800 38px Inter}}.bug code{{flex:none;width:760px;font:700 40px JB;color:{RED};font-variant-ligatures:none}}.bug p{{font:700 40px/1.25 Inter;color:#fff}}
.seven{{position:absolute;right:44px;bottom:30px;font:900 76px/1 'Inter Display',Inter;color:{GRN};text-align:right}}.seven small{{font:700 32px Inter!important;color:#dbe6f5!important}}
.brand{{left:auto!important;right:36px;top:auto!important;bottom:9px;z-index:40}}</style>"""

for part_ in S:                                                # every cue word must really be spoken in its line
    k = re.search(r'data-scene="(\w+)"', part_)[1]
    for t in re.findall(r"<[^>]*data-s=[^>]*>", part_):
        s, w = re.search(r'data-s="(\d+)"', t)[1], re.search(r'data-w="([^"]+)"', t)
        if k != "intro" and (int(s) >= len(SAY[k]) or (w and w[1] not in SAY[k][int(s)])):
            raise SystemExit(f"{k} line {s}: '{w and w[1]}' is not spoken")
page = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style>{flow_.CSS}{CSS2}</head><body><div class="bgfx"></div>
<div class="brand"><img src="../../assets/brand/logo_v2.png" style="height:50px">Python for <i>AI</i></div>
{"".join(S)}<script>{LIVEJS}{JS}</script></body></html>"""
(HERE / "templates" / f"{VID}.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S))
