#!/usr/bin/env python3
"""Builds templates/pfa_phone_app.html, "Build an app only with your phone". The left side is one real film of an Android 14 screen (studio/film/pfa_phone_app):
an empty file, every line typed, every run real. The right side explains: what a line does, and what lies in the list at this moment."""
import html
import json
import re
import subprocess
from pathlib import Path

import clips
from film import FILMCSS, FILMJS, Film

HERE = Path(__file__).resolve().parent
VID, PRO = "pfa_phone_app", HERE.parent / "projects/kharcha-phone-app/kharcha"
src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, ch, g, INTRO, LIVEJS = (NS[k] for k in ("CSS", "ch", "g", "INTRO", "LIVEJS"))
SPEC = json.loads((HERE / f"specs/{VID}.json").read_text(encoding="utf-8"))
val = lambda x: x if isinstance(x, str) else next(iter(x.values()))
SAY = {s["id"]: [val(x) for x in s["say"]] for s in SPEC["scenes"]}
F = Film(VID, SAY)
RED, GRN, YEL, CYA, INK = "#ff8f8f", "#58c17c", "#ffd43b", "#7ee7ff", "#13213a"
STEP5 = (PRO / "steps/step5_looks_good.html").read_text(encoding="utf-8").rstrip("\n").split("\n")
assert len(STEP5) == 25
S = []
ONC = 'onclick="add()"'

# ---- how long every line is spoken, so that the typing on the film fits to it
LEN = {}
for sid, i, v, text, key in clips.items(SPEC):
    f = HERE / f"voice/{VID}/{key}.opus"
    LEN[sid, i] = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)])) if f.exists() else len(text) * .07

# ---- the parts of the phone screen (1080 x 2400): [left, top, width]
CODE, PAGE, FULL = [0, 312, 1080], [0, 134, 1080], [-743, 0, 2566]
TOP, MID, LOW = [-210, 0, 1500], [-210, 500, 1500], [-210, 997, 1500]
H = 1010
at = F.at
NAMES = ["Screen", "Adds", "List", "Remembers", "Looks", "Icon", "Yours"]


def bar(on=0):
    return '<div class="way">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 < on else ""}"><b>{"✓" if i + 1 < on else i + 1}</b>{n}</span>' for i, n in enumerate(NAMES)) + "</div>"


def piece(sid, line, a, b, z=None, word=None, share=(0, .95), d=0.0, label=""):
    """Film from second a to b, spread over a share of the spoken line."""
    sec = LEN[sid, line] * (share[1] - share[0])
    r = max(.05, (b - a) / sec)
    return [(line, word, d + (0 if word else LEN[sid, line] * share[0]), a, b, r, z, *([label] if label else []))]


def path(sid, line, stops, share=(0, .95)):
    """One run through the film, with another part of the screen at some seconds: [second, part], ..., [last second]."""
    a, b, sec = stops[0][0], stops[-1][0], LEN[sid, line] * (share[1] - share[0])
    r = (b - a) / sec
    return [(line, None, LEN[sid, line] * share[0] + (t - a) / r, t, n[0], r, z) for (t, z), n in zip(stops, stops[1:])]


hold = lambda line, t, z=None, word=None, d=0.0: [(line, word, d, t, t, 1, z)]
scene = lambda sid, body, on=0: f'<section class="scene" data-scene="{sid}">{body}{bar(on)}</section>'
film = lambda sid, keys, more="", a="": F.show(sid, 0, 0, 1080, H, sorted(keys, key=lambda k: k[0]), a, more)
note = lambda y, t, a, c=YEL, x=1120, w=740, size=42: f'<div class="note" style="left:{x}px;top:{y}px;width:{w}px;box-sizing:border-box;border-color:{c};font-size:{size}px" {a}>{t}</div>'
mono = lambda t, c="#ffd43b": f'<span style="font-family:JB;color:{c};font-variant-ligatures:none">{html.escape(t)}</span>'
ring = lambda y, h, a, x=6, w=1068: f'<div class="ring" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {a}></div>'
row = lambda n, z=CODE: 335 + (n - 1) * 51.4 - z[1]           # where a line of the editor stands, when nothing is scrolled
beads = lambda y, name, nums, a, c=CYA, more="": f'<div class="beads" style="top:{y}px;border-color:{c}" {a}><em>{name}</em>{"".join(f"<b>{n}</b>" for n in nums) or "<i>empty</i>"}{more}</div>'
pop = lambda s, w=None, u=None, d=None: g(s, **({"w": w} if w else {}), fx="pop", **({"until": u} if u else {}), **({"d": d} if d is not None else {}))
pause = lambda t="Pause and type", more="": f'<div class="pause" style="{more}" data-live="pause"><svg viewBox="0 0 120 120" width="120" height="120"><circle cx="60" cy="60" r="50" fill="none" stroke="#ffffff30" stroke-width="12"/><circle class="arc" cx="60" cy="60" r="50" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round" stroke-dasharray="314" transform="rotate(-90 60 60)"/><rect x="42" y="38" width="12" height="44" rx="4" fill="{INK}"/><rect x="66" y="38" width="12" height="44" rx="4" fill="{INK}"/></svg><div>{t}<small>then press play</small></div></div>'

