#!/usr/bin/env python3
"""Builds templates/pfa_jarvis.html, "Build Jarvis with me". Nearly the whole video is one real screen film (studio/film/pfa_jarvis): an empty file, every line typed,
every run real, Jarvis's real voice. Drawings only for the plan, the two pairs of ears, the limits and the way on. Waiting time carries its real seconds."""
import html
import json
import re
from pathlib import Path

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
STEP5 = (PRO / "steps/step5_thinks.py").read_text(encoding="utf-8").rstrip("\n").split("\n")
assert len([x for x in STEP5 if x.strip()]) == 19 and F.log["final_code"].strip() == (PRO / "steps/step6_your_own.py").read_text(encoding="utf-8").strip()
S = []

# ---- the parts of the screen: [left, top, width]
CODE, LOW, FACE, ALL = [0, 28, 1290], [0, 120, 1290], [710, 376, 1210], [0, 18, 1920]
TERM = [0, 522, 960]
H = 1010
at = F.at
NAMES = ["Speaks", "Hears", "Does a job", "Repair", "Thinks", "Yours"]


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
S.append(scene("hook", full("hook", ask(0, "5") + answer(1, "5") + hold(2, at("5: saved") - 1, [0, 28, 1500]) + piece(3, at("1: typing") - 1.2, at("1: saved") - .3, 9, CODE)) +
    note(60, 60, "My own Jarvis, in Hindi", g(0, d=.15, fx="pop", until=2), YEL, size=52) +
    f'<div style="position:absolute;inset:0 0 70px 0;background:#0b1424cc;z-index:5" {g(2, w="उन्नीस", d=-.15, until=3)}></div>' + f'<div class="big19" {g(2, w="उन्नीस", fx="pop", until=3)}>19<small>lines of code</small></div>' +
    "".join(note(1330, 90 + i * 130, t, g(2, w=w, fx="pop", until=3), CYA, 520, 44) for i, (t, w) in enumerate((("🎧 hears", "सुनता"), ("🧠 thinks", "सोचता"), ("🗣️ speaks", "बोलता"), ("₹0, no API key", "फ़्री")))) +
    note(1030, 150, "One empty file", g(3, w="ख़ाली", fx="pop"), YEL, size=52) + note(1030, 280, "Five steps", g(3, w="पाँच", fx="pop"), CYA, size=52) + note(1030, 410, "You type it yourself", g(3, w="ख़ुद", fx="pop"), GRN, size=52)).replace(bar(0), '<div class="way"></div>'))
S.append(INTRO)

# ---- what is ready, and what you write
part = lambda x, w, ic, name, t, c, a, more="": f'<div class="part" style="left:{x}px;width:{w}px;border-color:{c};{more}" {a}><div style="font-size:120px;line-height:1.1">{ic}</div><h3 style="color:{c}">{name}</h3><p>{t}</p></div>'
go = lambda x, a: f'<svg style="position:absolute;left:{x}px;top:470px" width="90" height="80" viewBox="0 0 90 80" {a}><path d="M6 40H76M48 10L78 40L48 70" stroke="{YEL}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
S.append(scene("plan", ch("THE PLAN", "Listen, understand, speak") +
    part(60, 430, "🎧", "ears.py", "speech becomes text", CYA, g(0, w="सुनो", fx="pop")) + go(505, g(0, w="समझो", fx="pop")) +
    part(610, 700, "🧠", "my_jarvis.py", "what to understand, what to answer", YEL, g(0, w="समझो", fx="pop"), "background:#2a2a16;") + go(1325, g(0, w="बोलो", fx="pop")) +
    part(1430, 430, "🗣️", "mouth.py", "text becomes a voice", GRN, g(0, w="बोलो", fx="pop")) +
    note(110, 640, "✓ ready for you", g(1, w="ईयर्स", fx="pop"), CYA, size=40) + note(1480, 640, "✓ ready for you", g(1, w="माउथ", fx="pop"), GRN, size=40) + note(1190, 175, "🪟 face.py: the window, ready", g(1, w="फ़ेस", fx="pop"), "#9db3d8", size=36) +
    note(700, 640, "✍️ you write this: 19 lines", g(2, w="वो आप", fx="pop"), YEL, size=42) +
    f'<div class="lockd" {g(3, w="चौथे", fx="pop")}><span>🔒</span><div>Step 4: one easy question stops our Jarvis<small>Why? You will find out yourself.</small></div></div>', 0))

