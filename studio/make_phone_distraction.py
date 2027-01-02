#!/usr/bin/env python3
"""Builds templates/pfa_phone_distraction.html, "Phone Distraction Detector in Python", version 2: one real film of a Windows screen (studio/film/pfa_phone_distraction), VS Code, the picture window of the program and the practice phone.
Look of its own: the large yellow seconds and the blurred picture that resets them."""
import re as re_
from pathlib import Path

VID, NAMES = "pfa_phone_distraction", ["See", "Phone", "Seconds", "Patience", "Message", "Camera"]
exec((Path(__file__).resolve().parent / "film_page.py").read_text(encoding="utf-8"))
KIT = HERE.parent / "projects/phone-distraction/build_it"
FINAL = (KIT / "steps/step5_send.py").read_text(encoding="utf-8").rstrip("\n").split("\n")
assert sum(1 for x in FINAL if x.strip()) == 23
CODE, WIN, ALL = [0, 62, 1120], [40, 42, 1320], [0, 0, 1920]                      # the code, the window of the coach, the whole screen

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

# ---- the complete flow
FL = flow_.Flow(SAY, {"cam": (210, 480, "📷", "Camera", "or sample.mp4", "#7ee7ff"), "yolo": (590, 480, "👁️", "YOLO", "finds the phone", "#ff9d6b"), "py": (950, 480, "🐍", "Your Python", "23 lines", YEL), "send": (1310, 480, "✉️", "send", "a ready file", "#b79bff"), "phone": (1690, 480, "📱", "Message", "practice phone", "#8fb4ff")},
    {"p": ("cam", "yolo", 0), "n": ("yolo", "py", 0), "m": ("py", "send", 0), "f": ("send", "phone", 0)}, size=(290, 185))
PC = '<div class="pc" %s>The pictures stay on your computer</div>'

# ---- the opening
S.append(scene("hook", full("hook", piece("hook", 0, at("a: phone") - 4.6, at("a: phone") + 1.2, ALL, share=(0, .95)) + piece("hook", 1, at("a: phone") + 2, at("a: seen") + .6, ALL, share=(0, .9))) + f'<div class="band" style="bottom:110px;right:640px" {pop(1, "तेईस", 2)}>You type it: <b>23 lines</b></div>' +
    full("hook", piece("hook", 2, at("3: window") + 7, at("3: window") + 13.6, WIN), g(2, d=0), "background:#10203a;") + f'<div class="band" style="border-color:{RED};bottom:110px" {pop(2, "शून्य")}>3 … 4 … <b style="color:{RED}">0 again!</b> No message</div>'))
S.append(INTRO)

need = lambda y, ic, t, p, a: f'<div class="need" style="top:{y}px;z-index:11" {a}><span>{ic}</span><div>{t}<small>{p}</small></div></div>'
S.append(scene("ready", full("ready", piece("ready", 0, at("0: folder") - .5, at("0: folder") + 3, ALL, "ज़िप", share=(0, .2)) + piece("ready", 0, at("0: start"), at("0: ready") + 1, ALL, "स्टार्ट", share=(0, .55)), g(0, w="ज़िप", until=1)) + need(90, "🐍", "Python and VS Code", "free. Python setup: tick “Add python.exe to PATH”", g(0, w="पाइथन", until=1, fx="pop")) +
    note(880, "ZIP: link in the description, then Extract All", g(0, w="ज़िप", until=1, fx="pop"), CYA, x=40, w=900, size=36) + note(880, "5 to 10 minutes at home, here it was loaded before. Mac, Linux: sh start_here.sh", g(0, w="पहली", until=1, fx="pop"), YEL, x=960, w=920, size=32) +
    need(90, "📂", "VS Code: File › Open Folder", "choose build_it", pop(1, "बिल्ड")) + need(330, "✨", "New File: my_focus.py", "empty, you fill it", pop(1, "नई")) + need(570, "🎞️", "No account, no camera yet", "sample.mp4: one photo that moves takes its place", pop(1, "कैमरा"))))

