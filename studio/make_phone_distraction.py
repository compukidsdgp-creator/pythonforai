#!/usr/bin/env python3
"""Builds templates/pfa_phone_distraction.html: Phone Distraction Detector, in the locked Python for AI standard."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, TG, ch, g, typed, editor, icon = (NS[k] for k in ("CSS", "TG", "ch", "g", "typed", "editor", "icon"))
INTRO, V2CSS, LIVEJS, HOOK_CSS, yhi, grain = (NS[k] for k in ("INTRO", "V2CSS", "LIVEJS", "HOOK_CSS", "yhi", "grain_dots"))
MSG = "📵 Put me down!"


def prog(on=None, done=()):
    names = ["1 Telegram bot", "2 Find the phone", "3 Phone timer", "4 Dashboard", "5 GitHub"]
    return '<div class="prog">' + "".join(
        f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


def desk(phone=True, boxes=True, shelf=False, center=False, cls=""):
    """Our own drawing of a student at a desk, seen by the laptop webcam."""
    ph = ('<g class="hand"><path d="M470 400Q500 330 452 272L424 290Q444 340 408 400z" fill="#3f73ad"/>'
          '<circle cx="438" cy="272" r="25" fill="#c98f6b"/><rect x="408" y="188" width="50" height="92" rx="9" fill="#10182a"/>'
          '<rect x="413" y="196" width="40" height="74" rx="4" fill="#5cc8ff"/></g>') if phone else ""
    sh = ('<rect x="488" y="112" width="130" height="10" fill="#7b5e46"/><rect x="532" y="54" width="34" height="58" rx="6" fill="#10182a"/>'
          '<rect x="536" y="60" width="26" height="44" rx="3" fill="#5cc8ff"/>') if shelf else ""
    bx = ""
    if boxes:
        bx = ('<g class="bper"><rect x="168" y="62" width="312" height="334" rx="4" fill="none" stroke="#3b82f6" stroke-width="6"/>'
              '<rect x="168" y="32" width="100" height="32" fill="#3b82f6"/><text x="176" y="55" font-family="JB" font-weight="700" font-size="21" fill="#fff">person</text></g>')
        if phone:
            bx += ('<g class="bph"><rect x="400" y="180" width="66" height="108" rx="4" fill="none" stroke="#ef4444" stroke-width="6"/>'
                   '<rect x="400" y="150" width="136" height="32" fill="#ef4444"/><text x="407" y="173" font-family="JB" font-weight="700" font-size="20" fill="#fff">cell phone</text></g>')
        if shelf:
            bx += '<rect x="526" y="48" width="46" height="70" rx="4" fill="none" stroke="#ef4444" stroke-width="5"/>'
    ct = ('<circle cx="433" cy="234" r="9" fill="#ffd43b" stroke="#13213a" stroke-width="3"/>' if phone else "") + \
         ('<circle cx="549" cy="83" r="8" fill="#ffd43b" stroke="#13213a" stroke-width="3"/>' if shelf else "") if center else ""
    return ('<svg class="%s" viewBox="0 0 640 400" preserveAspectRatio="xMidYMid slice"><rect width="640" height="400" fill="#d5dde8"/>'
            '<rect x="34" y="52" width="104" height="132" rx="6" fill="#eaf3ff" stroke="#6f7f95" stroke-width="7"/><path d="M86 52v132" stroke="#6f7f95" stroke-width="5"/>'
            '%s<path d="M190 400q0-128 132-134q132 6 132 134z" fill="#4a86c5"/><rect x="298" y="210" width="48" height="68" rx="20" fill="#b97f5d"/>'
            '<ellipse cx="322" cy="164" rx="58" ry="68" fill="#c98f6b"/><path d="M262 160q-6-86 62-84q66 2 58 84q-14-40-54-42q-46 0-66 42z" fill="#28303f"/>'
            '<circle cx="303" cy="170" r="5" fill="#28303f"/><circle cx="343" cy="170" r="5" fill="#28303f"/><path d="M308 198q15 9 30 0" stroke="#7a4a33" stroke-width="4" fill="none"/>'
            '<path d="M60 400l22-34h170l-14 34z" fill="#fff"/><path d="M160 368l-8 32" stroke="#c4ccd8" stroke-width="4"/>%s%s%s</svg>') % (cls, sh, ph, bx, ct)


def nudge(style, attrs="", small=True):
    return (f'<div class="notif small" style="{style}" {attrs}><div class="hd"><div class="tg">{TG}</div>Focus Bot · now</div>'
            f'<div class="t">{MSG}</div><div class="b">10 seconds on the phone. Back to study.</div></div>')


def metrics(f, p, k):
    return "".join(f'<div style="flex:1"><div style="font:500 19px Inter;color:#4b4f5c">{a}</div><b class="{c}" style="font:700 40px Inter;color:#262730">{v}</b></div>'
                   for a, v, c in (("Focus score", f, "mf"), ("Phone time", p, "mp"), ("Pickups", k, "mk2")))


ARR = '<defs><marker id="%s" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#ffd43b"/></marker></defs>'
S = []

# 1 ---- 3D cold open
RING = '<svg viewBox="0 0 300 300" style="width:%dpx;height:%dpx"><circle cx="150" cy="150" r="124" fill="none" stroke="#24395f" stroke-width="24"/><circle class="arc" cx="150" cy="150" r="124" fill="none" stroke="#ffd43b" stroke-width="24" stroke-linecap="round" stroke-dasharray="779" stroke-dashoffset="779" transform="rotate(-90 150 150)"/><text class="sec" x="150" y="178" text-anchor="middle" font-family="Inter" font-weight="900" font-size="84" fill="#fff">0</text></svg>'
S.append(f'''<section class="scene" data-scene="hook">{V2CSS}{HOOK_CSS}
<div class="hk" data-live="phook"><div class="st3"><div class="w3">
<div class="floor" style="transform:translate3d(0,420px,-300px) rotateX(90deg);left:-3200px;top:-1600px"></div>
<div class="rm pdesk">{desk()}</div>
<div class="node pring" style="left:-240px;top:-240px;width:480px;height:480px;transform:translate3d(-1350px,0,-360px) rotateY(20deg)"><div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">{RING % (380, 380)}</div></div>
<div class="ph3 pphone" style="transform:translate3d(1350px,0,-360px) rotateY(-20deg)"><div class="scr"><div style="position:absolute;top:90px;width:100%;text-align:center;font:300 100px Inter">7:42</div>{nudge("top:300px;left:12px;right:12px;opacity:0")}</div></div>
</div></div><div class="vig"></div><div class="hcap"><b>01</b><span></span></div>
<div class="hchips"><div class="chip"><span class="ic">💻</span>Laptop webcam</div><div class="chip y"><span class="ic">👁</span>Python + YOLO</div><div class="chip"><span class="ic">🤖</span>Telegram bot</div></div>
</div></section>''')
S.append(INTRO)

# 3 ---- plan
cards = [("Telegram bot", "Messages your own phone", "टेलीग्राम बॉट"), ("Find the phone", "YOLO looks at every frame", "योलो से फ़ोन"),
         ("A smart timer", "Counts real phone time", "समझदार टाइमर"), ("Streamlit dashboard", "Focus score and report", "स्ट्रीमलिट"),
         ("GitHub + auto tests", "Tested on every push", "गिटहब")]
S.append(f'''<section class="scene" data-scene="plan">{prog()}{ch("THE PLAN", "What we will build")}
<div class="big" style="left:120px;top:330px" {g(0, fx="pop")}>₹0</div><div class="lbl" style="left:130px;top:560px;font-size:30px" {g(0, 1.0)}>All tools are free</div>
<div class="chip" style="left:120px;top:640px" {g(0, w="गिटहब", fx="pop")}><span class="ic">⌥</span>Full code on GitHub</div>
<div class="lbl" style="left:130px;top:760px;font:600 24px JB" {g(0, w="डिस्क्रिप्शन")}>link in the description ↓</div>
''' + "".join(f'<div class="card" style="left:{700 + (i % 3) * 400 + (200 if i > 2 else 0)}px;top:{290 + (i // 3) * 330}px;width:370px;height:290px" {g(1, w=w, fx="pop")}><span class="num">{i + 1}</span><h3>{t}</h3><p>{p}</p></div>' for i, (t, p, w) in enumerate(cards)) + "</section>")

# 4 ---- flow
fl = [("📷", "Webcam", "your laptop", 0, "एक तस्वीर"), ("👁", "Python + YOLO", "person? phone?", 1, "योलो"), ("⏱", "Phone timer", "counts seconds", 2, "टाइमर"),
      ("🤖", "Telegram bot", "after 10 seconds", 2, "टेलीग्राम बॉट"), ("📱", "Your phone", "“Put me down!”", 2, "आपके फ़ोन")]
S.append(f'''<section class="scene" data-scene="flow">{prog()}{ch("HOW IT WORKS", "The whole system in one picture")}
<div style="position:absolute;left:46px;top:340px;width:1078px;height:360px;border:3px dashed #58c17c;border-radius:30px" {g(3)}></div><div class="tag g" style="left:80px;top:322px" {g(3, fx="pop")}>stays on your laptop</div>
''' + "".join(f'<div class="bx{" y" if i == 4 else ""}" style="left:{76 + i * 368}px;top:410px;width:296px;height:210px" {g(s, w=w, fx="pop")}><span class="e">{e}</span>{t}<small>{sub}</small></div>' for i, (e, t, sub, s, w) in enumerate(fl)) + f'''
<svg class="arr">{ARR % "ax1"}{"".join(f'<path d="M{374 + i * 368} 515H{436 + i * 368}" stroke="#ffd43b" stroke-width="5" fill="none" marker-end="url(#ax1)" stroke-dasharray="64" data-len="64" {g(1 if i == 0 else 2, w=w, fx="draw")}/>' for i, w in enumerate(["योलो", "टाइमर", "टेलीग्राम बॉट", "आपके फ़ोन"]))}</svg>
<div class="tag b" style="left:452px;top:634px" {g(1, w="इंसान", fx="pop")}>🧍 person</div><div class="tag r" style="left:592px;top:634px" {g(1, w="मोबाइल", fx="pop")}>📱 phone</div>
<div class="tag" style="left:76px;top:634px" {g(1, w="पढ़ते हुए", fx="pop")}>📖 you, studying</div>
<div class="card" style="left:380px;top:770px;width:560px;padding:22px 30px" {g(3, 0.3, fx="pop")}><h3>🎥 Video</h3><p>checked on the laptop, not saved</p></div>
<div class="card" style="left:980px;top:770px;width:560px;padding:22px 30px" {g(3, w="टेक्स्ट मैसेज", fx="pop")}><h3>💬 Telegram gets text only</h3><p>no photo is sent</p></div></section>''')

# 5 ---- install
libs = [("ultralytics", "YOLO model", "अल्ट्रालिटिक्स", 1), ("opencv-python", "read the webcam", "ओपन-सीवी", 1), ("streamlit", "the dashboard", "स्ट्रीमलिट", 2), ("requests", "message Telegram", "रिक्वेस्ट्स", 2)]
S.append(f'''<section class="scene" data-scene="install">{prog()}{ch("SETUP", "Install four libraries")}
<div class="win term" style="left:120px;top:300px;width:1680px;height:290px"><div class="bar"><i></i><i></i><i></i><span class="nm">Terminal: phone-distraction</span></div>
<div class="body" style="font-size:27px"><span class="cl" {typed(0, w="टर्मिनल", n=70)}><span class="ps">$</span> pip install ultralytics opencv-python streamlit requests</span><span class="cl mut" {g(1)}>Successfully installed ultralytics opencv-python streamlit requests …</span></div></div>
''' + "".join(f'<div class="card" style="left:{120 + i * 425}px;top:660px;width:395px;height:200px" {g(s, w=w, fx="pop")}><div class="k">{n}</div><h3 style="margin-top:12px">{d}</h3></div>' for i, (n, d, w, s) in enumerate(libs)) + "</section>")

# 6 ---- bot
S.append(f'''<section class="scene" data-scene="bot">{prog(1)}{ch("PART 1", "Create your Telegram bot")}
<div class="phone" style="left:120px;top:215px;height:840px"><div class="scr"><div class="notch"></div><div class="chat"><div class="top"><div class="av">BF</div><div>BotFather<small>bot</small></div></div>
<div class="msgs"><div class="m me" {g(0, w="स्लैश न्यूबॉट")}>/newbot</div><div class="m me" {g(0, w="एक नाम")}>Focus Bot</div>
<div class="m" {g(0, w="यूज़रनेम", fx="pop")}>Now choose a username. It must end in “bot”.</div><div class="m me" {g(0, w="आख़िर में")}>my_focus_nudge_bot</div>
<div class="m" {g(0, w="टोकन", fx="pop")}>Done! Use this token to access the HTTP API:<br><span class="tk">7012345678:AAH•••••••••••••••••</span></div></div></div></div></div>
<div class="win br" style="left:700px;top:250px;width:1100px;height:370px" {g(1, w="ब्राउज़र")}><div class="bar"><i></i><i></i><i></i></div><div class="addr"><span>api.telegram.org/bot&lt;TOKEN&gt;/getUpdates</span></div>
<div class="json">{{"ok": true, "result": [{{ "message": {{
    "chat": {{<span style="position:relative"><span class="mk" style="left:-8px;right:-8px;top:-2px;--m:0;opacity:var(--m)" {g(1, w="चैट आईडी", fx="mark")}></span>"id": <span class="nu">123456789</span></span>, "type": "private"}},
    "text": "hi" }} }}]}}</div></div>
<div class="win ed" style="left:700px;top:670px;width:1100px;height:220px" {g(2, w="सीक्रेट्स", fx="pop")}><div class="bar"><i></i><i></i><i></i><span class="nm">.streamlit/secrets.toml</span></div>
<div class="json" style="font-size:27px">BOT_TOKEN = <span class="st">"7012345678:AAH…"</span>
CHAT_ID = <span class="st">"123456789"</span></div></div>
<div class="tag" style="left:720px;top:930px" {g(2, fx="pop")}>📁 new folder: .streamlit</div><div class="tag r" style="left:1080px;top:930px" {g(2, w="कोड में कभी", fx="pop")}>✗ never in your code</div></section>''')

# 7 ---- detect
det = [("from ultralytics import YOLO", typed(0, w="डिटेक्टर", n=28)), ("", g(0)), ("PERSON, PHONE = 0, 67", typed(1, w="ज़ीरो", n=22)),
       ('model = YOLO("yolo26s.pt")', typed(1, w="हमें बस", n=26)), ("", g(1)), ("def look(frame, conf=0.35):", typed(2, n=28)),
       ("    result = model(frame, classes=[PERSON, PHONE],", typed(2, w="मॉडल", n=48)), ("                   conf=conf, verbose=False)[0]", typed(2, w="मॉडल", d=0.5, n=46)),
       ("    people, phones = [], []", typed(2, w="बॉक्सेस", n=28)), ("    …   # each box goes into its own list", typed(2, w="दो लिस्ट", n=40)),
       ("    return result.plot(), phone_in_use(people, phones)", typed(2, w="लोग और", n=54))]
S.append(f'''<section class="scene" data-scene="detect">{prog(2, (1,))}{ch("PART 2", "Find the phone with YOLO")}
{editor(70, 260, 1190, 640, "detector.py", det)}
<div class="card" style="left:1310px;top:260px;width:540px;padding:20px 26px" {g(1, w="ज़ीरो", fx="pop")}><div class="k">class 0</div><h3>🧍 person</h3></div>
<div class="card" style="left:1310px;top:420px;width:540px;padding:20px 26px" {g(1, w="सड़सठ", fx="pop")}><div class="k">class 67</div><h3>📱 cell phone</h3><p>numbers from the COCO dataset</p></div>
<div class="win" style="left:1310px;top:630px;width:540px;height:338px" {g(2, w="लोग और", fx="pop")}><div style="height:338px">{desk()}</div></div>
<div class="lbl" style="left:80px;top:925px" {g(0, 1.5)}>Full file on GitHub. This is the core of it.</div></section>''')

# 8 ---- model test
bars = [("yolo26n", "nano", 61, "fastest", 1, "इकसठ"), ("yolo26s", "small", 79, "our pick", 1, "उन्यासी"), ("yolo26m", "medium", 83, "much slower", 2, None)]
S.append(f'''<section class="scene" data-scene="model">{prog(2, (1,))}{ch("WE TESTED IT", "Which YOLO model finds the phone?")}
<div class="card" style="left:110px;top:300px;width:520px;height:330px" {g(0, w="छिहत्तर", fx="pop")}><div class="big" style="position:static;font-size:150px">76</div><p style="margin-top:18px">public photos with one large person and a phone</p></div>
<div class="card" style="left:110px;top:670px;width:520px;padding:22px 30px" {g(1, fx="pop")}><h3>Phone found</h3><p>in % of those photos, at confidence 0.35</p></div>
''' + "".join(f'''<div style="position:absolute;left:720px;top:{310 + i * 200}px;width:1090px;height:160px" {g(s, w=w, fx="pop")}><div style="font:800 34px JB;color:{"#ffd43b" if i == 1 else "#eef3fb"}">{n} <span style="font:600 26px Inter;color:#9fb3cf">{d} · {note}</span></div>
<div style="margin-top:16px;height:72px;width:{v * 9.2:.0f}px;border-radius:12px;background:{"#ffd43b" if i == 1 else "#3776ab"}"></div><b style="position:absolute;left:{v * 9.2 + 24:.0f}px;top:62px;font:900 56px 'Inter Display',Inter">{v}%</b></div>''' for i, (n, d, v, note, s, w) in enumerate(bars)) + f'''
<div class="tag g" style="left:720px;top:930px;font-size:28px" {g(2, w="इसलिए", fx="pop")}>✓ yolo26s: finds more than nano, much faster than medium</div></section>''')

# 9 ---- in use
use = [("def phone_in_use(people, phones):", typed(1, n=34)), ("    for x1, y1, x2, y2 in phones:", typed(1, w="फ़ोन के बॉक्स", n=34)),
       ("        cx, cy = (x1 + x2) / 2, (y1 + y2) / 2", typed(1, w="सेंटर", n=46)), ("        if any(a <= cx <= c and b <= cy <= d", typed(1, w="देखिए", n=44)),
       ("               for a, b, c, d in people):", typed(1, w="इंसान के", n=42)), ("            return True", typed(2, n=24)), ("    return False", typed(2, 0.8, n=17))]
S.append(f'''<section class="scene" data-scene="inuse">{prog(2, (1,))}{ch("PART 2", "Is the phone being used?")}
<div class="win" style="left:70px;top:270px;width:800px;height:500px" {g(0, 0.2, fx="pop")}><div style="height:500px">{desk(shelf=True)}</div></div>
<div class="win" style="left:70px;top:270px;width:800px;height:500px" {g(1, w="सेंटर")}><div style="height:500px">{desk(shelf=True, center=True)}</div></div>
<div class="tag g" style="left:90px;top:800px;font-size:26px" {g(2, fx="pop")}>✓ in hand: centre inside the person box</div><div class="tag r" style="left:90px;top:866px;font-size:26px" {g(0, w="शेल्फ़", fx="pop")}>✗ on the shelf: do not count it</div>
{editor(920, 270, 940, 440, "detector.py", use)}
<div class="card" style="left:920px;top:750px;width:940px;padding:22px 30px" {g(2, w="यह नियम", fx="pop")}><h3>A simple rule, not a perfect one</h3><p>A phone lying right in front of you can still count.</p></div></section>''')

# 10 ---- mistake
seen = [1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1]


def strip(y, s, grace):
    out, n = "", 0
    for i, v in enumerate(seen):
        n = n + 1 if v or grace else 0
        c = "#58c17c" if v else ("#ffd43b" if grace else "#ef4444")
        out += (f'<div style="position:absolute;left:{120 + i * 121}px;top:{y}px;width:108px;height:120px;border-radius:14px;background:#192c4b;box-shadow:inset 0 0 0 4px {c};text-align:center;padding-top:14px;font:600 34px Inter" '
                f'{g(s, 0.25 + i * (0.6 if s == 0 else 0.3), fx="pop")}>{"📱" if v else "—"}<div style="font:800 28px JB;color:{c};margin-top:6px">{n}</div></div>')
    return out


S.append(f'''<section class="scene" data-scene="mistake">{prog(3, (1, 2))}{ch("COMMON MISTAKE", "One missed frame resets the timer")}
<div class="lbl" style="left:120px;top:270px;font-size:28px;color:#ffb3b3" {g(0)}>✗ Without grace time: back to 0 every time</div>{strip(320, 0, False)}
<div class="tag r" style="left:120px;top:470px;font-size:28px" {g(1, w="दस सेकंड", fx="pop")}>never reaches 10, so no message is sent</div>
<div class="tag" style="left:1010px;top:470px;font-size:28px;background:#2c4268;color:#ffb3b3" {g(1, w="ज़ीरो", fx="pop")}>counter = 0</div><div class="tag" style="left:1250px;top:470px;font-size:28px;background:#2c4268;color:#ffb3b3" {g(1, w="मैसेज", fx="pop")}>📵 no nudge</div>
<div class="lbl" style="left:120px;top:590px;font-size:28px;color:#b8f0c8" {g(2)}>✓ With 2 seconds of grace: small gaps are ignored</div>{strip(640, 2, True)}
<div class="tag g" style="left:120px;top:790px;font-size:28px" {g(2, w="तभी मानिए", fx="pop")}>reaches 10, so your phone gets the message</div>
<div class="card" style="left:1010px;top:850px;width:790px;padding:20px 28px" {g(2, w="सच में", fx="pop")}><h3>Gone for more than 2 seconds?</h3><p>Only then is the phone really down.</p></div></section>''')

# 11 ---- timer
tm = [("class PhoneTimer:", typed(0, n=18)), ("    def __init__(self, limit=10, grace=2):", typed(0, w="लिमिट", n=42)), ("        …", typed(0, w="ग्रेस", n=8)), ("", g(1)),
      ("    def update(self, seen, now):", typed(1, n=33)), ("        if self.start and now - self.last_seen > self.grace:", typed(1, 1.0, n=58)), ("            self.stop()", typed(1, 1.8, n=24)),
      ("        if seen:", typed(1, w="फ़ोन दिखा", n=17)), ("            …   # start a session, or continue it", typed(1, w="सेशन शुरू", n=48)),
      ("            if not self.nudged and … >= self.limit:", typed(1, w="लिमिट पार", n=50)), ("                self.nudged = True", typed(1, w="सिर्फ़ एक", n=36)), ("                return True", typed(1, w="सिर्फ़ एक", d=0.5, n=28)), ("        return False", typed(1, w="सिर्फ़ एक", d=1.0, n=21))]
S.append(f'''<section class="scene" data-scene="timer">{prog(3, (1, 2))}{ch("PART 3", "The phone timer")}
{editor(70, 260, 1180, 740, "timer.py (shortened)", tm)}
<div class="card" style="left:1300px;top:260px;width:550px;padding:20px 26px" {g(0, w="लिमिट", fx="pop")}><div class="k">limit = 10</div><h3>Seconds before a nudge</h3></div>
<div class="card" style="left:1300px;top:410px;width:550px;padding:20px 26px" {g(0, w="ग्रेस", fx="pop")}><div class="k">grace = 2</div><h3>Seconds it may vanish</h3></div>
<div class="card" style="left:1300px;top:560px;width:550px;padding:20px 26px" {g(1, w="ट्रू", fx="pop")}><div class="k">return True</div><h3>Send the message now</h3><p>once per session, no spam</p></div>
<div class="card" style="left:1300px;top:750px;width:262px;height:190px;padding:20px 26px" {g(2, w="कितनी बार", fx="pop")}><p style="margin:0">Pickups</p><h3 style="font-size:72px;margin-top:10px">4</h3></div>
<div class="card" style="left:1588px;top:750px;width:262px;height:190px;padding:20px 26px" {g(2, w="कुल कितना", fx="pop")}><p style="margin:0">Phone time</p><h3 style="font-size:50px;margin-top:24px">2m 10s</h3></div></section>''')

# 12 ---- app
ap = [('limit = st.slider("Nudge me after (seconds)", 5, 60, 10, 5)', typed(1, w="स्लाइडर", n=60)), ('run = st.toggle("Start study session")', typed(1, w="टॉगल", n=40)), ("", g(1)),
      ("cam = cv2.VideoCapture(0)", typed(2, n=26)), ("while True:", typed(2, w="लूप", n=12)), ("    ok, frame = cam.read()", typed(2, w="फ़्रेम पढ़ो", n=27)), ("    boxed, phone = look(frame)", typed(2, w="फ़ोन ढूँढो", n=31)),
      ("    if timer.update(phone, time.time()):", typed(2, w="टाइमर अपडेट", n=41)), ("        send_text(TOKEN, CHAT_ID, …)", typed(2, w="मैसेज भेजो", n=37)), ('    view.image(boxed, channels="BGR")', typed(2, w="मैसेज भेजो", d=0.7, n=38))]
rep = "".join(f'<rect x="{50 + i * 118}" y="{190 - v * 3.6:.0f}" width="74" height="{v * 3.6:.0f}" rx="6" fill="#0068c9"/><text x="{87 + i * 118}" y="{182 - v * 3.6:.0f}" text-anchor="middle" font-family="Inter" font-weight="600" font-size="18" fill="#262730">{v}s</text>' for i, v in enumerate((32, 14, 45, 39)))
S.append(f'''<section class="scene" data-scene="app">{prog(4, (1, 2, 3))}{ch("PART 4", "Put it together in Streamlit")}
{editor(60, 260, 1110, 590, "app.py (the core)", ap)}
<div class="tag" style="left:80px;top:880px;font-size:26px" {g(2, w="ज़ीरो", fx="pop")}>0 = your laptop's own webcam</div>
<div class="win stapp" style="left:1210px;top:260px;width:650px;height:780px" {g(0, 0.8, fx="pop")}><div class="bar" style="background:#e9ecf1;color:#555"><i></i><i></i><i></i><span class="nm" style="color:#555">localhost:8501</span></div><div class="in">
<h1 style="font-size:34px;white-space:nowrap">📵 Phone Distraction Detector</h1>
<div {g(1, w="स्लाइडर")}><div class="stlab">Nudge me after (seconds)</div><div class="sld" style="margin-top:44px"><b style="width:9%"></b><i style="left:9%"></i><em style="left:9%">10</em></div></div>
<div class="tgl" style="margin-top:30px" {g(1, w="टॉगल")}><div class="sw"></div><div class="sw on" style="position:absolute" {g(2, 0.4, until=3)}></div>Start study session</div>
<div style="display:flex;margin-top:24px" {g(1, w="तीन नंबर", fx="pop")}>{metrics("89%", "2m 10s", "4")}</div></div>
<div style="position:absolute;left:44px;top:430px;width:562px;height:320px;border-radius:10px;overflow:hidden" {g(2, w="लूप", until=3)}>{desk()}</div>
<div style="position:absolute;left:44px;top:420px;width:562px" {g(3, w="रिपोर्ट", fx="pop")}><div style="font:700 28px Inter;color:#262730">Your phone sessions</div><svg viewBox="0 0 540 220" style="width:562px;margin-top:20px"><path d="M30 190H520" stroke="#c9ccd3" stroke-width="2"/>{rep}</svg><div style="font:500 18px Inter;color:#4b4f5c;text-align:center">seconds on phone, each pickup</div></div></div></section>''')

# 13 ---- ethics
S.append(f'''<section class="scene" data-scene="ethics">{prog(None, (1, 2, 3, 4))}{ch("IMPORTANT", "Use it responsibly")}
<div class="x g" style="left:130px;top:340px;font-size:38px" {g(0, w="अपने ऊपर", fx="pop")}><span class="c">✓</span>On yourself</div>
<div class="x g" style="left:130px;top:460px;font-size:38px" {g(0, w="सहमति", fx="pop")}><span class="c">✓</span>With clear agreement</div>
<div class="x g" style="left:130px;top:580px;font-size:38px" {g(1, w="पढ़ाई का", fx="pop")}><span class="c">✓</span>As a study helper</div>
<div class="x r" style="left:1000px;top:340px;font-size:38px" {g(1, w="नज़र रखने", fx="pop")}><span class="c">✗</span>To watch someone</div>
<div class="x r" style="left:1000px;top:460px;font-size:38px" {g(1, w="डाँटिए", fx="pop")}><span class="c">✗</span>To scold anyone over a score</div>
<div class="card" style="left:130px;top:760px;width:1660px;padding:24px 30px" {g(1, w="ग़लत भी", fx="pop")}><h3>ℹ️ It can be wrong</h3><p>In our test it missed the phone in about 1 of 5 photos.</p></div></section>''')

# 14 ---- cinematic
N = {"cam": (0, 0, 0), "yolo": (1000, -40, -520), "timer": (2000, 0, 0), "tg": (2900, -100, -560), "you": (3800, 0, 0)}


def node(k, w, h, inner, title):
    x, y, z = N[k]
    return f'<div class="node" data-node="{k}" style="left:{-w // 2}px;top:{-h // 2}px;width:{w}px;height:{h}px;transform:translate3d({x}px,{y}px,{z}px)"><div class="nt">{title}</div>{inner}</div>'


pts = " ".join(f"{x + 1200},{z + 1600}" for x, y, z in N.values())
pic = lambda h, **k: f'<div style="position:absolute;left:28px;right:28px;top:66px;height:{h}px;border-radius:14px;overflow:hidden">{desk(**k)}</div>'
S.append(f'''<section class="scene" data-scene="demo">{V2CSS}{prog(None, (1, 2, 3, 4))}{ch("RUN IT", "Let's run it, and look inside")}
<style>[data-scene=demo] .node svg{{width:100%;height:100%;display:block}}</style>
<div class="win term" style="left:80px;top:290px;width:820px;height:220px" {g(0, until=1)}><div class="bar"><i></i><i></i><i></i><span class="nm">Terminal</span></div><div class="body" style="font-size:27px"><span class="cl" {typed(0, w="स्ट्रीमलिट रन", n=24)}><span class="ps">$</span> streamlit run app.py</span><span class="cl mut" {g(0, w="और स्टडी")}>Local URL: http://localhost:8501</span></div></div>
<div class="win stapp" style="left:960px;top:290px;width:880px;height:330px" {g(0, w="ऐप डॉट पाई", fx="pop", until=1)}><div class="bar" style="background:#e9ecf1;color:#555"><i></i><i></i><i></i><span class="nm" style="color:#555">localhost:8501</span></div><div class="in"><h1 style="font-size:38px">📵 Phone Distraction Detector</h1><div class="tgl" style="margin-top:40px"><div class="sw"></div><div class="sw on" style="position:absolute" {g(0, w="स्टडी सेशन", fx="pop")}></div>Start study session</div></div></div>
<div class="cine" data-live="pcine"><div class="st3"><div class="w3"><div class="floor"><svg viewBox="0 0 6400 3200"><polyline points="{pts}" fill="none" stroke="#3d7dff55" stroke-width="10" stroke-dasharray="30 26"/><polyline class="prog" points="{pts}" fill="none" stroke="#ffd43b" stroke-width="12" stroke-dasharray="6000" stroke-dashoffset="6000"/></svg></div>
{node("cam", 700, 500, pic(400, boxes=False), "<b>01</b>WEBCAM")}
{node("yolo", 760, 560, pic(400, center=True, cls="dy") + '<div style="position:absolute;left:28px;bottom:24px;font:700 27px JB;color:#5dffb0">centre is inside the person ✓</div>', "<b>02</b>DETECT")}
{node("timer", 480, 520, f'<div style="position:absolute;left:0;right:0;top:80px;display:flex;justify-content:center">{RING % (330, 330)}</div><div class="gr" style="position:absolute;bottom:36px;width:100%;text-align:center;font:700 26px JB;color:#ffd43b">grace: missed frame ignored</div>', "<b>03</b>TIMER")}
{node("tg", 440, 400, f'<div style="position:absolute;left:50%;top:80px;width:160px;height:160px;margin-left:-80px">{icon("telegram", 160)}</div><div style="position:absolute;bottom:34px;width:100%;text-align:center;font:700 27px JB">sendMessage ✓</div>', "<b>04</b>SEND")}
{node("you", 420, 640, f'<div style="position:absolute;left:24px;right:24px;top:64px;bottom:24px;border-radius:34px;background:linear-gradient(170deg,#294b7a,#162a48)"><div style="position:absolute;top:50px;width:100%;text-align:center;font:300 84px Inter">7:42</div>{nudge("top:220px;left:12px;right:12px;opacity:0")}</div>', "<b>05</b>YOUR PHONE")}
<div class="orb"></div>{'<div class="ghost"></div>' * 7}</div></div><div class="vig"></div>
<svg class="grain" width="2020" height="1180"><defs><pattern id="gr2" width="512" height="512" patternUnits="userSpaceOnUse">{grain}</pattern></defs><rect class="grr" width="2020" height="1180" fill="url(#gr2)"/></svg>
<div class="bars"><i class="bt" style="top:0"></i><i class="bb" style="bottom:0"></i></div><div class="capt"><b>01</b><span></span></div></div></section>''')

# 15 ---- repo
files = [".github/workflows", ".streamlit/secrets.toml.example", "tests", ".gitignore", "LICENSE", "README.md", "app.py", "detector.py", "nudge.py", "requirements.txt", "timer.py"]
S.append(f'''<section class="scene" data-scene="repo">{prog(5, (1, 2, 3, 4))}{ch("PART 5", "Put it on GitHub")}
{editor(70, 260, 640, 270, ".gitignore", [(".streamlit/secrets.toml", typed(1, w="सीक्रेट्स", n=24)), ("__pycache__/", typed(1, 1.8, n=12)), ("*.pt", typed(1, 2.4, n=4))])}
<div class="tag r" style="left:90px;top:556px;font-size:26px" {g(1, w="टोकन", fx="pop")}>🔒 your token is never uploaded</div>
<div class="win term" style="left:70px;top:630px;width:940px;height:410px"><div class="bar"><i></i><i></i><i></i><span class="nm">Terminal</span></div><div class="body" style="font-size:25px;line-height:1.55">{"".join(f'<span class="cl" {typed(2, w=w, d=d, n=len(c))}><span class="ps">$</span> {c}</span>' for c, w, d in (("git init", "गिट इनिट", None), ("git add .", "गिट ऐड", None), ('git commit -m "Phone detector v1"', "गिट कमिट", None), ("git branch -M main", "ब्रांच", None), ("git remote add origin &lt;repo URL&gt;", "लिंक जोड़िए", None), ("git push -u origin main", "गिट पुश", None)))}</div></div>
<div class="gh" style="left:1050px;top:260px;width:800px;height:582px" {g(2, w="ख़ाली", fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} you / <b>phone-distraction</b><span style="margin-left:auto;font:600 18px Inter;color:#7d8590">Public</span></div>
<div {g(2, w="गिट पुश", d=0.8)}>{"".join(f'<div class="row" style="padding:9px 24px"><span>{n}</span><span>Phone detector v1</span></div>' for n in files)}</div></div>
<div class="win term" style="left:1050px;top:870px;width:800px;height:170px" {g(3, fx="pop")}><div class="body" style="font-size:23px;line-height:1.5;padding:16px 24px"><span class="cl" {typed(3, w="क्लोन", n=30)}><span class="ps">$</span> git clone &lt;repo URL&gt;</span><span class="cl" {typed(3, w="सीक्रेट्स", n=34)}><span class="ps">$</span> pip install -r requirements.txt</span><span class="cl" {typed(3, w="चला", n=22)}><span class="ps">$</span> streamlit run app.py</span></div></div></section>''')

# 16 ---- secrets + tests
flow = [("git push", "github", "e6edf3", "हर पुश"), ("6 tests run", "githubactions", None, "छह टेस्ट"), ("Tests pass ✓", None, None, "पास होने"), ("Telegram message", "telegram", None, "टेलीग्राम")]
tst = [("def test_short_flicker_does_not_reset():", typed(2, n=40)), ("    t = PhoneTimer(limit=10, grace=2)", typed(2, w="ग्रेस", n=38)), ("    nudges = [s for s in range(0, 12)", typed(2, w="हर दूसरा", n=38)),
       ("              if t.update(s % 2 == 0, s)]", typed(2, w="हर दूसरा", d=0.6, n=42)), ("    assert nudges == [10]", typed(2, w="ठीक दस", n=26))]
S.append(f'''<section class="scene" data-scene="ghsecrets">{prog(5, (1, 2, 3, 4))}{ch("PRO STEP", "GitHub Secrets + automatic tests")}
''' + "".join(f'<div class="bx" style="left:{90 + i * 450}px;top:260px;width:380px;height:130px;flex-direction:row;gap:16px" {g(0, w=w, fx="pop")}>{icon(ic, 48, col) if ic else ""}{t}</div>' for i, (t, ic, col, w) in enumerate(flow)) + f'''
<svg class="arr" {g(0, 1.0)}>{ARR % "ax2"}{"".join(f'<path d="M{472 + i * 450} 325H{536 + i * 450}" stroke="#ffd43b" stroke-width="5" marker-end="url(#ax2)"/>' for i in range(3))}</svg>
<div class="gh" style="left:90px;top:440px;width:800px;height:440px" {g(1, fx="pop")}><div class="hd">⚙ Settings → <b {g(1, w="सीक्रेट्स एंड")}>Secrets and variables</b> <span {g(1, w="ऐक्शन्स")}>→ Actions</span></div>
<div style="padding:26px"><span class="btn">New repository secret</span></div><div class="row" {g(1, w="बॉट टोकन")}><span>🔒 BOT_TOKEN</span><span>Updated now</span></div><div class="row" {g(1, w="चैट आईडी")}><span>🔒 CHAT_ID</span><span>Updated now</span></div>
<div style="padding:26px;font:600 22px Inter;color:#7d8590" {g(1, w="जोड़िए")}>Values stay hidden after you save them.</div></div>
{editor(930, 440, 920, 340, "tests/test_core.py", tst)}
<div class="gh" style="left:930px;top:820px;width:450px;height:190px" {g(3, fx="pop")}><div class="hd">{icon("githubactions", 30)} Actions</div><div class="row" style="font-family:Inter"><span><span style="color:#3fb950">✓</span> 6 tests passed</span><span>main</span></div></div>
<div class="notif small" style="left:1410px;right:auto;top:820px;width:440px" {g(3, w="फ़ोन पर", fx="pop")}><div class="hd"><div class="tg">{TG}</div>Focus Bot · now</div><div class="t">✅ Tests passed, new version is live</div></div></section>''')

# 17 + 18 ---- challenge, outro
S.append(f'''<section class="scene" data-scene="challenge">{prog(None, (1, 2, 3, 4, 5))}{ch("YOUR TURN", "The challenge")}
<div class="card" style="left:130px;top:330px;width:800px;height:300px" {g(0, w="हर दिन", fx="pop")}><span class="num">1</span><h3>Save each day's focus score</h3><p>Write the date and score to a CSV file, then draw a weekly chart.</p></div>
<div class="card" style="left:990px;top:330px;width:800px;height:300px" {g(0, w="पच्चीस", fx="pop")}><span class="num">2</span><h3>Add a break every 25 minutes</h3><p>Pause the timer, so phone use in the break does not count.</p></div>
<div class="card" style="left:130px;top:700px;width:1660px;padding:24px 30px" {g(1, w="गिटहब लिंक", fx="pop")}><p style="margin:0;font:600 26px Inter;color:#9fb3cf">💬 Comment</p><h3 style="font:600 30px JB;margin-top:10px">Here's my version → github.com/&lt;you&gt;/phone-distraction</h3></div></section>''')
S.append(f'''<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:320px;width:1660px" {g(0)}>“Keep your phone in another room while you study.</div>
<div class="quote" style="left:130px;top:480px;width:1660px;color:#ffd43b" {g(0, w="सबसे अच्छा")}>The best detector is the one you never need.”</div>
<div class="card" style="left:130px;top:770px;width:1000px;padding:22px 30px" {g(1, w="मौसम", fx="pop")}><p style="margin:0">An idea for later</p><h3>A weather app that warns you before rain</h3></div>
<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div></section>''')

PLIVE = """
(function(){
const cl=(x)=>Math.max(0,Math.min(1,x)),eo=(x)=>1-Math.pow(1-cl(x),3),io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},sm=(a,b,x)=>cl((x-a)/(b-a));
const back=(x)=>{x=cl(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const cam=(K,t)=>{let c=K[0][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];c={};for(const k in A)c[k]=A[k]+(B[k]-A[k])*u;}if(t>=K[K.length-1][0])c=K[K.length-1][1];return c;};
const place=(w,c,t)=>{const s=Math.sin(t*.8)*.8;w.style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+s*.3}deg) rotateY(${c.yaw+s}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;};
const ring=(el,p)=>{el.querySelector('.arc').style.strokeDashoffset=779*(1-p);el.querySelector('.sec').textContent=Math.round(10*p);};
const cap=(e,list,starts,t,on)=>{let i=0;starts.forEach((x,k)=>{if(t>=x)i=k});e.querySelector('b').textContent='0'+(i+1);e.querySelector('span').textContent=list[i];const s=t-starts[i];e.style.opacity=on*cl(s/.35);e.style.transform=`translateX(${(1-eo(s/.5))*-30}px)`;};
window.LIVE.phook=function(el,t,s){
 const st=s.steps,L=s.lens,e0=st[0]+L[0],s1=st[1],tA=st[0]+L[0]*.24,tB=st[0]+L[0]*.5,tC=s1+1.2,tD=s1+L[1]*.34;
 const V=(x,z,d,yaw,pitch)=>({x,y:0,z,d,yaw,pitch});
 const K=[[0,V(0,0,900,14,-6)],[tA,V(110,0,420,6,-3)],[tB-.5,V(-1350,-360,560,16,-3)],[tB,V(-1350,-360,480,14,-3)],[tB+.75,V(1350,-360,560,-15,-3)],[tC,V(1350,-360,60,-12,-2)],[tD,V(0,-200,2350,0,-8)],[s.dur+1,V(0,-200,2550,0,-8)]];
 place(el.querySelector('.w3'),cam(K,t),t);
 const up=back(sm(.35,1.0,t));const h=el.querySelector('.hand');h.setAttribute('transform',`translate(0 ${(1-up)*230})`);
 el.querySelector('.bper').style.opacity=sm(.1,.4,t);el.querySelector('.bph').style.opacity=sm(1.0,1.2,t);
 ring(el.querySelector('.pring'),io(sm(tA,tB+.05,t)));
 const n=el.querySelector('.pphone .notif'),p=back(sm(tB+.55,tB+.95,t));n.style.opacity=sm(tB+.55,tB+.7,t);n.style.transform=`translateY(${(1-p)*-90}px)`;
 const f=Math.max(1-Math.abs(t-(tA+(tB-tA)*.4))/.4,1-Math.abs(t-(tB+.35))/.4,(1-Math.abs(t-(tC+tD)/2)/.7)*.6,0);el.querySelector('.st3').style.filter=`blur(${(f*4).toFixed(2)}px)`;
 cap(el.querySelector('.hcap'),['You pick up your phone','YOLO sees it and the timer runs','The message lands on that same phone','The whole system'],[.2,tA+.1,tB+.4,tC+.5],t,1-sm(tD-.3,tD,t));
 el.querySelectorAll('.hchips .chip').forEach((c,i)=>{const at=s1+L[1]*[.42,.62,.8][i],q=back(sm(at,at+.45,t));c.style.opacity=sm(at,at+.2,t);c.style.transform=`translateY(${(1-q)*40}px)`;});
};
window.LIVE.pcine=function(el,t,s){
 const N=""" + json.dumps(N) + """,st=s.steps,L=s.lens,a=st[1],on=sm(a-.3,a+.5,t);el.style.opacity=on;
 el.querySelectorAll('.bars i').forEach(b=>b.style.height=118*io(sm(a-.2,a+.8,t))+'px');
 const P=(k,d,yaw,pitch)=>({x:N[k][0],y:N[k][1],z:N[k][2],d,yaw,pitch}),m=st[4]+L[4]*.3;
 const c=cam([[a-.4,P('cam',900,24,-8)],[a+.7,P('cam',470,12,-5)],[st[2]-.4,P('cam',400,8,-4)],[st[2]+.6,P('yolo',500,-10,-5)],[st[3]-.3,P('yolo',330,-3,-3)],[st[3]+.7,P('timer',480,10,-5)],[st[4]-.2,P('timer',340,2,-3)],[m,P('tg',520,-14,-7)],[m+.8,P('you',520,12,-5)],[st[4]+L[4]+.4,P('you',300,0,-2)]],t);
 place(el.querySelector('.w3'),c,t);
 el.querySelectorAll('.node').forEach(n=>{const p=N[n.dataset.node];n.style.filter=`blur(${Math.min(7,Math.max(0,Math.hypot(p[0]-c.x,p[2]-c.z)-300)/180).toFixed(2)}px)`;});
 const q=(k)=>el.querySelector(`[data-node=${k}]`);
 q('cam').querySelector('.hand').setAttribute('transform',`translate(0 ${(1-back(sm(a+.4,a+1.3,t)))*230})`);
 const y=q('yolo');y.querySelector('.bper').style.opacity=sm(st[2]+.6,st[2]+.9,t);y.querySelector('.bph').style.opacity=sm(st[2]+1.1,st[2]+1.4,t);
 const dot=y.querySelector('svg > circle:last-child');dot.style.opacity=sm(st[2]+L[2]*.55,st[2]+L[2]*.6,t);y.lastElementChild.style.opacity=sm(st[2]+L[2]*.75,st[2]+L[2]*.8,t);
 ring(q('timer'),.9*sm(st[3]+.4,st[3]+L[3],t)+.1*sm(st[4],st[4]+.3,t));q('timer').querySelector('.gr').style.opacity=sm(st[3]+L[3]*.55,st[3]+L[3]*.6,t);
 const legs=[['cam','yolo',st[2]-.4,st[2]+.5],['yolo','timer',st[3]-.3,st[3]+.6],['timer','tg',st[4]+.2,m],['tg','you',m,m+.7]];
 const pos=(x)=>{for(const [A,B,t0,t1] of legs)if(x>=t0&&x<=t1){const u=io(sm(t0,t1,x)),p=N[A],r=N[B];return [p[0]+(r[0]-p[0])*u,p[1]+(r[1]-p[1])*u-Math.sin(Math.PI*u)*180,p[2]+(r[2]-p[2])*u+90];}return null;};
 const put=(e,o,op)=>{e.style.opacity=o?op:0;if(o)e.style.transform=`translate3d(${o[0]}px,${o[1]}px,${o[2]}px)`;};
 put(el.querySelector('.orb'),pos(t),1);el.querySelectorAll('.ghost').forEach((g,i)=>put(g,pos(t-(i+1)*.045),.6-i*.08));
 el.querySelector('.floor .prog').style.strokeDashoffset=6000*(1-legs.reduce((v,l)=>v+.25*io(sm(l[2],l[3],t)),0));
 const n=q('you').querySelector('.notif'),p=back(sm(m+.8,m+1.2,t));n.style.opacity=sm(m+.8,m+1,t);n.style.transform=`translateY(${(1-p)*-80}px)`;
 cap(el.querySelector('.capt'),['Webcam: you pick up the phone','Detect: YOLO finds the person and the phone','Timer: short gaps do not reset it','Send: the bot sends a text','Nudge: it lands on that same phone'],[a,st[2],st[3],st[4]+.2,m+.4],t,on);
 const f=Math.floor(t*25);el.querySelector('.grr').setAttribute('transform',`translate(${-(f*137)%512} ${-(f*91)%512})`);
};})();
"""
page = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}.ed .body,.term .body,.json,.card h3{{font-variant-ligatures:none;font-feature-settings:"calt" 0,"liga" 0}}</style></head><body><div class="bgfx"></div>
<div class="brand"><img src="../../assets/brand/logo_v2.png" style="height:56px">Python for <i>AI</i></div>
{"".join(S)}<script>{LIVEJS}{PLIVE}</script></body></html>'''
(HERE / "templates" / "pfa_phone_distraction.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S))
