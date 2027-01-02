#!/usr/bin/env python3
"""Builds templates/pfa_person_alert.html, "Person Detection Alert in Python", version 2: one real film of a Windows screen (studio/film/pfa_person_alert), VS Code, the picture window of the program and the practice phone with its photos.
Look of its own: the phone that fills with messages, and the photo of a foot, very large."""
import re as re_
from pathlib import Path

VID, NAMES = "pfa_person_alert", ["See", "Photo", "Send", "Pause", "Good photo", "Phone camera"]
exec((Path(__file__).resolve().parent / "film_page.py").read_text(encoding="utf-8"))
KIT = HERE.parent / "projects/person-alert/build_it"
FINAL = (KIT / "steps/step5_better.py").read_text(encoding="utf-8").rstrip("\n").split("\n")
assert sum(1 for x in FINAL if x.strip()) == 24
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

CARD = [1412, 214, 456]                                                            # the newest photo on the practice phone

# ---- the complete flow
FL = flow_.Flow(SAY, {"cam": (230, 330, "📷", "Camera", "or door.mp4", "#7ee7ff"), "yolo": (640, 330, "👁️", "YOLO", "finds people", "#ff9d6b"), "py": (1050, 480, "🐍", "Your Python", "24 lines", YEL), "box": (760, 760, "🖼️", "photos", "a folder", "#58c17c"), "send": (1390, 760, "✉️", "send", "a ready file", "#b79bff"), "phone": (1690, 430, "📱", "Message", "with a photo", "#8fb4ff")},
    {"p": ("cam", "yolo", 0), "n": ("yolo", "py", .12), "s": ("py", "box", 0), "m": ("py", "send", 0), "f": ("send", "phone", .15)}, size=(290, 185))

# ---- the opening: one visit, one photo
S.append(scene("hook", full("hook", piece("hook", 0, at("a: sent") - 2, at("a: sent") + 2.2, ALL) + piece("hook", 1, at("a: phone") + .5, at("a: seen") + .8, ALL, share=(0, .95))) + f'<div class="band" style="bottom:110px;right:640px" {pop(1, "चौबीस", 2)}>You type it: <b>24 lines</b></div>' +
    full("hook", piece("hook", 2, at("3: sent") + 1, at("3: seen"), ALL, share=(0, .5)) + hold(2, at("4: foot") + 1, CARD, "ऐसी"), g(2, d=0), "background:#10203a;") + f'<div class="ring" style="left:110px;top:590px;width:180px;height:350px;z-index:9" {pop(2, "सिर्फ़")}></div><div class="band" style="border-color:{RED};bottom:auto;top:80px;left:760px;right:120px" {pop(2, "सिर्फ़")}>Who is <b style="color:{RED}">this?</b></div>'))
S.append(INTRO)

need = lambda y, ic, t, p, a: f'<div class="need" style="top:{y}px;z-index:11" {a}><span>{ic}</span><div>{t}<small>{p}</small></div></div>'
S.append(scene("ready", full("ready", piece("ready", 0, at("0: folder") - .5, at("0: folder") + 3, ALL, "ज़िप", share=(0, .2)) + piece("ready", 0, at("0: start"), at("0: ready") + 1, ALL, "स्टार्ट", share=(0, .55)), g(0, w="ज़िप", until=1)) + need(90, "🐍", "Python and VS Code", "free. Python setup: tick “Add python.exe to PATH”", g(0, w="पाइथन", until=1, fx="pop")) +
    note(880, "ZIP: link in the description, then Extract All", g(0, w="ज़िप", until=1, fx="pop"), CYA, x=40, w=900, size=36) + note(880, "5 to 10 minutes at home, here it was loaded before. Mac, Linux: sh start_here.sh", g(0, w="पहली", until=1, fx="pop"), YEL, x=960, w=920, size=32) +
    need(90, "📂", "VS Code: File › Open Folder", "choose build_it (in our film it is called guard)", pop(1, "बिल्ड")) + need(330, "✨", "New File: my_guard.py", "empty, you fill it", pop(1, "नई")) + need(570, "🚪", "No camera yet: door.mp4", "one free photo, and the camera turns over it", pop(1, "दरवाज़े"))))