def code(x):
    """Simple colours for one line of HTML or JavaScript."""
    e = html.escape(x, quote=False)
    e = re.sub(r'("[^"]*")', r'<span style="color:#9fdc8f">\1</span>', e)
    e = re.sub(r"(&lt;/?)(\w+)", r'\1<span style="color:#7ee7ff">\2</span>', e)
    return re.sub(r"\b(function|let|for|of|if|return)\b", r'<span style="color:#ff9ecb">\1</span>', e) or "&nbsp;"


# ---- the opening: the finished app, from the icon, in airplane mode
S.append(scene("hook", film("hook", piece("hook", 0, at("6: icon") + .2, at("6: icon") + 1.4, TOP) + piece("hook", 1, at("7: tiles") + 1.2, at("7: airplane"), TOP, share=(0, .3)) + piece("hook", 1, at("7: no net") + .3, at("7: works") - .5, TOP, share=(.32, .98)) + hold(2, at("5: typed"), CODE)) +
    note(150, "My own app.<br>Not from the Play Store", g(0, d=.2, fx="pop", until=1), YEL, size=58) + note(420, "Written on this phone", g(0, w="इसी फ़ोन", fx="pop", until=1), GRN, size=50) +
    ring(120, 250, g(0, w="आइकन", fx="pop", until=1), 166, 200) +
    note(150, "✈️ Airplane mode ON", g(1, w="एयरप्लेन", fx="pop", until=2), RED, size=58) + note(330, "It opens", g(1, w="खुलता", fx="pop", until=2), GRN, size=52) + note(470, "It adds", g(1, w="नया", fx="pop", until=2), GRN, size=52) + note(610, "It remembers", g(1, w="पुराने", fx="pop", until=2), GRN, size=52) +
    f'<div class="big25" {g(2, w="पच्चीस", fx="pop")}>25<small>lines, typed by you</small></div>' + note(560, "No laptop", g(2, d=.2, fx="pop"), YEL, w=350, size=44) + note(560, "No new account", g(2, w="अकाउंट", fx="pop"), CYA, x=1490, w=390, size=38) + note(700, "₹0", g(2, w="रुपया", fx="pop"), GRN, w=350, size=50)).replace(bar(0), '<div class="way"></div>'))
S.append(INTRO)

# ---- what is ready, and what you write
job = lambda i, ic, t, w: f'<div class="part" style="left:{80 + i * 600}px;width:560px;border-color:{YEL};background:#2a2a16" {g(0, w=w, fx="pop")}><div style="font-size:110px;line-height:1.1">{ic}</div><h3 style="color:{YEL};font-family:Inter">{t}</h3><p>you write this</p></div>'
S.append(scene("plan", ch("THE PLAN", "An expense app has three jobs") + job(0, "⌨️", "Take a number", "रक़म") + job(1, "➕", "Add it up", "जोड़ना") + job(2, "🧠", "Remember it", "याद") +
    note(660, "✓ ready for you: the colours and the icon", g(0, w="तैयार", fx="pop", until=1), CYA, x=430, w=1060, size=46) +
    f'<div class="lockd" style="top:680px" {g(1, d=.1, fx="pop")}><span>💨</span><div>Halfway, the app forgets everything<small>Why? You will find out yourself.</small></div></div>', 0))