# ---- step 1
S.append(scene("one", left("one", piece("one", 0, at("1: typing"), at("1: typing") + 8.6, CODE) + piece("one", 1, at("1: typing") + 8.6, at("1: typed"), CODE)) + win("one", piece("one", 2, at("1: window") + 6.7, at("1: window") + 9.2, WIN, share=(0, .35)) + piece("one", 2, at("1: window") + .6, at("1: window") + 3.8, WIN, "देखिए", share=(0, .5)), g(2, d=0)) +
    n1(60, f"{mono('YOLO')}: a model that<br>knows 80 things", 0, "योलो", 1, CYA) + n1(240, f"{mono('Camera(...)')}:<br>a ready file", 0, "और कैमरा", 1) + n1(60, "1. take a picture", 1, "तस्वीर", 2, CYA, 44) + n1(180, "2. the model looks", 1, "मॉडल", 2, YEL, 44) + n1(300, "3. show it", 1, "दिखाओ", 2, GRN, 44) + n1(420, "again and again", 1, "बार", 2, "#7d93b5", 44) +
    n1(60, "person ✓", 2, "इंसान", None, GRN, 64) + n1(210, "dog? 🐕 It is a hood", 2, "टोपी", None, RED, 46) + n1(340, "Stop: press Q", 2, "ग़लत", None, "#7d93b5", 42) + n1(520, "Terminal:<br>" + mono("python my_focus.py"), 2, "चलाइए", None, CYA, 42) + listing("1_see", g(2, d=round(LEN["one", 2] - .3, 2))) + pause("Pause and type", "z-index:13"), 1))

S.append(scene("flow", FL.map("flow", [(0, "कैमरा", ["cam"], []), (0, "योलो", ["yolo"], ["p"]), (1, "पाइथन", ["py"], ["n"]), (1, "सेंड", ["send"], ["m"]), (1, "प्रैक्टिस", ["phone"], ["f"])]) + PC % pop(1, "तस्वीर"), 1))

# ---- step 2
S.append(scene("two", FL.here("yolo", "py") + left("two", piece("two", 0, at("2: typing"), at("2: typed"), CODE)) + win("two", piece("two", 1, at("2: window") + 3.5, at("2: window") + 11.5, WIN), g(1, d=0)) + n1(60, "0 = person", 0, "शून्य", 1, CYA, 54) + n1(190, "67 = cell phone", 0, "सड़सठ", 1, YEL, 54) + n1(330, f"{mono('phone')}: True or False", 0, "नामों", 1, GRN) +
    n1(60, "No phone → PHONE!", 1, "जैसे", None, GRN, 50) + n1(190, "no dog any more", 1, "कुत्ता", None, CYA, 46) + listing("2_phone", g(1, d=round(LEN["two", 1] - .3, 2))) + pause("Pause and type", "z-index:13"), 2))

# ---- step 3 and the mistake
S.append(scene("three", FL.here("py") + left("three", piece("three", 0, at("3: typing"), at("3: typed") - 7, CODE) + piece("three", 1, at("3: typed") - 7, at("3: typed"), CODE, share=(0, .7)) + piece("three", 1, at("3: run") - 1.5, at("3: run") + .6, CODE, share=(.7, 1)), h=1010) + n1(60, "phone: remember the time", 0, "दिखा", 1, GRN, 42) + n1(190, f"no phone: {mono('None')}, empty", 0, "ख़ाली", 1, RED, 42) + n1(320, f"at the top: {mono('import time')}", 0, "इम्पोर्ट", 1, CYA, 38) +
    n1(60, f"{mono('now - start')}", 1, "घटा", None, YEL, 54) + n1(190, "= seconds in the hand", 1, "इतने", None, CYA, 44) + n1(320, "the window shows them", 1, "इतने", None, GRN, 42, 1) + listing("3_seconds", g(1, d=round(LEN["three", 1] - .3, 2))) + pause("Pause and type", "z-index:13"), 3))
T3 = at("3: window")
S.append(scene("why", F.show("why", 0, 0, 1240, 850, piece("why", 0, T3 + 7.4, T3 + 13.3, WIN) + piece("why", 1, T3 + 12.6, T3 + 13.35, WIN, "यहाँ", share=(0, .9)) + hold(2, T3 + 13.1, WIN)) + n1(60, "2 … 3 … 4 … <b style='color:#ff8f8f'>0!</b>", 0, "शून्य", 1, RED, 60) + n1(220, "The phone is still there", 0, "फ़ोन तो", 1, YEL, 44) +
    n1(60, "The hand moves:<br>a blurred picture", 1, "हाथ", 2, YEL, 46) + n1(250, "the model finds<br>no phone in it", 1, "मॉडल", 2, RED, 46) + n1(440, f"{mono('start = None')}", 1, "घड़ी", 2, CYA, 50) + n1(60, "5 seconds?<br>Never", 2, "कभी पूरे", None, RED, 64) + n1(300, "No message, and<br>no error on the screen", 2, "मैसेज", None, YEL, 42), 3))