# ---- get ready
cmdline = lambda i, t, a: f'<div class="cmdl" style="top:{70 + i * 118}px" {a}><b>{i + 1}</b>{t}</div>'
need = lambda i, ic, t, p, w: f'<div class="need" style="top:{110 + i * 210}px" {g(0, w=w, fx="pop", until=1)}><span>{ic}</span><div>{t}<small>{p}</small></div></div>'
S.append(scene("ready", full("ready", hold(0, at("0: pip") - .5, ALL) + hold(1, at("0: pip") - .5, ALL) + piece(1, at("0: pip"), at("0: pip") + 10, 4, TERM, "पहली कमांड", -.6) + piece(2, at("0: ollama"), at("0: ready") - .4, 7, None, None, .3) +
        piece(3, at("0: ready"), at("0: ready") + 3, 2.2, TERM) + piece(3, at("0: question") - 8.6, at("0: question") - .2, 8.4, FACE, "यह कान", 0) + ask(4, "0") + answer(5, "0")) +
    f'<div style="position:absolute;inset:0 0 70px 0;background:#0b1424d9;z-index:5" {g(0, until=1)}></div>' +
    need(0, "🐍", "Python 3.10 to 3.13", "python.org, tick: Add to PATH", "पाइथन") + need(1, "📝", "VS Code", "code.visualstudio.com", "वी-एस") + need(2, "🦙", "Ollama", "ollama.com, runs the AI model", "ओलामा") + need(3, "💾", "8 GB RAM, better 16", "and about 6 GB of free space", "आठ जीबी") +
    note(560, 240, "Unzip, then open the folder build_it", g(1, w="ज़िप", fx="pop", until=2), CYA, size=46).replace('until="2"', 'until="2"') +
    cmdline(0, "pip install -r requirements.txt", g(1, w="पहली कमांड", fx="pop", until=3)) + cmdline(1, "ollama pull gemma4:e2b", g(2, w="एआई मॉडल", fx="pop", until=3)) + cmdline(2, "python get_ready.py", g(3, w="गेट रेडी", fx="pop", until=4)).replace('style="top:306px"', 'style="top:70px;left:40px;width:600px"') +
    note(1010, 440, "4.6 GB: this download takes a while", g(2, w="साढ़े चार", fx="pop", until=3), YEL, size=38) + note(40, 210, "🎤 Allow the microphone", g(3, w="इजाज़त", fx="pop", until=4), YEL, 600, 40) + note(40, 330, "Mac, Linux: python3", g(3, w="गेट रेडी", d=.4, fx="pop", until=4), "#9db3d8", 600, 36)))

# ---- step 1
S.append(scene("one", full("one", hold(0, at("1: typing") - .5, CODE) + piece(1, at("1: typing"), at("1: saved") - .1, 7.5) + piece(2, at("1: run") - 1.6, at("1: run") + 2.2, 2.6, ALL) +
        [(3, None, 0, at("1: Jarvis starts to speak") - .4, at("1: Jarvis starts to speak") + 1.5, 1, ALL)] + hold(4, at("1: saved"), [0, 28, 900])) +
    note(1080, 260, "An empty file", g(0, w="एकदम", fx="pop", until=1), YEL, size=54) + note(1180, 300, f'{mono("import mouth", YEL)}<br>brings the ready voice', g(1, w="इम्पोर्ट", fx="pop", until=2), CYA, 640, 40) +
    note(1180, 480, f'{mono("mouth.say(...)", YEL)}<br>speaks the text in quotes', g(1, w="माउथ डॉट", fx="pop", until=2), GRN, 640, 40) + pause(), 1))