# ---- get ready
need = lambda y, ic, t, p, w: f'<div class="need" style="top:{y}px" {g(0, w=w, fx="pop", until=1)}><span>{ic}</span><div>{t}<small>{p}</small></div></div>'
S.append(scene("ready", film("ready", hold(0, at("s: start"), MID) + piece("ready", 1, at("s: settings") - 2, at("s: off") + 1, MID) + path("ready", 2, [[at("0: acode") - .3, TOP], [at("0: folder") - .4, LOW], [at("0: allowed") - .5, TOP], [at("0: allowed") + .6]]) + path("ready", 3, [[at("0: allowed") + .8, FULL], [at("0: opened") + .2, TOP], [at("0: empty")]])) +
    f'<div style="position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:5" {g(0, until=1)}></div>' + need(110, "📱", "An Android phone with Chrome", "any normal phone is enough", "एंड्रॉइड") + need(330, "📝", "Acode, a free code editor", "Play Store or F-Droid", "एकोड") + need(550, "🗂️", "The ZIP from the description", "Files app: tap the ZIP, then Extract", "ज़िप") +
note(60, "Two switches first", g(1, d=.1, fx="pop", until=2), YEL, size=50) + note(190, f"{mono('Settings')} › {mono('Editor Settings')}", g(1, w="एडिटर सेटिंग्स", fx="pop", until=2), YEL, size=38) + note(430, f"{mono('Live autocompletion')}: <b style='color:{RED}'>OFF</b>", g(1, w="लाइव", fx="pop", until=2), RED, size=40) + note(550, f"Otherwise {mono('list')} becomes {mono('FileList', RED)}", g(1, w="वरना", fx="pop", until=2), CYA, size=38) + note(310, f"{mono('Text wrap')}: <b style='color:{GRN}'>ON</b>", g(1, w="टेक्स्ट रैप", fx="pop", until=2), GRN, size=40) +
    note(60, f"<b>1</b> &nbsp;{mono('Open folder')}", g(2, w="ओपन", fx="pop", until=3), YEL) + note(180, f"<b>2</b> &nbsp;{mono('+')} › {mono('Add path')}", g(2, w="प्लस", fx="pop", until=3), YEL) + note(300, f"<b>3</b> &nbsp;{mono('Select folder')}", g(2, w="सिलेक्ट", fx="pop", until=3), YEL) + note(420, f"<b>4</b> &nbsp;Download › {mono('kharcha')}<br><small>“Can’t use this folder” on Download is normal</small>", g(2, w="डाउनलोड", fx="pop", until=3), YEL) + note(590, f"<b>5</b> &nbsp;{mono('Use this folder')}, {mono('Allow')}", g(2, w="इजाज़त", fx="pop", until=3), YEL) +
    note(60, f"<b>6</b> &nbsp;{mono('OK')}, tap {mono('kharcha')}", g(3, d=.1, fx="pop"), YEL) + note(180, "<b>7</b> &nbsp;the round tick ✓ below", g(3, w="टिक", fx="pop"), YEL) + note(300, "<b>8</b> &nbsp;☰ side menu, then ⋮ of the folder", g(3, w="साइड", fx="pop"), YEL, size=38) + note(420, f"<b>9</b> &nbsp;{mono('New file')}: {mono('index.html')}", g(3, w="न्यू", fx="pop"), GRN) ))

# ---- step 1
S.append(scene("one", film("one", piece("one", 0, at("1: typing") - .5, at("1: closed"), CODE) + hold(1, at("1: closed") + .5, CODE) + piece("one", 2, at("1: closed") + 1.0, at("1: typed"), CODE) + piece("one", 3, at("1: typed"), at("1: saved"), TOP, share=(0, .3)) + piece("one", 3, at("1: play") - .2, at("1: runs") + 3, TOP, share=(.3, .95)) + piece("one", 4, at("1: runs") + 3, at("1: nothing"), PAGE, share=(0, .45)) + hold(4, at("1: typed"), CODE, "वीडियो रोकिए")) +
    note(80, f'{mono("<h1>")} = a big heading', g(0, w="एच-वन", fx="pop", until=2), YEL) + note(200, f'{mono("id")} = its name: {mono("total", GRN)}', g(0, w="टोटल", fx="pop", until=2), GRN) + note(360, f'The editor writes {mono("</h1>")} itself', g(1, w="एडिटर", fx="pop", until=2), CYA) + note(480, "Tap at the end of the line, ⏎", g(1, w="आख़िर", fx="pop", until=2), YEL) +
    note(80, f'{mono("<input>")} = you type a number', g(2, w="रक़म", fx="pop", until=3), YEL) + note(200, f'{mono("<button>")} = you press it', g(2, w="बटन", fx="pop", until=3), YEL) + note(320, f'{mono(ONC)}<br>pressed? Do the job {mono("add", GRN)}', g(2, w="ऐड", fx="pop", until=3), GRN) +
    note(80, "💾 save, below", g(3, d=.1, fx="pop", until=4), YEL, size=50) + note(220, "▶ play, at the top", g(3, w="प्ले", fx="pop", until=4), GRN, size=50) + note(80, f"The button calls {mono('add')}.<br>But nobody has written {mono('add')} yet", g(4, w="ऐड", fx="pop"), RED, size=44) + pause(), 1))