# ---- step 4
S.append(scene("four", FL.here("py") + left("four", piece("four", 0, at("4: typing"), at("4: typed"), CODE)) + win("four", piece("four", 1, at("4: window") + 8.3, at("4: window") + 13.9, WIN), g(1, d=0)) + n1(60, f"{mono('last')}: when was it<br>seen the last time?", 0, "लास्ट", 1, CYA, 42) + n1(240, "gone for more than 2 s?<br>only then 0", 0, "दो सेकंड", 1, GRN, 42) + n1(420, f"{mono('else:')} becomes<br>{mono('elif now - last > 2:')}", 0, "तभी", 1, YEL, 38) +
    n1(60, "blurred, and it goes on ✓", 1, "धुंधली", None, GRN, 42) + n1(190, "5, 6, 7 …", 1, "पाँच", None, YEL, 84) + listing("4_patience", g(1, d=round(LEN["four", 1] - .3, 2))) + pause("Pause and type", "z-index:13"), 4))

# ---- step 5
S.append(scene("five", FL.here("send", "phone") + left("five", piece("five", 0, at("5: typing"), at("5: typed"), CODE)) + full("five", piece("five", 1, at("5: phone") - 3.2, at("5: phone") + 3.3, ALL), g(1, d=0)) + n1(60, "more than 5 seconds", 0, "ज़्यादा", 1, CYA, 44) + n1(180, f"{mono('not told')}: not said yet", 0, "बताया", 1, YEL, 42) + n1(300, f"{mono('told = True')}<br>one message, not hundreds", 0, "ट्रू", 1, GRN, 40) + n1(480, "phone away: told = False,<br>ready for the next time", 0, "वरना", 1, "#7d93b5", 38) + n1(660, f"at the top:<br>{mono('from send import send')}", 0, "वरना", 1, CYA, 36, 1.2) +
    note(880, "Practice phone: a window. With a bot: real Telegram", pop(1, "प्रैक्टिस"), YEL, x=60, w=1120, size=38) + listing("5_send", g(1, d=round(LEN["five", 1] - .3, 2))) + pause("Pause and type", "z-index:13"), 5))

S.append(scene("check", FL.here("py") + left("check", piece("check", 0, at("c: run") - .2, at("c: result") + .5, [0, 50, 1120]) + hold(1, at("c: result") + 3, None), h=1010) + n1(60, mono("python check_me.py"), 0, "चेक", None, YEL, 46) + n1(190, "an invented camera<br>and an invented clock", 0, "नक़ली", None, CYA, 42) +
    n1(400, "6 of 7: your coach<br>is right", 1, "छह", None, GRN, 50) + n1(620, "7 = your challenge", 1, "सातवाँ", None, YEL, 46), 5))

# ---- step 6: the own camera
S.append(scene("six", FL.here("cam") + left("six", piece("six", 0, at("6: typing"), at("6: typed") + 2.5, CODE, share=(0, .8)), h=1010) + n1(60, "sample.mp4 → 0", 0, "हटाइए", None, YEL, 56) + n1(210, "0 = the camera of<br>your laptop", 0, "शून्य यानी", None, CYA, 44) + n1(400, "A second camera? 1.<br>" + mono("python camera.py") + "<br>lists them", 0, "कैमरा", None, "#7d93b5", 38, 6.5) + n1(640, "No camera? Keep<br>sample.mp4, as we do here", 1, None, None, GRN, 40) +
    f'<div class="band" style="bottom:110px;right:700px;font-size:48px" {pop(1, "किताब")}>📖 Open a book. 📱 Phone next to it</div>' + pause("Try it now", "z-index:13"), 6))

bug = lambda i, err, fix, a: f'<div class="bug" style="top:{235 + i * 146}px" {a}><b>{i + 1}</b><code>{err}</code><p>{fix}</p></div>'
S.append(scene("help", ch("IF IT DOES NOT WORK", "Five problems, five repairs") + bug(0, "No module 'ultralytics'", "Double-click <u>start_here.bat</u> again, and read its last lines", pop(0, d=.3)) + bug(1, "The camera does not open", "Close Zoom and Teams. Settings, Privacy, <u>Camera: on</u>", pop(0, d=.9)) + bug(2, "0 seconds, again and again", "<u>elif now - last > 2</u> is the line of patience", pop(0, d=1.5)) +
    bug(3, "Hundreds of messages", "<u>told = True</u> belongs below send(...)", pop(0, d=2.1)) + bug(4, "It is slow", "Write <u>yolo26n.pt</u>: faster, but it misses more phones", pop(0, d=2.7)) + pause("Pause, take a screenshot", "bottom:auto;right:60px;top:26px"), 6))