# ---- step 1
S.append(scene("one", left("one", piece("one", 0, at("1: typing"), at("1: typing") + 8.6, CODE) + piece("one", 1, at("1: typing") + 8.6, at("1: typed"), CODE)) + win("one", piece("one", 2, at("1: window") + 3.2, at("1: window") + 9.5, WIN, share=(0, .9)), g(2, d=0)) +
    n1(60, f"{mono('YOLO')}: a model that<br>knows 80 things", 0, "योलो", 1, CYA) + n1(240, f"{mono('Camera(...)')}:<br>a ready file", 0, "और कैमरा", 1) + n1(60, f"{mono('classes=[0]')}<br>only people", 1, "शून्य", 2, CYA, 42) + n1(240, f"{mono('conf=0.5')}<br>at least 50% sure", 1, "आधा", 2, YEL, 42) + n1(420, f"{mono('len(result.boxes)')}<br>how many?", 1, "गिनो", 2, GRN, 42) + n1(600, f"{mono('verbose=False')}: no extra text<br>{mono('[0]')} at the end: first answer<br>{mono('if not show')}: you closed<br>the window, so stop", 1, "गिनो", 2, "#7d93b5", 34, .8) +
    n1(60, "0 … 1 at the door ✓", 2, "और कोई", None, GRN, 50) + n1(190, "0.92 = 92% sure", 2, "डिब्बा", None, YEL, 46) + n1(320, "Stop: press Q", 2, "डिब्बा", None, "#7d93b5", 42, .6) + n1(450, "Save: Ctrl + S. Then<br>Terminal › New Terminal:<br>" + mono("python my_guard.py") + "<br>Mac, Linux: python3", 2, "चलाइए", None, CYA, 40) + listing("1_see", g(2, d=round(LEN["one", 2] - .3, 2))) + pause("Pause and type", "z-index:13"), 1))

S.append(scene("flow", FL.map("flow", [(0, "कैमरा", ["cam"], []), (0, "योलो", ["yolo"], ["p"]), (1, "पाइथन", ["py"], ["n"]), (1, "फ़ोटो", ["box"], ["s"]), (1, "सेंड", ["send"], ["m"]), (1, "फ़ोन", ["phone"], ["f"])]), 1))

# ---- step 2
S.append(scene("two", FL.here("box") + left("two", piece("two", 0, at("2: typing"), at("2: typed"), CODE)) + F.show("two", 0, 0, 1240, 850, piece("two", 1, at("2: window") + 6.5, at("2: window") + 9, WIN, share=(0, .2)) + hold(1, at("2: files") + 1.5, [0, 395, 700], "फ़ोटोज़") + hold(1, at("2: photo") + 2, [100, 30, 1560], "हर"), g(1, d=0), "z-index:7;") +
    n1(60, f"at the top:<br>{mono('import time')}", 0, "ऊपर", 1, CYA, 40) + n1(240, f"{mono('%H-%M-%S')}<br>hour, minute, second", 0, "घंटा", 1, YEL, 42) + n1(420, f"{mono('result.save(name)')}<br>makes the folder, too", 0, "रिज़ल्ट", 1, GRN, 38) + n1(60, "📂 Click the folder photos<br>in the list on the left", 1, "फ़ोटोज़", None, CYA, 40) + n1(300, f"{mono('11-01-39.jpg')}<br>11:01 and 39 seconds", 1, "कितने", None, GRN, 44) + listing("2_photo", g(1, d=round(LEN["two", 1] - .3, 2))) + pause("Pause and type", "z-index:13"), 2))