# ---- step 2
S.append(scene("two", film("two", piece("two", 0, at("2: typing"), at("2: add"), CODE) + piece("two", 1, at("2: add"), at("2: show"), CODE) + piece("two", 2, at("2: show"), at("2: last"), CODE) + piece("two", 3, at("2: last"), at("2: typed"), CODE, share=(0, .6)) + piece("two", 3, at("2: play") - .2, at("2: runs") + 2.5, TOP, share=(.62, .98)) + piece("two", 4, at("2: runs") + 2.5, at("2: works"), PAGE) + hold(5, at("2: works"), PAGE) + hold(6, at("2: typed"), CODE)) + note(80, "19 lines so far", g(6, d=.1, fx="pop"), YEL, size=48) + note(220, f"{mono('add')} puts a number into the list", g(6, d=.5, fx="pop"), CYA, size=38) + note(330, f"{mono('show')} counts the list and shows it", g(6, d=.9, fx="pop"), CYA, size=38) +
    note(80, f'{mono("<script>")} = here the page learns to work', g(0, w="स्क्रिप्ट", fx="pop", until=1), YEL, size=38) + note(230, "JavaScript runs in every browser", g(0, w="जावास्क्रिप्ट", fx="pop", until=1), CYA, size=40) + beads(370, "items", [], g(0, w="लिस्ट", fx="pop", until=1)) +
    note(60, f"<b>add</b>, when you press the button", g(1, d=.1, fx="pop", until=2), YEL) + note(190, f"1. text → number, {mono('Number( )')}", g(1, w="नंबर", fx="pop", until=2), GRN, size=38) + note(300, f"2. into the list, {mono('push')}", g(1, w="लिस्ट", fx="pop", until=2), GRN, size=38) + note(410, "3. empty the field", g(1, w="ख़ाना", fx="pop", until=2), GRN, size=38) + note(520, f"4. call {mono('show')}", g(1, w="शो", fx="pop", until=2), GRN, size=38) +
    note(60, "<b>show</b> counts from the start", g(2, d=.1, fx="pop", until=3), YEL) + beads(200, "items", [40, 25], g(2, w="लिस्ट", fx="pop", until=3)) + note(370, f"{mono('sum')} 0 → 40 → 65", g(2, w="जोड़ो", fx="pop", until=3), GRN, size=50) + note(510, f"write it into {mono('total')}", g(2, w="टोटल", fx="pop", until=3), GRN) +
    note(80, f"{mono('show();')} once at the start", g(3, d=.1, fx="pop", until=4), YEL) + note(200, f"type {mono('</script>')} yourself", g(3, w="बंद", fx="pop", until=4), CYA) +
    note(120, "40", g(4, w="चालीस", fx="pop", until=5), YEL, w=240, size=90) + note(120, "+ 25", g(4, w="पच्चीस", fx="pop", until=5), YEL, x=1390, w=310, size=90) + note(320, "= 65", g(4, w="पैंसठ", fx="pop", until=5), GRN, w=420, size=110) +
    beads(120, "items", [40, 25], g(5, w="सिर्फ़ लिस्ट", fx="pop", until=6)) + f'<div class="arrow" style="top:270px" {g(5, w="जोड़ हर", fx="pop", until=6)}>↓</div>' + note(400, "total = 65", g(5, w="जोड़ हर", fx="pop", until=6), GRN, size=64) + note(570, "One truth: the list.<br>The total is always counted from it", g(5, w="इसलिए", fx="pop", until=6), YEL) + pause(), 2))

# ---- when it does not work
bug = lambda i, err, fix, a: f'<div class="bug" style="top:{235 + i * 146}px" {a}><b>{i + 1}</b><code>{err}</code><p>{fix}</p></div>'
S.append(scene("help", ch("IF IT DOES NOT WORK", "Five problems, five repairs") +
    bug(0, "The button does nothing", "A bracket or a quote is missing.<br>Compare with <u>steps/step2_adds.html</u>", g(0, w="चुप", fx="pop")) + bug(1, "04025 instead of 65", "<u>Number( )</u> is missing: the digits are only joined", g(0, w="शून्य चार", fx="pop")) +
    bug(2, "FileList, or an extra add", "Editor Settings: <u>Live autocompletion</u> off", g(1, d=.1, fx="pop")) + bug(3, "&lt;/h1&gt; stands there twice", "The editor wrote it itself. Delete one", g(1, d=.4, fx="pop")) + bug(4, "I see the old page", "Save 💾 first, then play ▶", g(1, d=.7, fx="pop")) + pause("Pause, take a screenshot", "bottom:auto;right:60px;top:26px"), 2))

# ---- step 3
S.append(scene("three", film("three", piece("three", 0, at("3: typing"), at("3: empty it"), CODE) + piece("three", 1, at("3: empty it"), at("3: typed"), CODE) + piece("three", 2, at("3: play") - .2, at("3: runs"), PAGE, share=(0, .2)) + piece("three", 2, at("3: runs") + .3, at("3: works"), PAGE, share=(.22, .97)) + hold(3, at("3: typed"), CODE)) +
    note(80, f'{mono("<ul>")} = a list, still empty', g(0, d=.3, fx="pop", until=1), YEL) + note(80, "1. wipe the old list", g(1, w="साफ़", fx="pop", until=2), RED) + note(200, f'2. one {mono("<li>")} for every number', g(1, w="हर नंबर", fx="pop", until=2), GRN) + note(340, f'{mono("+=")} means: add it at the end', g(1, w="एल-आई", fx="pop", until=2), CYA) +
    note(100, "40 + 25 + 150", g(2, w="चालीस", fx="pop", until=3), YEL, size=56) + note(260, "Now you can check the total<br>with your own eyes", g(2, w="सामने", fx="pop", until=3), GRN, size=46) + note(80, "New: line 4, 14 and 17", g(3, d=.1, fx="pop"), YEL) + pause(), 3))