# ---- step 2
T2 = at("2: typing")
S.append(scene("two", full("two", piece(0, T2 + .4, T2 + 3.3, 5.2, CODE) + piece(1, T2 + 3.3, T2 + 6.4, 4.6) + piece(2, T2 + 6.4, at("2: saved"), 4.8) + ask(3, "2") + answer(4, "2") + hold(5, at("2: Jarvis has spoken") + .8) + hold(6, at("2: saved"), [0, 28, 1100])) +
    ring(120, row(5), 480, 58, g(1, w="चुप", fx="pop", until=2)) + note(1050, 330, "🎧 waits until you stop talking", g(1, w="चुप", fx="pop", until=2), CYA, size=42) + note(1050, 450, "→ your words as Hindi text", g(1, w="हिंदी में", fx="pop", until=2), GRN, size=42) + note(1050, 570, f'→ kept in the name {mono("text", YEL)}', g(1, w="इस लिखी", fx="pop", until=2), YEL, size=42) +
    note(60, 130, "First check: what did it hear?", g(5, w="सबसे पहले", fx="pop", until=6), YEL, size=50) + pause("Pause and try your own words"), 2))

# ---- why these ears
ear = lambda x, c, head, small, heard, a, a2, tail: f'<div class="earc" style="left:{x}px;border-color:{c}" {a}><h3 style="color:{c}">{head}</h3><p class="s">{small}</p><div class="q">🎤 चाँद क्यों चमकता है?</div><div class="hd" {a2}>{heard}</div>{tail}</div>'
S.append(scene("ears", ch("A TEST WITH SIX QUESTIONS", "Good ears decide everything") +
    ear(60, RED, "The usual model", "Whisper small", f'<b style="color:{RED}">चान्त</b> क्यो चमक्ता है', g(0, w="आम", fx="pop"), g(0, w="चान्त", fx="pop"), f'<div class="ai" {g(1, fx="pop")}>🤖 "जार्विस इसलिए चमकीला है, क्योंकि वह बहुत तेज़ और स्मार्ट है।" 😅</div>') +
    ear(980, GRN, "Trained on Hindi", "by ARTPARK at IISc, Bengaluru: about 700 hours", f'<b style="color:{GRN}">चाँद</b> क्यों चमकता है', g(2, w="बेंगलुरु", fx="pop"), g(2, w="सैकड़ों", fx="pop"), f'<div class="six" {g(2, w="छह के छह", fx="pop")}>6 of 6 <small>questions understood</small></div>'), 2))