# ---- step 3 and the flood
S.append(scene("three", FL.here("send", "phone") + left("three", piece("three", 0, at("3: typing"), at("3: typed"), CODE)) + full("three", piece("three", 1, at("3: sent") - 2.6, at("3: sent") + 1, ALL), g(1, d=0)) + n1(60, f"at the top:<br>{mono('from send import send')}", 0, "इम्पोर्ट", 1, CYA, 36) + n1(240, "1. what to write", 0, "क्या", 1, YEL, 46) + n1(350, "2. which photo", 0, "कौन", 1, GRN, 46) +
    note(880, "Practice phone: a window on your computer", pop(1, "कोई", None), YEL, x=60, w=1180, size=36) + note(736, "Real Telegram: READ_ME_FIRST.txt, 4 steps. The photo then goes through Telegram’s servers", pop(1, "असली"), CYA, x=60, w=1180, size=36) + listing("3_send", g(1, d=round(LEN["three", 1] - .3, 2)), more="width:1920px!important") + pause("Pause and type", "z-index:13"), 3))
S.append(scene("flood", full("flood", piece("flood", 0, at("3: sent") + 1, at("3: closed") + .4, ALL, share=(0, .24)) + hold(0, at("3: flood") + 2, ALL, "अठहत्तर"), g(0, d=0, until=1)) + f'<div class="huge" {g(0, w="अठहत्तर", until=1, fx="pop")}>78<small>messages. One person.</small></div>' +
    F.show("flood", 0, 0, 1240, 830, hold(1, at("3: flood") + 2, [0, 262, 1120]), g(1, d=0)) + n1(60, "up to 10 pictures<br>every second", 1, "कई", None, CYA, 46) + n1(240, "the same person<br>in every picture", 1, "वही", None, YEL, 46) + n1(420, f"{mono('if people:')}<br>send … send … send …", 1, "दिखे", None, RED, 44), 3))

# ---- step 4 and the foot
S.append(scene("four", FL.here("py") + left("four", piece("four", 0, at("4: typing"), at("4: typed"), CODE)) + full("four", piece("four", 1, at("4: sent") - 3, at("4: phone") + 3, ALL), g(1, d=0)) + n1(60, f"{mono('last')}: when was the<br>last message sent?<br>{mono('last = 0')} above the loop", 0, "लास्ट", 1, CYA, 42) + n1(300, f"{mono('now - last > 20')}<br>only then the next one", 0, "बीस", 1, YEL, 40) + n1(470, f"{mono('last = now')}<br>below send(...)", 0, "तभी", 1, GRN, 40) + n1(640, "At home: 300 = 5 minutes", 0, "पाँच", 1, "#7d93b5", 38) +
    note(880, "1 message ✓ &nbsp; door.mp4 starts again after 27 s: that is a new visit", pop(1, "एक मैसेज"), GRN, x=60, w=1280, size=38) + listing("4_pause", g(1, d=round(LEN["four", 1] - .3, 2)), more="width:1920px!important") + pause("Pause and type", "z-index:13"), 4))
S.append(scene("foot", F.show("foot", 0, 0, 1920, 1010, hold(0, at("4: foot") + 1, CARD), g(0, d=0, until=1), "z-index:7;") + f'<div class="ring" style="left:110px;top:590px;width:180px;height:350px;z-index:9" {pop(0, "एक", 1)}></div><div class="band" style="border-color:{RED};bottom:auto;top:80px;left:760px;right:120px" {pop(0, "बताइए", 1)}>A foot. Who was it?</div>' +
    F.show("foot", 0, 0, 1240, 830, piece("foot", 1, at("4: sent") - 3, at("4: sent") - .84, WIN, share=(0, .24)) + hold(1, at("4: sent") - .78, [30, 440, 700], None, LEN["foot", 1] * .25), g(1, d=0)) + n1(60, "The edge of the picture:<br>a foot comes in", 1, "किनारे", None, CYA, 44) + n1(240, "YOLO: a person! ✓", 1, "पहचान", None, GRN, 48) + n1(360, "The guard sends the<br>very first picture", 1, "पहली", None, YEL, 46) + n1(540, "Right, but of no use", 1, "सही", None, RED, 50), 4))