# ---- everything is gone
S.append(scene("stuck", film("stuck", hold(0, at("3: works") + .2, PAGE) + piece("stuck", 0, at("3: works") + .2, at("3: gone") - .4, PAGE, word="रीलोड", share=(.8, 1)) + hold(1, at("3: gone"), PAGE)) +
    note(120, "Closed today, opened tomorrow", g(0, w="बंद", fx="pop", until=1), YEL) + note(240, "↻ one reload does the same", g(0, w="रीलोड", fx="pop", until=1), YEL) + f'<div class="what" style="left:1120px;top:110px;font-size:120px" {g(1, fx="pop")}>0 !</div>' + note(330, "Three entries gone. No error", g(1, w="ग़ायब", fx="pop"), RED, size=46) + note(460, "Where did the list go?", g(1, w="लिस्ट", fx="pop"), YEL, size=50) + pause("Look for it yourself"), 3))
S.append(scene("why", film("why", hold(0, at("3: typed"), CODE) + hold(1, at("3: gone"), PAGE)) + ring(row(6) - 4, 60, g(0, w="छठी", fx="pop", until=1)) +
    beads(120, "items", [40, 25, 150], g(0, d=.2, fx="pop", until=1)) + note(280, "Page opens → line 6 runs again", g(0, w="फिर से", fx="pop", until=1), YEL, size=38) + beads(420, "items", [], g(0, w="ख़ाली हो", fx="pop", until=1), RED) + note(140, "✓ The adding was right", g(1, w="जोड़ में", fx="pop"), GRN, size=48) + note(290, "✗ Nobody told the app to remember", g(1, w="याद", fx="pop"), RED, size=44), 3))

# ---- step 4
diary = lambda y, t, a: f'<div class="diary" style="top:{y}px" {a}><em>📒 localStorage</em>{t}</div>'
S.append(scene("four", film("four", piece("four", 0, at("4: typing"), at("4: write"), CODE, share=(.3, .95)) + piece("four", 1, at("4: write"), at("4: typed"), CODE, share=(.02, .6)) + piece("four", 2, at("4: play"), at("4: before reload"), PAGE, share=(0, .72)) + piece("four", 2, at("4: before reload"), at("4: still there") - .3, PAGE, share=(.74, 1)) + hold(3, at("4: still there") + .4, PAGE) + hold(4, at("4: typed"), CODE)) +
    diary(70, "&nbsp;", g(0, w="डायरी", fx="pop", until=1)) + note(300, "Every browser has one. It stays when the page is closed", g(0, w="लोकल", fx="pop", until=1), CYA, size=38) + note(480, "Line 6: read from the diary", g(0, w="डायरी से", fx="pop", until=1), YEL) + note(600, f'{mono("||")} nothing there? Then {mono("[]")}', g(0, w="कुछ न", fx="pop", until=1), GRN) +
    beads(60, "items", [40, 25], g(1, d=.2, fx="pop", until=2)) + f'<div class="arrow" style="top:205px" {g(1, w="लिख दो", fx="pop", until=2)}>↓ JSON.stringify</div>' + diary(310, '"[40,25]"', g(1, w="लिख दो", fx="pop", until=2)) + f'<div class="arrow" style="top:560px" {g(1, w="वापस", fx="pop", until=2)}>↑ JSON.parse</div>' + note(690, "The diary keeps only text", g(1, w="सिर्फ़ टेक्स्ट", fx="pop", until=2), CYA) +
    note(120, "💾 ▶ The same three entries", g(2, d=.1, fx="pop", until=3), YEL) + note(240, "↻ and the same reload", g(2, w="रीलोड", fx="pop", until=3), YEL) + note(120, "215 ✓", g(3, d=.05, fx="pop", until=4), GRN, w=430, size=110) + note(330, "Nothing is lost", g(3, w="सब", fx="pop", until=4), GRN, size=50) + note(80, "Change line 6<br>New: line 10", g(4, d=.1, fx="pop"), YEL, size=48) + pause(), 4))

# ---- step 5
S.append(scene("five", film("five", piece("five", 0, at("5: typing"), at("5: end"), CODE, share=(0, .6)) + piece("five", 1, at("5: end"), at("5: typed"), CODE, share=(0, .9)) + piece("five", 2, at("5: play") - 2.6, at("5: play") + .5, TOP) + piece("five", 3, at("5: looks") - .2, at("5: done"), TOP, share=(0, 1.0)) + hold(4, at("5: done"), TOP) + hold(5, at("5: typed"), CODE)) +
    note(80, f"First line: {mono('style.css')}<br>all the colours and sizes", g(0, w="स्टाइल", fx="pop", until=1), YEL) + note(270, "🤖 an AI wrote this file", g(0, w="एआई", fx="pop", until=1), CYA) + note(390, f"The question for the AI: {mono('ask_the_ai.txt')}", g(0, w="माँगा", fx="pop", until=1), CYA, size=38) +
    note(80, f"Last line: {mono('app.js')}", g(1, w="ऐप डॉट", fx="pop", until=2), YEL) + note(200, "✓ its name &nbsp; ✓ its icon", g(1, w="नाम", fx="pop", until=2), GRN) + note(320, "✓ opens without internet", g(1, w="बिना", fx="pop", until=2), GRN) + note(460, f"Type {mono('</script>')} yourself", g(1, w="ख़ुद", fx="pop", until=2), RED) +
    note(80, "💾 save, then ▶ play", g(2, d=.1, fx="pop", until=3), YEL, size=50) + note(160, "The same 25 lines.<br>A new look", g(3, d=.2, fx="pop", until=4), YEL, size=56) +
    note(100, "🤖 Give AI what you can check", g(4, w="परख", fx="pop", until=5), CYA, size=44) + note(240, "The colours: one look is enough", g(4, w="रंग", fx="pop", until=5), GRN) + note(380, "✍️ The sum of your money:<br>you know why it is right", g(4, w="पैसों", fx="pop", until=5), YEL, size=44) +
    f'<div class="whole" {g(5, fx="pop")}><div class="ln">{"".join(f"{i + 1}<br>" for i in range(25))}</div><div>{"".join(f"<div>{code(x)}</div>" for x in STEP5)}</div></div>' + note(60, "25 lines", g(5, d=.3, fx="pop"), YEL, x=1500, w=340, size=52) + pause("Pause and compare"), 5))