# ---- step 3
T3 = at("3: typing")
S.append(scene("three", full("three", piece(0, T3 + .3, T3 + 4.0, 8.5, CODE) + piece(1, T3 + 4.4, T3 + 11.2, 9.5) + piece(2, T3 + 11.2, at("3: saved") - .1, 7, LOW) + ask(3, "3") + answer(4, "3") + hold(5, at("3: saved"), LOW)) +
    note(1050, 130, "🤖 An AI model has no clock", g(0, w="घड़ी नहीं", fx="pop", until=1), RED, size=44) + note(1050, 250, f'🐍 Python has: {mono("datetime.now()", YEL)}', g(0, w="पाइथन", fx="pop", until=1), GRN, size=40) +
    note(980, 120, f'Is "समय" in the text?', g(1, w="समय", fx="pop", until=2), YEL, size=46) + note(980, 240, "Yes → read the clock", g(1, w="घड़ी", fx="pop", until=2), GRN, size=46) + note(980, 720, f'{mono(chr(102) + chr(34) + "..." + chr(34), YEL)} puts the real hour and<br>minute into the {mono("{ }", YEL)}', g(1, w="एफ़ है", fx="pop", until=2), CYA, size=42) + note(1000, 690, 'No → "यह मुझे नहीं आता।"', g(2, w="नहीं आता", fx="pop", until=3), RED, size=42) +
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

# ---- step 5
T5, LOOP = at("5: typing"), at("5: loop")
END5 = [0, 28, 1560]
S.append(scene("five", full("five", piece(0, T5 + .4, T5 + 3.0, 7.5, CODE) + piece(1, T5 + 3.6, T5 + 9.5, 6.5) + piece(2, T5 + 10.4, T5 + 22.2, 15, END5) + hold(3, T5 + 22.2, [0, 330, 1000]) + piece(4, LOOP + .2, at("5: saved") - .5, 7, CODE) + hold(5, at("5: saved"))) +
    note(1080, 360, "What we do not know, we ask the AI", g(0, w="एआई से", fx="pop", until=1), CYA, 700, 48) + note(1040, 470, "RULE: who are you, and how much do you say?", g(1, w="वो कौन", fx="pop", until=2), YEL, 760, 46) +
    note(1040, 110, f'{mono("system", CYA)} = the rule', g(2, w="सिस्टम", fx="pop", until=3), CYA, size=46) + note(1040, 225, f'{mono("user", GRN)} = the question', g(2, w="यूज़र", fx="pop", until=3), GRN, size=46) + note(1040, 340, "Gemma 4 answers, on this laptop", g(2, w="जेम्मा", fx="pop", until=3), YEL, size=44) +
    note(1100, 60, f'{mono("think=False", YEL)}<br>no long thinking, a faster answer', g(3, fx="pop", until=4), YEL, 700, 44) + note(1100, 700, f'{mono(chr(91) + chr(34) + "message" + chr(34) + chr(93) + chr(91) + chr(34) + "content" + chr(34) + chr(93), YEL)}<br>here is the answer itself', g(3, w="मैसेज", fx="pop", until=4), GRN, 700, 44) + note(1010, 150, "Select the lines, press Tab", g(4, w="टैब", fx="pop", until=5), YEL, size=48) + note(1010, 270, "🔁 answer, then listen again", g(4, w="फिर सुनेगा", fx="pop", until=5), GRN, size=48) + note(1010, 390, "✖️ close the window to stop", g(4, w="विंडो", fx="pop", until=5), CYA, size=48) +
    f'<div class="whole" {g(5, fx="pop")}><div class="ln">{"".join(f"{i + 1}<br>" for i in range(len(STEP5)))}</div><div>{"".join(f"<div>{hi(x)}</div>" for x in STEP5)}</div></div>' + note(1330, 40, "The whole file: 19 lines", g(5, d=.3, fx="pop"), YEL, size=42) + pause("Pause and compare"), 5))

# ---- talk to it
q5, a5 = at("5: question ends"), at("5: Jarvis starts to speak")
S.append(scene("talk", full("talk", [(0, None, 0, at("5: question"), q5, 1.2, FACE)] + [(0, "उसका जवाब", 0, q5, a5, (a5 - q5) / 5.6, None, f"{wait('5'):.0f} seconds")] + hold(0, at("5: Jarvis has spoken"), None, "अब दूसरा", 0) + ask(1, "6") + answer(2, "6") + ask(3, "7") + answer(4, "7") + hold(5, at("7: Jarvis has spoken") + .7)) +
    note(60, 130, "🐍 must be exact → Python", g(5, w="पाइथन दे", d=-.9, fx="pop"), GRN, size=54) + note(60, 260, "🤖 needs explaining → AI", g(5, w="समझानी", fx="pop"), CYA, size=54), 5))

# ---- yours
T8 = at("8: typing")
S.append(scene("yours", full("yours", piece(0, T8 + .3, at("8: saved") - .2, 9, [0, 28, 1500]) + ask(1, "8") + answer(2, "8") + hold(3, at("8: Jarvis has spoken") + .7)) +
    note(1000, 480, "One line changes, one is new", g(0, w="नई लाइन", fx="pop", until=1), YEL, size=52) +
    "".join(note(60, 110 + i * 125, t, g(3, w=w, fx="pop"), c, size=46) for i, (t, w, c) in enumerate((("🧑‍🏫 Python teacher", "टीचर", YEL), ("🏪 shop helper", "दुकान", CYA), ("💼 interview partner", "इंटरव्यू", GRN), ("👵 grandmother who tells stories", "कहानी", "#ffb35c")))), 6))

# ---- good to know
moon = lambda x, ok, t, a: f'<div class="moon" style="left:{x}px;border-color:{GRN if ok else RED}" {a}><b style="color:{GRN if ok else RED}">{"✓" if ok else "✗"}</b>{t}</div>'
S.append(scene("limits", ch("GOOD TO KNOW", "Three honest things") +
    f'<div class="q" style="position:absolute;left:60px;top:260px;font-size:44px" {g(0, w="चाँद", fx="pop", until=1)}>🎤 चाँद क्यों चमकता है? &nbsp;asked three times</div>' +
    moon(60, 1, "चाँद सूर्य के प्रकाश को परावर्तित करता है।", g(0, w="तीन बार", fx="pop", until=1)) + moon(670, 0, "चाँद अपनी रोशनी पृथ्वी से परावर्तित करता है।", g(0, w="एक बार", fx="pop", until=1)) + moon(1280, 1, "चाँद सूर्य के प्रकाश को परावर्तित करता है।", g(0, w="तीन बार", d=.4, fx="pop", until=1)) +
    note(560, 800, "Check what matters", g(0, w="जाँचिए", fx="pop", until=1), YEL, size=60) +
    f'<div class="q" style="position:absolute;left:60px;top:300px;font-size:58px" {g(1, w="परीक्षा", fx="pop", until=2)}>🎤 परीक्षा के <u>समय</u> क्या खाऊँ?</div><div class="q" style="position:absolute;left:60px;top:470px;font-size:58px;background:#1f3a68;color:#fff" {g(1, w="घड़ी", fx="pop", until=2)}>🤖 अभी 15 बजकर 20 मिनट हुए हैं। 😅</div>' + note(60, 700, "Our code sees words, not the meaning", g(1, w="मतलब", fx="pop", until=2), YEL, size=56) +
    note(60, 280, "🎤 Window open = microphone open", g(2, w="माइक", fx="pop"), YEL, 1100, 56) + note(60, 430, "🔒 The sound stays on your laptop", g(2, w="लैपटॉप से", fx="pop"), GRN, 1100, 56) + note(60, 580, "✖️ Close the window to stop Jarvis", g(2, w="विंडो बंद", fx="pop"), CYA, 1100, 56), 6))

# ---- your turn
tick = lambda i, t, w: f'<div class="tick" style="top:{260 + i * 150}px" {g(0, w=w, fx="pop")}><b>✓</b>{t}</div>'
S.append(scene("challenge", ch("YOU BUILT THIS", "And you know every line") + tick(0, "It listens", "सुनता") + tick(1, "It picks the right job", "सही काम") + tick(2, "It thinks", "सोचता") + tick(3, "It speaks", "बोलता") +
    f'<div class="chal" {g(1, fx="pop")}><h3>Your challenge 🏆</h3><p>"जार्विस, आज तारीख क्या है?"</p><pre>{hi(chr(68) + "ATE = [" + chr(34) + "तारीख" + chr(34) + ", ...]")}\n\n{hi("elif any(word in text for word in DATE):")}\n    answer = <i>?</i></pre><small {g(1, w="सातवीं", fx="pop")}>Stuck? Copy steps/step7_date.py<br>next to ears.py and run it</small></div>', 6))

# ---- the way on
S.append(scene("outro", f'<div class="end1" {g(0, fx="pop", until=1)}>You wrote it.<br>You got stuck.<br>You repaired it.<small>That is what programmers do every day.</small></div>' +
    f'<div class="road" {g(1, fx="pop")}><div class="stn ok"><b>✓</b><h3>1 · Build Jarvis</h3><p>it hears, thinks, speaks</p></div><svg width="150" height="60" viewBox="0 0 150 60"><path d="M6 30H132M108 8L134 30L108 52" stroke="{YEL}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="stn"><b>🖐️</b><h3>2 · Jarvis gets hands</h3><p>opens apps, files and songs</p></div></div>' +
    note(560, 760, "Keep your my_jarvis.py ready", g(1, w="तैयार रखिए", fx="pop"), YEL, size=52), 6))

JS = FILMJS + r"""(function(){const cl=x=>Math.max(0,Math.min(1,x));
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
.whole{{position:absolute;inset:0 0 70px 0;background:#181818;display:flex;gap:30px;padding:26px 40px;font:500 30px/38.6px JB,'Noto Sans Devanagari';white-space:pre;font-variant-ligatures:none;z-index:4}}.whole .ln{{color:#6e7681;text-align:right;width:50px}}
.moon{{position:absolute;top:400px;width:580px;height:330px;box-sizing:border-box;border:5px solid;border-radius:26px;background:#142746;padding:26px 34px;font:600 44px/1.4 'Noto Sans Devanagari'}}.moon b{{display:block;font-size:64px;line-height:1.1}}
.tick{{position:absolute;left:60px;width:720px;box-sizing:border-box;background:#142746;border-radius:24px;padding:22px 34px;font:800 50px Inter}}.tick b{{color:{GRN};margin-right:24px}}
.chal{{position:absolute;left:840px;top:250px;width:1020px;height:630px;box-sizing:border-box;background:#0d1a2e;border:5px solid #ffd43b;border-radius:30px;padding:34px 44px}}.chal h3{{font:800 54px Inter;color:#ffd43b}}.chal p{{font:700 46px 'Noto Sans Devanagari',Inter;margin:18px 0 24px}}.chal pre{{font:600 35px/1.5 JB,'Noto Sans Devanagari';font-variant-ligatures:none;background:#181818;border-radius:18px;padding:20px 26px}}.chal pre i{{font:900 44px Inter;color:#ffd43b}}.chal small{{display:block;font:700 34px/1.35 JB;color:{CYA};margin-top:18px}}
.end1{{position:absolute;inset:0 0 70px 0;display:grid;place-content:center;text-align:center;font:900 82px/1.3 'Inter Display',Inter;padding:0 160px}}.end1 small{{display:block;font:700 48px Inter;color:#ffd43b;margin-top:30px}}
.road{{position:absolute;left:0;right:0;top:230px;display:flex;justify-content:center;align-items:center;gap:40px}}.stn{{width:660px;height:420px;box-sizing:border-box;border-radius:34px;background:#142746;border:6px solid #ffd43b;text-align:center;padding-top:40px}}.stn.ok{{border-color:{GRN}}}.stn b{{font-size:130px;line-height:1.1}}.stn.ok b{{color:{GRN}}}.stn h3{{font:800 54px Inter;margin-top:14px}}.stn p{{font:600 36px Inter;color:#dbe6f5;margin-top:12px}}
.brand{{left:auto!important;right:36px;top:auto!important;bottom:9px;z-index:40}}</style>"""

for part_ in S:                                                # every cue word must really be spoken in its line
    k = re.search(r'data-scene="(\w+)"', part_)[1]
    for t in re.findall(r"<[^>]*data-s=[^>]*>", part_):
        s, w = re.search(r'data-s="(\d+)"', t)[1], re.search(r'data-w="([^"]+)"', t)
        if k != "intro" and (int(s) >= len(SAY[k]) or (w and w[1] not in SAY[k][int(s)])):
            raise SystemExit(f"{k} line {s}: '{w and w[1]}' is not spoken")
page = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style>{CSS2}</head><body><div class="bgfx"></div>
<div class="brand"><img src="../../assets/brand/logo_v2.png" style="height:50px">Python for <i>AI</i></div>
{"".join(S)}<script>{LIVEJS}{JS}</script></body></html>"""
(HERE / "templates" / f"{VID}.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S))