# ---- step 5
S.append(scene("five", FL.here("py") + left("five", piece("five", 0, at("5: typing"), at("5: typed"), CODE)) + full("five", piece("five", 1, at("5: sent") - 2.6, at("5: sent") + 1.4, ALL, share=(0, .36)) + hold(1, at("5: whole") + 1, CARD, "पूरी"), g(1, d=0)) + n1(60, f"{mono('seen')}: in how many<br>pictures in a row?<br>{mono('seen = 0')} at the top, too", 0, "सीन", 1, CYA, 42) + n1(300, "a person: + 1<br>nobody: 0", 0, "जोड़ो", 1, GRN, 46) + n1(480, f"{mono('if people and')}<br>becomes<br>{mono('if seen > 10 and')}", 0, "इफ़", 1, YEL, 40) + n1(720, "10 pictures: 1 to 2 seconds", 0, "दस", 1, "#7d93b5", 36) +
    f'<div class="band" style="border-color:{GRN};z-index:10;bottom:auto;top:80px;left:860px;right:120px" {pop(1, "पूरी")}>The whole person <b style="color:{GRN}">✓</b></div>' + listing("5_better", g(1, d=round(LEN["five", 1] - .3, 2)), more="width:1920px!important") + pause("Pause and type", "z-index:13"), 5))

S.append(scene("check", FL.here("py") + left("check", piece("check", 0, at("c: run") - .2, at("c: result") + .5, [0, 50, 860]) + hold(1, at("c: result") + 3, [0, 50, 860]), h=1010) + '<div class="cov"></div>' + n1(60, mono("python check_me.py"), 0, "चेक", None, YEL, 46) + n1(190, "an invented door:<br>two visits, a dog,<br>wrong pictures", 0, "नक़ली", None, CYA, 42) +
    n1(430, "6 of 7: your guard<br>is right", 1, "छह", None, GRN, 50) + n1(640, "7 = your challenge", 1, "सातवाँ", None, YEL, 46), 5))

# ---- step 6: the old phone
app = lambda y, n, t, p, a: f'<div class="need" style="left:620px!important;width:1180px!important;top:{y}px;height:200px" {a}><span>{n}</span><div>{t}<small>{p}</small></div></div>'
S.append(scene("six", FL.here("cam") + f'<div {g(0, d=0, until=1)}><div class="old"><i></i><b>📷</b><small>old Android phone</small></div></div>' + app(130, "1️⃣", "Play Store: IP Webcam", "free, with advertisements, by Pavel Khlebovich", g(0, w="ऐप", until=1, fx="pop")) + app(370, "2️⃣", "Local broadcasting: login, password", "without them everybody in your Wi-Fi can watch", g(0, w="लॉगिन", until=1, fx="pop")) + app(610, "3️⃣", "Start server", "keep the phone on its charger", g(0, w="स्टार्ट", until=1, fx="pop")) +
    F.show("six", 0, 0, 1920, 1010, piece("six", 1, at("6: typing"), at("6: typed") + 1.5, [0, 60, 1180], share=(0, .8)), g(1, d=0, until=2), "z-index:7;") + f'<div class="addr" {g(1, w="वही", until=2, fx="pop")}><small>Your phone shows its own address. Write it like this:</small>Camera("http://<u>login</u>:<u>password</u>@<b>192.168.1.7:8080</b>/video")<small>No @ : / in the password. It stands in this file now: never share or upload it</small></div>' +
    left("six", piece("six", 2, at("6p: run") - .5, at("6: camera on") + 1, [0, 350, 1120], "प्रैक्टिस", share=(0, .2)) , g(2, d=0)) + full("six", piece("six", 2, at("6: sent") - 2, at("6: phone") + 2, ALL, "तस्वीर", share=(0, .4)), g(2, w="तस्वीर")) + '<div class="low">' + n1(60, mono("python practice_camera.py"), 2, "प्रैक्टिस", None, YEL, 34) + n1(170, "then a second terminal: +<br>" + mono("python my_guard.py"), 2, "प्रैक्टिस", None, CYA, 38, .8) + "</div>" +
    note(880, "The picture comes through the network ✓", pop(2, "नेटवर्क"), GRN, x=60, w=1120, size=42) + pause("Try it now", "z-index:13"), 6))