# ---- step 6
S.append(scene("six", film("six", path("six", 0, [[at("6: home"), FULL], [at("6: address") - 3.5, TOP], [at("6: page")]]) + piece("six", 1, at("6: page"), at("6: menu"), TOP) + path("six", 2, [[at("6: menu"), TOP], [at("6: install") - .6, LOW], [at("6: icon") - 2.4]], (0, 1.0)) + piece("six", 3, at("6: icon") - 2.4, at("6: icon") + 2, TOP, share=(0, .7))) +
    note(80, "Leave Acode open", g(0, w="खुला", fx="pop", until=1), YEL) + note(200, f"Chrome: {mono('127.0.0.1:8158/index.html')}".replace("Chrome: ", "Chrome:<br>"), g(0, w="पता", fx="pop", until=1), GRN, size=38) + note(350, f"{mono('127.0.0.1')} = this phone itself", g(0, w="यही फ़ोन", fx="pop", until=1), CYA, size=38) + note(460, f"{mono('8158')} = the door of Acode", g(0, w="एकोड से", fx="pop", until=1), CYA, size=38) + note(580, "Page does not open?<br>Press ▶ in Acode once, then try again", g(0, w="आ रहा", fx="pop", until=1), RED, size=36) +
    note(120, "Chrome has its own diary:<br>it starts at 0", g(1, d=.2, fx="pop", until=2), YEL, size=46) + note(80, "<b>1</b> &nbsp;⋮ three dots", g(2, w="तीन", fx="pop", until=3), YEL) + note(200, f"<b>2</b> &nbsp;{mono('Install app')}", g(2, w="इंस्टॉल ऐप", fx="pop", until=3), YEL) + note(320, f"<b>3</b> &nbsp;{mono('Install')}", g(2, w="इंस्टॉल, और", fx="pop", until=3), YEL) + note(440, f"<b>4</b> &nbsp;{mono('Add to home screen')}", g(2, w="ऐड टू", fx="pop", until=3), GRN) + note(590, f"No “Install app”? Then {mono('Add to Home screen')}", g(2, w="ऐड टू", d=.3, fx="pop", until=3), CYA, size=33) +
    note(200, "Your phone.<br>Your icon.<br>Your app.", g(3, d=.2, fx="pop"), GRN, size=72), 6))

# ---- airplane mode
S.append(scene("offline", film("offline", path("offline", 0, [[at("7: all apps") - 1.2, FULL], [at("7: tiles") - 1, TOP], [at("7: airplane")]]) + piece("offline", 1, at("7: airplane"), at("7: no net") + 3, TOP) + piece("offline", 2, at("7: opens") - 4.6, at("7: works") - 1, TOP) + hold(3, at("7: works"), TOP)) +
    note(80, "✗ all apps closed", g(0, w="सारे", fx="pop", until=2), RED, size=48) + note(200, "✗ Acode closed", g(0, w="एकोड", fx="pop", until=2), RED, size=48) + note(320, "✈️ airplane mode ON", g(0, w="एयरप्लेन", fx="pop", until=2), RED, size=48) + note(480, "Does it open?", g(1, w="आइकन", fx="pop", until=2), YEL, size=64) +
    note(100, "It opens ✓", g(2, d=.1, fx="pop", until=3), GRN, size=64) + note(260, "Both entries are there ✓", g(2, w="याद", fx="pop", until=3), GRN, size=46) + note(390, "+ 150 = 215 ✓", g(2, w="दो सौ", fx="pop", until=3), GRN, size=60) + note(100, f"{mono('app.js')} and {mono('sw.js')}<br>keep a copy of every file on the phone", g(3, w="फ़ाइलें", fx="pop"), CYA, size=44) + note(330, "✗ no internet", g(3, w="न इंटरनेट", fx="pop"), YEL, size=46) + note(450, "✗ no company server", g(3, w="सर्वर", fx="pop"), YEL, size=46), 6))