# ---- one catch, from the inside
S.append(scene("run", FL.run("run", [(0, "तस्वीर", "p", "picture 1", "person, cell phone"), (0, "सेल", "n", "a phone!", "start = now"), (1, "धुंधली", "p", "blurred", "no phone found"), (1, "सब्र", "n", "no phone", "only 0.6 s: go on"), (1, "पाँच", "n", "a phone", "5 seconds!"), (2, "सेंड", "m", "Put me down!", "told = True"), (2, "फ़ोन पर", "f", "Put me down!", "one message")], head="One catch, from the inside"), 6))

card = lambda i, ic, t, p, a: f'<div class="sc" style="top:{270 + i * 210}px" {a}><em>{ic}</em><div><h3>{t}</h3><p>→ {p}</p></div></div>'
S.append(scene("own", ch("NOT ONLY THE PHONE", "The model knows 80 things") + card(0, "🍶", "39 = bottle, 41 = cup, 73 = book", "change number and name: how long was the book there?", pop(0, "बोतल")) + card(1, "🙂", "Only for yourself", "or with a clear yes of the person in front of the camera", pop(1, "अपने")) + card(2, "🔒", "The pictures stay here", "nothing is saved, nothing is uploaded", pop(1, "नज़र")), 6))
S.append(scene("challenge", f'<div class="csv"><small>before the loop</small><pre>pickups = 0</pre></div><div class="csv" style="top:300px;border-color:{YEL}" {pop(0, "दिखे")}><small>inside “if phone:”, ABOVE “start, last = …”</small><pre><b>if start is None: pickups = pickups + 1</b></pre></div>' +
    f'<div class="csv" style="top:530px" {pop(0, "आख़िर")}><small>after the loop</small><pre>print("Pickups:", pickups)</pre></div>' + pause("Your turn", "z-index:13;bottom:90px"), 6))
S.append(scene("outro", f'<div class="end1" {pop(0, u=1)}>One day you need no coach<small>Put the phone into another room</small></div>' +
    f'<div class="road" {pop(1)}><div class="stn ok"><b>📵</b><h3>Your coach</h3><p>it sees, counts and tells you</p></div><svg width="150" height="60" viewBox="0 0 150 60"><path d="M6 30H132M108 8L134 30L108 52" stroke="{YEL}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="stn"><b>🌧️</b><h3>Rain alert</h3><p>a message before it rains</p></div></div>', 6))

finish(f"""
.whole.py .nw{{background:#58c17c2e;box-shadow:-14px 0 0 #58c17c,14px 0 0 #58c17c2e}}
.pc{{position:absolute;left:60px;right:60px;top:760px;text-align:center;background:#10203af5;border:4px solid {GRN};border-radius:30px;padding:22px;font:700 48px Inter;z-index:12}}
.office{{position:absolute;left:40px;bottom:96px;z-index:12;background:#10203af5;border:4px solid {GRN};border-radius:99px;padding:12px 34px;font:700 36px Inter}}
.band{{position:absolute;left:160px;right:160px;bottom:70px;z-index:12;background:#10203af8;border:6px solid {YEL};border-radius:30px;padding:24px;text-align:center;font:700 54px/1.3 Inter}}.band b{{color:{YEL}}}
.job{{position:absolute;left:120px;width:800px;height:130px;box-sizing:border-box;border:5px solid #2c4570;border-radius:28px;background:#142746;display:flex;align-items:center;gap:34px;padding:0 40px;font:800 54px Inter}}.job span{{font-size:70px}}
.learn{{position:absolute;left:1040px;top:260px;width:760px;height:450px;box-sizing:border-box;border:7px solid {YEL};border-radius:36px;background:#142746;text-align:center;font:800 60px Inter;padding-top:40px}}.learn em{{display:block;font:normal 210px Inter;line-height:1.15}}
.duo{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10}}.duo>div{{position:absolute;top:80px;width:760px;height:620px;box-sizing:border-box;border:7px solid {YEL};border-radius:40px;background:#142746;text-align:center;padding-top:20px;left:140px}}.duo>div+div{{left:1020px}}.duo em{{font:normal 150px Inter;line-height:1.2}}.duo h3{{font:800 72px Inter}}.duo p{{font:600 50px Inter;color:#dbe6f5;margin:10px 0 24px}}.duo code{{font:700 64px JB;color:{YEL};font-variant-ligatures:none}}.duo>b{{position:absolute;left:0;right:0;top:760px;text-align:center;font:800 72px Inter;color:{GRN}}}
.whole.py{{width:1262px!important;font-size:27px!important;line-height:40px!important;padding:36px 50px!important}}.whole.py.small{{font-size:27px!important;line-height:29px!important;padding:22px 50px!important}}.whole.py i{{font-style:normal}}.pS{{color:#ce9178}}.pK{{color:#c586c0}}.pN{{color:#b5cea8}}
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