bug = lambda i, err, fix, a: f'<div class="bug" style="top:{235 + i * 146}px" {a}><b>{i + 1}</b><code>{err}</code><p>{fix}</p></div>'
S.append(scene("help", ch("IF IT DOES NOT WORK", "Five problems, five repairs") + bug(0, "No module 'ultralytics'", "Double-click <u>start_here.bat</u> again, and read its last lines", pop(0, d=.3)) + bug(1, "The phone does not answer", "Same Wi-Fi? <u>/video</u> at the end? Try the address in the browser", pop(0, d=.9)) + bug(2, "Dozens of messages", "<u>last = now</u> belongs below send(...)", pop(0, d=1.5)) +
    bug(3, "Only a foot in the photo", "<u>seen > 10</u> in the if. A higher number waits longer", pop(0, d=2.1)) + bug(4, "It is slow", "Write <u>yolo26n.pt</u>: faster, but it misses more people", pop(0, d=2.7)) + pause("Pause, take a screenshot", "bottom:auto;right:60px;top:26px"), 6))

# ---- one visit, from the inside
S.append(scene("run", FL.run("run", [(0, "तस्वीर", "p", "picture 1", "a foot"), (0, "इंसान", "n", "1 person", "seen = 1"), (1, "दस", "n", "1 person", "seen = 11"), (1, "सेव", "s", "the photo", "11-04-13.jpg"), (2, "सेंड", "m", "1 at the door", "last = now"), (2, "फ़ोन पर", "f", "text and photo", "1 message")], head="One visit, from the inside"), 6))

card = lambda i, ic, t, p, a: f'<div class="sc" style="top:{270 + i * 210}px" {a}><em>{ic}</em><div><h3>{t}</h3><p>→ {p}</p></div></div>'
S.append(scene("own", ch("NOT ONLY PEOPLE", "Change one number") + card(0, "🐈", "15 = cat, 16 = dog", "classes=[15]: who drank the milk?", pop(0, "बिल्ली")) + card(1, "🚪", "Only your own door or room", "tell the people who live there, never hide the camera", pop(1, "अपने")) + card(2, "🚫", "Not the neighbour, not the street", "the photos lie in the folder photos: delete old ones", pop(1, "पड़ोसी")), 6))
S.append(scene("challenge", f'<div class="csv"><small>below “now = time.time()”</small><pre>hour = time.localtime().tm_hour\nnight = hour >= 22 <b>____</b> hour < 6</pre></div><div class="csv" style="top:390px;border-color:{YEL}" {pop(0, "जोड़िए")}><small>in the if</small><pre>if <b>night and</b> seen > 10 and now - last > 20:</pre></div>' +
    f'<div class="band" style="bottom:300px" {pop(0, "सोचिए")}><b>and</b> or <b>or</b>?</div>' + pause("Your turn", "z-index:13;bottom:90px"), 6))
S.append(scene("outro", f'<div class="end1" {pop(0, u=1)}>A good guard speaks once<small>at the right moment, with one clear photo</small></div>' +
    f'<div class="road" {pop(1)}><div class="stn ok"><b>🚪</b><h3>Your door guard</h3><p>sees, waits, sends one photo</p></div><svg width="150" height="60" viewBox="0 0 150 60"><path d="M6 30H132M108 8L134 30L108 52" stroke="{YEL}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="stn"><b>⏰</b><h3>AI on time</h3><p>it works every morning by itself</p></div></div>', 6))

finish(f"""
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