# ---- yours
S.append(scene("yours", film("yours", piece("yours", 0, at("8: editor") + .2, at("8: typed"), CODE, share=(0, .85)) + piece("yours", 1, at("8: orange") - 3, at("8: orange") + .5, TOP, share=(0, .25)) + hold(2, at("8: orange") + .5, TOP)) +
    note(80, f"{mono('style.css')}, line 1", g(0, w="पहली", fx="pop", until=1), YEL) + note(200, f"{mono('#7ee0a1', '#7ee0a1')} → {mono('#ffb35c', '#ffb35c')}", g(0, w="बदलिए", fx="pop", until=1), GRN, size=50) + note(80, "One code, a new colour", g(1, d=.1, fx="pop", until=2), "#ffb35c", size=48) + note(220, f"A whole new look?<br>{mono('ask_the_ai.txt')} + your {mono('index.html')}<br>→ any free AI chat<br>→ its answer into {mono('style.css')}", g(1, w="आस्क", fx="pop", until=2), CYA, size=38) + note(520, "The app behind the icon too?<br>Play ▶ in Acode, then open the icon", g(1, w="जवाब", fx="pop", until=2), YEL, size=36) +
    note(100, "🏪 sales of a shop", g(2, w="दुकान", fx="pop"), YEL, size=50) + note(240, "📚 minutes of study", g(2, w="पढ़ाई", fx="pop"), CYA, size=50) + note(380, "💧 glasses of water", g(2, w="पानी", fx="pop"), GRN, size=50) + note(540, f"No ₹? In {mono('style.css')} delete<br>{mono('#total::before', RED)} and {mono('li::before', RED)}", g(2, w="निशान", fx="pop"), RED, size=40), 7))

# ---- good to know
S.append(scene("limits", ch("GOOD TO KNOW", "Three things to know") + note(320, "📱 Your entries are only on this phone", g(0, w="इसी फ़ोन", fx="pop", until=1), YEL, x=60, w=1500, size=60) + note(490, "Chrome data deleted, or phone lost → entries lost", g(0, w="मिटाया", fx="pop", until=1), RED, x=60, w=1700, size=54) +
    note(320, "🗑️ No button yet to delete a wrong entry", g(1, d=.2, fx="pop"), CYA, x=60, w=1500, size=54) + note(490, "👥 The app is only on your phone", g(1, w="सिर्फ़ आपके", fx="pop"), YEL, x=60, w=1500, size=60) + note(660, "For friends: put the same files on a free website", g(1, w="इंटरनेट", fx="pop"), GRN, x=60, w=1700, size=54), 7))

# ---- the proof, and your turn
S.append(scene("challenge", film("challenge", piece("challenge", 0, at("c: side"), at("c: result") + 2.2, TOP) + piece("challenge", 1, at("c: result") + 2.2, at("c: end"), MID, word="सातवीं", share=(0, .3)) + hold(2, at("c: end"), MID)) +
    note(60, f"Open {mono('check_me.html')}", g(0, w="चेक मी", fx="pop", until=1), YEL) + note(180, "HOLD the play sign ▶", g(0, w="दबाकर", fx="pop", until=1), YEL, size=50) + note(320, "It uses YOUR file, seven checks", g(0, w="सात", fx="pop", until=1), GRN) +
    f'<div class="chal" style="left:1110px;width:770px;top:60px;height:830px" {g(1, w="सातवीं", fx="pop")}><h3>Your challenge 🏆</h3><p>Empty field, 0 and -5<br>must not be saved</p><p style="color:{YEL};margin:10px 0" {g(1, w="शून्य जुड़", fx="pop", until=2)}>empty + Add → 0 in the list</p><p style="color:{RED};margin:10px 0" {g(1, w="घट", fx="pop", until=2)}>-5 + Add → the total falls</p><pre {g(2, w="ऐड की", fx="pop")}>{html.escape("function add() {")}\n  <b style="color:{YEL}">if (</b> <i>?</i> <b style="color:{YEL}">) return;</b>\n  ...</pre><div class="seven" style="bottom:24px" {g(2, w="सात में", fx="pop")}>7 of 7<small>Tell me in the comments</small></div><small style="font-size:29px;margin-top:14px" {g(2, w="रिटर्न", fx="pop")}>return = stop here<br>Stuck? step6_challenge.html</small></div>', 7))

# ---- the way on
S.append(scene("outro", f'<div class="end1" {g(0, fx="pop", until=1)}>You did not only use an app.<br>You built one.<br>It forgot. You found out why.</div>' +
    f'<div class="road" {g(1, fx="pop")}><div class="stn ok"><b>✓</b><h3>1 · Your app</h3><p>on your phone, with its own icon</p></div><svg width="150" height="60" viewBox="0 0 150 60"><path d="M6 30H132M108 8L134 30L108 52" stroke="{YEL}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="stn"><b>🔗</b><h3>2 · A free website</h3><p>one link for everybody</p></div></div>' + note(760, "Keep your folder kharcha", g(1, w="फ़ाइलों", fx="pop"), YEL, x=560, w=800, size=52), 7))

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
.whole{{position:absolute;inset:0 0 70px 0;background:#181818;display:flex;gap:30px;padding:26px 40px;font:500 28px/34.4px JB,'Noto Sans Devanagari';white-space:pre;font-variant-ligatures:none;z-index:4}}.whole .ln{{color:#6e7681;text-align:right;width:50px}}
.moon{{position:absolute;top:400px;width:580px;height:330px;box-sizing:border-box;border:5px solid;border-radius:26px;background:#142746;padding:26px 34px;font:600 44px/1.4 'Noto Sans Devanagari'}}.moon b{{display:block;font-size:64px;line-height:1.1}}
.tick{{position:absolute;left:60px;width:720px;box-sizing:border-box;background:#142746;border-radius:24px;padding:22px 34px;font:800 50px Inter}}.tick b{{color:{GRN};margin-right:24px}}
.chal{{position:absolute;left:840px;top:250px;width:1020px;height:630px;box-sizing:border-box;background:#0d1a2e;border:5px solid #ffd43b;border-radius:30px;padding:34px 44px}}.chal h3{{font:800 54px Inter;color:#ffd43b}}.chal p{{font:700 46px 'Noto Sans Devanagari',Inter;margin:18px 0 24px}}.chal pre{{font:600 35px/1.5 JB,'Noto Sans Devanagari';font-variant-ligatures:none;background:#181818;border-radius:18px;padding:20px 26px}}.chal pre i{{font:900 44px Inter;color:#ffd43b}}.chal small{{display:block;font:700 34px/1.35 JB;color:{CYA};margin-top:18px}}
.end1{{position:absolute;inset:0 0 70px 0;display:grid;place-content:center;text-align:center;font:900 82px/1.3 'Inter Display',Inter;padding:0 160px}}.end1 small{{display:block;font:700 48px Inter;color:#ffd43b;margin-top:30px}}
.road{{position:absolute;left:0;right:0;top:230px;display:flex;justify-content:center;align-items:center;gap:40px}}.stn{{width:660px;height:420px;box-sizing:border-box;border-radius:34px;background:#142746;border:6px solid #ffd43b;text-align:center;padding-top:40px}}.stn.ok{{border-color:{GRN}}}.stn b{{font-size:130px;line-height:1.1}}.stn.ok b{{color:{GRN}}}.stn h3{{font:800 54px Inter;margin-top:14px}}.stn p{{font:600 36px Inter;color:#dbe6f5;margin-top:12px}}
.off{{position:absolute;left:50%;top:18px;transform:translateX(-50%);background:#d8433b;color:#fff;font:900 40px Inter;border-radius:99px;padding:12px 36px;z-index:8;box-shadow:0 14px 40px #000a}}
.bug{{position:absolute;left:60px;width:1800px;height:130px;box-sizing:border-box;background:#142746;border:4px solid #2c4570;border-radius:24px;display:flex;align-items:center;gap:34px;padding:0 34px}}.bug b{{flex:none;width:64px;height:64px;border-radius:50%;background:#ffd43b;color:{INK};display:grid;place-items:center;font:800 38px Inter}}.bug code{{flex:none;width:760px;font:700 40px JB;color:{RED};font-variant-ligatures:none}}.bug p{{font:700 40px/1.25 Inter;color:#fff}}
.seven{{position:absolute;right:44px;bottom:30px;font:900 76px/1 'Inter Display',Inter;color:{GRN};text-align:right}}.seven small{{font:700 32px Inter!important;color:#dbe6f5!important}}
.beads,.diary{{position:absolute;left:1120px;width:740px;box-sizing:border-box;border:5px solid {CYA};border-radius:24px;background:#0d1a2e;padding:18px 26px;font:800 44px JB;color:#fff;z-index:6}}.beads{{display:flex;align-items:center;gap:16px;height:120px}}.beads em{{font:700 38px JB;color:#ffd43b;margin-right:10px}}.beads b{{background:#ffd43b;color:{INK};border-radius:16px;padding:8px 20px}}.beads i{{color:#8fa3c0;font:700 40px Inter}}
.diary{{border-color:#ffb35c;background:#3a2a14;height:200px;font-size:56px;text-align:center}}.diary em{{display:block;font:800 42px Inter;color:#ffb35c;margin-bottom:14px}}
.arrow{{position:absolute;left:1120px;width:740px;text-align:center;font:800 48px JB;color:#ffd43b;z-index:6}}.big25{{position:absolute;left:1120px;top:60px;font:900 380px/1 'Inter Display',Inter;color:#ffd43b;z-index:7}}.big25 small{{display:block;font:800 52px Inter;color:#fff;margin-top:6px}}
.film{{background:radial-gradient(700px 800px at 50% 45%,#1c3560,#0b1424)!important}}.need{{left:300px!important;width:1320px!important;font-size:52px!important}}.film .fast{{left:50%}}.whole{{right:auto!important;width:1080px;font-size:29px!important;line-height:36.5px!important;padding:40px 36px!important;box-sizing:border-box}}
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
