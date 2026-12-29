#!/usr/bin/env python3
"""Builds templates/pfa_ai_faceoff.html. World: a sunny mountain road. Three jeeps are the three apps (A, B, C, names only in the reveal), toll gates are payments.
Every number comes from projects/ai-faceoff/tests/real_run.json; the phones show real screenshots of the three answers."""
import base64
import html
import json
import re
from pathlib import Path

from hills import CAR, HILLCSS, HILLJS, LANES, gate, jeep, land, roads, sign, tree

HERE = Path(__file__).resolve().parent
PRO = HERE.parent / "projects/ai-faceoff"

src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, ch, g, typed, icon = (NS[k] for k in ("CSS", "ch", "g", "typed", "icon"))
editor = lambda x, y, w, h, name, lines, size=27: NS["editor"](x, y, w, h, name, lines).replace('class="body"', f'class="body" style="font-size:{size}px;line-height:1.62"')
INTRO, V2CSS, LIVEJS, HOOK_CSS = (NS[k] for k in ("INTRO", "V2CSS", "LIVEJS", "HOOK_CSS"))
SPEC = json.loads((HERE / "specs/pfa_ai_faceoff.json").read_text(encoding="utf-8"))
SAY = {s["id"]: s["say"] for s in SPEC["scenes"]}
val = lambda x: x if isinstance(x, str) else next(iter(x.values()))
R = json.loads((PRO / "tests/real_run.json").read_text(encoding="utf-8"))["results"]
WHO = {"A": "ChatGPT", "B": "Claude", "C": "Gemini"}
PTS = {w: sum(x["ok"] for x in R[n]) for w, n in WHO.items()}
TESTS = [x["test"] for x in R["Claude"]]
assert PTS == {"A": 11, "B": 12, "C": 11} and [w for w in "AC" if not R[WHO[w]][3]["ok"]] == ["A", "C"] and len(TESTS) == 12 and "5 payments" in R["ChatGPT"][3]["note"] and "5 payments" in R["Gemini"][3]["note"]

card = lambda x, y, w, h, body, a, extra="": f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" {a}>{body}</div>'
tag = lambda x, y, t, a, cls="", size=27: f'<div class="tag {cls}" style="left:{x}px;top:{y}px;font-size:{size}px" {a}>{t}</div>'
two = lambda t, p, c="", q=28: f'<h3 style="font-size:38px;{c}">{t}</h3><p style="font-size:{q}px;margin-top:8px;color:#dbe6f5">{p}</p>'
term = lambda x, y, w, h, name, lines, a, size=27: f'<div class="win term" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {a}><div class="bar"><i></i><i></i><i></i><span class="nm">{name}</span></div><div class="body" style="font-size:{size}px;line-height:1.6">{"".join(lines)}</div></div>'
tl = lambda t, a, c="": f'<span class="cl {c}" {a}>{t}</span>'
PS = '<span class="ps">$</span> '
RED, GRN, YEL = "#ff8f8f", "#58c17c", "#ffd43b"


def bubble(x, y, hindi, english, a, jarvis=False, size=54):
    return f'<div class="bub{" j" if jarvis else ""}" style="left:{x}px;top:{y}px;font-size:{size}px" {a}>{hindi}<small>{english}</small></div>'


arrow = lambda x, y, a, w=150: f'<svg style="position:absolute;left:{x}px;top:{y}px" width="{w}" height="70" viewBox="0 0 {w} 70" {a}><path d="M6 35H{w - 14}M{w - 42} 9L{w - 10} 35L{w - 42} 61" stroke="#ffd43b" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
live = lambda x, y, what, body, a="": f'<div style="position:absolute;left:{x}px;top:{y}px" {a}><div data-live="{what}">{body}</div></div>'
IMG = {w: "data:image/jpeg;base64," + base64.b64encode((HERE / f"assets/faceoff/{w}.jpg").read_bytes()).decode() for w in "ABC"}
CSSIMG = "<style>" + "".join(f".im{w}{{background:url({IMG[w]}) 0 0/100% auto no-repeat}}" for w in "ABC") + "</style>"
LH = {"A": 4587, "B": 4586, "C": 3368}


def phone(w, x, y, wide, tall, scroll=0, a="", cls="", extra=""):
    """A phone with a real screenshot. scroll = CSS pixels of the 390 px wide app."""
    k = (wide - 24) / 390
    return f'<div class="phone {cls}" style="position:absolute;left:{x}px;top:{y}px;width:{wide}px;height:{tall}px" {a}><div><div class="shotp im{w}" data-k="{k}" style="position:absolute;left:0;width:100%;top:{-scroll * k:.0f}px;height:{LH[w] / 560 * 390 * k:.0f}px"></div>{extra}</div></div>'


badge = lambda w, s=70: f'<span style="display:inline-block;width:{s}px;height:{s}px;border-radius:50%;background:{CAR[w]};color:#fff;font:900 {s * .62:.0f}px/{s}px Inter;text-align:center;vertical-align:middle">{w}</span>'
S = []


def prog(on=None, done=()):
    names = ["1 Prompt", "2 Tests", "3 The question", "4 Names"]
    return '<div class="prog">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


at3 = lambda x, y, z, b, c="", a="": f'<div class="h3 {c}" {a} style="transform:translate3d({x}px,{y}px,{z}px)">{b}</div>'
GX = {"A": [2300, 2800, 3300, 3800, 4300], "B": [2300, 2966, 3633, 4300], "C": [2300, 2800, 3300, 3800, 4300]}
FAR = "".join(at3(x, 20 + (i % 3) * 6, -560 - (i % 2) * 60, tree(1.1 + (i % 4) * .14, ["#2f8f5b", "#3b9c66", "#287f50"][i % 3])) for i, x in enumerate(range(-1500, 7000, 430)))
SIGNS = at3(420, 22, -500, sign("1 prompt")) + at3(1500, 22, -500, sign("100 ÷ 3", 1.1)) + at3(5150, 22, -500, sign("Home", 1.15))
GATES = "".join(at3(x, LANES[w][1] - 34, LANES[w][0] - 14, gate(i + 1, .72), "gt", f'data-car="{w}" data-x="{x}"') for w in "ABC" for i, x in enumerate(GX[w]))
WORLD = FAR + SIGNS + roads(-3000, 9000) + "".join(f'<div class="h3 jp" data-car="{w}">{jeep(w)}</div>' for w in "A") + GATES + "".join(f'<div class="h3 jp" data-car="{w}">{jeep(w)}</div>' for w in "BC")
SHADE = '<div style="position:absolute;left:0;top:0;width:760px;height:230px;background:radial-gradient(700px 210px at 0 0,#0b1b36d9,#0b1b3600)"></div>'

# 1 ---- cold open
S.append(f"""<section class="scene" data-scene="hook">{HILLCSS}{CSSIMG}{V2CSS}{HOOK_CSS}
<div class="hk" data-live="lhook" style="background:#58b4f0">{land()}<div class="st3"><div class="w3">{WORLD}</div></div>{SHADE}
<div class="nm" style="position:absolute;right:70px;top:60px;opacity:0"><div style="display:flex;gap:16px">{"".join(f'<span class="nn" style="background:#10253f;color:#fff;border-radius:18px;padding:16px 30px;font:900 46px Inter">{n}</span>' for n in ("Gemini", "ChatGPT", "Claude"))}</div></div>
<div class="pq" style="position:absolute;left:0;right:0;top:0;bottom:0">{"".join(f'<div class="pp" style="position:absolute;left:{420 + i * 380}px;top:120px;opacity:0">{phone(w, 0, 0, 330, 600)}<div style="position:absolute;left:115px;top:-46px">{badge(w, 100)}</div><div style="position:absolute;left:0;width:330px;top:626px;text-align:center"><span style="background:#10253f;color:{YEL};border-radius:16px;padding:10px 26px;font:900 42px Inter">who?</span></div></div>' for i, w in enumerate("ABC"))}</div>
<div class="hcap"><b>01</b><span></span></div>
<div class="hchips"><div class="chip y"><span class="ic">1</span>One prompt</div><div class="chip"><span class="ic">12</span>Tests</div><div class="chip y"><span class="ic">?</span>Names later</div></div></div></section>""")
S.append(INTRO)

# 2 ---- rules
rule = lambda i, a, b, w: card(70, 250 + i * 190, 860, 168, f'<div style="display:flex;align-items:center;gap:32px"><div style="flex:none;width:92px;height:92px;border-radius:50%;background:{YEL};color:#10253f;font:900 48px/92px Inter;text-align:center">{i + 1}</div><div><h3 style="font-size:46px">{a}</h3><p style="font-size:32px;margin-top:6px;color:#dbe6f5">{b}</p></div></div>', g(0, w=w, fx="pop"), "padding:36px 40px")
S.append(f"""<section class="scene" data-scene="rules">{prog()}{ch("FAIR PLAY", "The rules, and one confession")}
{rule(0, "One prompt", "word for word the same", "प्रॉम्प्ट")}{rule(1, "One day", "29 December 2026", "उनतीस")}{rule(2, "One try", "the first answer counts", "मौक़ा")}{rule(3, "No repairs", "not one letter of the code changed", "बदलाव")}
<div style="position:absolute;left:990px;top:250px;width:860px;height:330px;border-radius:20px;background:#3a2f12;box-shadow:inset 0 0 0 3px {YEL};padding:44px 50px;box-sizing:border-box" {g(1, .1, fx="pop")}><div style="font:800 46px Inter;color:{YEL}">✋ Please know this</div><p style="margin:22px 0 0;font:600 38px/1.45 Inter;color:#fff" {g(1, w="मदद", fx="pop")}>We make these videos with the help of Claude.</p><p style="margin:6px 0 0;font:600 38px/1.45 Inter;color:#fff" {g(1, w="मुक़ाबले", fx="pop")}>And Claude is one of the three.</p></div>
<div style="position:absolute;left:990px;top:610px;width:860px;height:378px;border-radius:20px;background:#143527;box-shadow:inset 0 0 0 3px {GRN};padding:34px 50px;box-sizing:border-box" {g(2, .1, fx="pop")}><div style="font:800 42px Inter;color:{GRN}">So everything is open</div><p style="margin:18px 0 0;font:600 34px/1.6 Inter;color:#eafaf0"><span {g(2, w="लिस्ट", fx="pop")}>📋 The test list: written by a helper</span><br><span {g(2, w="सिर्फ़ प्रॉम्प्ट", fx="pop")}>👀 It saw only the prompt, no app</span><br><span {g(2, w="वो भी", fx="pop")}>🤖 That helper is Claude too</span><br><span {g(2, w="गिटहब", fx="pop")}>🔓 Prompt, apps, tests: on GitHub</span></p></div></section>""")

# 3 ---- the prompt
S.append(f"""<section class="scene" data-scene="prompt">{prog(1)}{ch("THE PROMPT", "“Trip Splitter”, in one HTML file")}
<div style="position:absolute;left:70px;top:250px;width:1010px;height:770px;border-radius:20px;background:#fdf8ea;color:#33230f;padding:44px 54px;box-sizing:border-box;font:600 35px/1.42 Inter" {g(0, fx="pop")}><b style="font-weight:800">What it must do (shortened)</b><br>
1. Add and remove friends<br>2. Add an expense: amount, who paid, who shares it<br>3. Show the total and each friend's balance<br><span class="hl0" style="border-radius:8px" {g(0, w="किसे")}>4. Show who pays whom</span><br><span style="display:inline-block;margin-left:38px;background:#ffd43b;border-radius:8px;padding:0 12px" {g(1, w="भुगतान", fx="pop")}>with as few payments as possible</span><br>5. Edit or delete an expense<br>6. Keep everything after a reload<div style="height:20px"></div><b style="font-weight:800">Rules</b><br>One file, no internet, easy on a phone<br><span style="background:#ffd43b;border-radius:8px;padding:0 12px" {g(1, w="सौ", fx="pop")}>100 shared by 3 must add up exactly</span></div>
<div style="position:absolute;left:1130px;top:250px;width:720px;height:380px;border-radius:20px;overflow:hidden;background:linear-gradient(#58b4f0,#a9dcfb 60%,#6fbf73 60%)" {g(0, w="ट्रिप", fx="pop")}><div style="position:absolute;left:0;right:0;top:290px;height:60px;background:#4a5468;border-top:6px solid #f2efe6"></div>{live(300, 326, "ljeep", jeep("A", .8))}</div>
{card(1130, 660, 720, 170, two("🍽️ Tara pays for lunch", "🏨 Joy pays for the hotel", "font-size:38px", 34), g(0, w="अलग-अलग", fx="pop"), "padding:36px 46px")}{card(1130, 850, 720, 170, two("Who owes whom?", "the app must tell you", f"font-size:46px;color:{YEL}", 34), g(0, w="आख़िर", fx="pop"), "padding:36px 46px")}</section>""")

# 4 ---- three apps
lab = lambda w, x, t, s, c, d=.1: f'<div style="position:absolute;left:{x}px;top:900px;width:560px;height:120px;border-radius:18px;background:#192c4b;box-shadow:inset 0 0 0 3px {CAR[w]};padding:0 26px;box-sizing:border-box;display:flex;align-items:center;gap:20px;font:700 32px/1.25 Inter" {g(s, w=c, fx="pop")}>{badge(w, 70)}<span>{t}</span></div>'
S.append(f"""<section class="scene" data-scene="apps">{prog(1)}{ch("REAL SCREENSHOTS", "App A, app B, app C")}
<div data-live="lapps">{"".join(phone(w, 130 + i * 620, 235, 440, 645, 0, g(0, round(.1 + i * .15, 2), fx="pop"), "ap" + w) for i, w in enumerate("ABC"))}</div>
{lab("A", 70, "The total stands at the very top", 0, "सबसे ऊपर")}{lab("B", 690, "What each friend paid, and the share", 1, "हिस्सा")}{lab("C", 1310, "Least scrolling, all names shown", 2, "स्क्रॉल")}</section>""")

# 5 ---- twelve tests
tst = lambda i, t: f'<div style="display:grid;grid-template-columns:54px 1fr 74px 74px 74px;align-items:center;height:61px;border-top:2px solid #2c4570;font:600 29px Inter;white-space:nowrap"><b style="font:800 24px JB;color:#8fb3df">{i + 1}</b>{t}{"".join(f"<span style=text-align:center {g(1, .3 + i * .28 if i < 3 else .9 + i * .28, fx="pop")}>✅</span>" if i != 3 else f"<b style=text-align:center;color:{YEL};font-size:36px {g(1, w="ग्यारह", fx="pop")}>?</b>" for w in "ABC")}</div>'
S.append(f"""<section class="scene" data-scene="tests">{prog(2, (1,))}{ch("12 TESTS", "Python uses each app like a person")}
{card(70, 235, 1080, 800, f'<div style="display:grid;grid-template-columns:54px 1fr 74px 74px 74px;height:52px;align-items:center"><span></span><span></span>{"".join(f"<span style=text-align:center>{badge(w, 46)}</span>" for w in "ABC")}</div>' + "".join(tst(i, t) for i, t in enumerate(TESTS)), g(0, .1, fx="pop"), "padding:8px 36px")}
<div data-live="ltap">{phone("C", 1210, 235, 380, 560, 0, g(0, w="फ़ोन", fx="pop"), "tp", '<div class="dot" style="position:absolute;width:56px;height:56px;margin:-28px;border-radius:50%;background:#ffd43baa;box-shadow:0 0 0 6px #ffd43b55;left:100px;top:100px"></div>')}</div>
{card(1620, 235, 250, 560, "".join(f'<p style="margin:0 0 34px;font:700 32px/1.2 Inter;color:#eef3fb" {g(s, w=w, fx="pop")}>{t}</p>' for t, s, w in (("👥<br>friends", 0, "दोस्त"), ("🧾<br>expenses", 0, "ख़र्च"), ("✈️<br>offline", 1, "इंटरनेट"), ("🔄<br>reload", 1, "दोबारा"))), g(0, .3, fx="pop"), "padding:36px 34px")}
{card(1210, 830, 660, 205, f'<div style="display:flex;align-items:center;gap:30px"><div style="font:900 104px/1 Inter Display,Inter;letter-spacing:-4px;white-space:nowrap;color:{GRN}">11 / 12</div><p style="margin:0;font-size:34px;line-height:1.3;color:#eef3fb">passed by<br>all three</p></div>', g(1, w="ग्यारह", fx="pop"), "padding:50px 44px")}</section>""")

# 6 ---- 100 by 3
share = lambda i, n, p, last: f'<div style="position:absolute;left:{70 + i * 390}px;top:250px;width:360px;height:330px;border-radius:20px;background:#192c4b;box-shadow:inset 0 0 0 2px #2c4570;text-align:center;padding-top:44px;box-sizing:border-box" {g(0, w="हिस्सा", fx="pop", d=round(i * .15, 2))}><div style="font-size:84px;line-height:1">{n}</div><div style="font:900 66px JB;margin-top:26px;color:#fff;position:relative">33.3{f"<span style=position:relative><span {g(0, .1, until=1)}>3</span><b style=position:absolute;left:0;color:{GRN} {g(1, w="बचा", fx="pop")}>4</b></span>" if last else "3"}</div></div>'
S.append(f"""<section class="scene" data-scene="hundred">{prog(2, (1,))}{ch("TEST 2", "100 shared by three")}
{share(0, "👩", 0, False)}{share(1, "👦", 0, False)}{share(2, "👧", 0, True)}
<div style="position:absolute;left:1260px;top:250px;width:590px;height:330px;border-radius:20px;background:#3a1c26;box-shadow:inset 0 0 0 3px {RED};padding:56px 46px;box-sizing:border-box" {g(0, w="एक पैसा", fx="pop")}><div style="font:900 96px JB;color:{RED}">99.99</div><p style="margin:20px 0 0;font:600 36px Inter;color:#f4dfe3">one paisa is missing</p></div>
{editor(70, 630, 1130, 330, "the idea in all three apps", [("amount = 100 * 100        # 10,000 paise", g(1, w="पूरे नंबरों")), ("share  = amount // 3      # 3,333 each", g(1, w="पूरे नंबरों", d=.4)), ("left   = amount % 3       # 1 paisa", g(1, w="बचा"))], 38)}
{card(1260, 630, 590, 330, f'<div style="font:900 130px/1 JB;color:{GRN}">0.00</div><p style="font-size:36px;margin-top:26px">all balances together</p><p style="font-size:36px;margin-top:10px">{badge("A", 48)} {badge("B", 48)} {badge("C", 48)} ✅</p>', g(1, w="ज़ीरो", fx="pop"), "padding:48px 46px")}</section>""")

# 7 ---- the trip
E7 = [("🏨", "Hotel", "1,200"), ("🚆", "Train", "600"), ("🍲", "Dinner", "1,000"), ("⛵", "Boat", "750"), ("🥪", "Lunch", "500"), ("🚕", "Taxi", "500"), ("🏛️", "Museum", "600")]
BAL = [("Asha", -400), ("Ravi", -450), ("Tara", -100), ("Kabir", 250), ("Meera", 200), ("Joy", 500)]
S.append(f"""<section class="scene" data-scene="trip">{prog(3, (1, 2))}{ch("TEST 3", "Six friends, seven expenses")}
{card(70, 250, 560, 700, "".join(f'<div style="display:flex;align-items:center;gap:20px;height:78px;border-top:{0 if i == 0 else 2}px solid #2c4570;font:600 34px Inter" {g(0, w="सात", fx="pop", d=round(i * .12, 2))}><span style="font-size:40px">{a}</span>{b}<b style="margin-left:auto;font-family:JB">{c}</b></div>' for i, (a, b, c) in enumerate(E7)) + f'<div style="display:flex;border-top:4px solid {YEL};padding-top:14px;font:900 44px Inter;color:{YEL}" {g(0, w="पाँच हज़ार", fx="pop")}>Total<span style="margin-left:auto;font-family:JB">5,150</span></div>', g(0, .1, fx="pop"), "padding:22px 44px")}
{"".join(f'<div style="position:absolute;left:{690 + (i % 3) * 395}px;top:{310 if i < 3 else 660}px;width:370px;height:210px;border-radius:20px;background:{"#3a1c26" if v < 0 else "#143527"};box-shadow:inset 0 0 0 3px {RED if v < 0 else GRN};padding:32px 36px;box-sizing:border-box" {g(0, w="हिसाब", fx="pop", d=round(i * .1, 2))}><div style="font:800 42px Inter">{n}</div><div style="font:900 70px JB;margin-top:8px;color:{RED if v < 0 else GRN}">{v:+d}</div></div>' for i, (n, v) in enumerate(BAL))}
<div style="position:absolute;left:690px;top:252px;font:800 38px Inter;color:{RED}" {g(1, w="देने", fx="pop")}>They must pay</div><div style="position:absolute;left:690px;top:602px;font:800 38px Inter;color:{GRN}" {g(1, w="मिलने", fx="pop")}>They get money</div>
{tag(690, 910, "The fewest payments: how many?", g(1, w="कम-से-कम", fx="pop"), "", 46)}</section>""")

# 8 ---- the question
F5 = [("Ravi", "Joy", 450), ("Asha", "Joy", 50), ("Asha", "Kabir", 250), ("Asha", "Meera", 100), ("Tara", "Meera", 100)]
F4 = [("Asha", "Joy", 400), ("Tara", "Joy", 100), ("Ravi", "Kabir", 250), ("Ravi", "Meera", 200)]
from math import hypot  # noqa: E402
sys_bal = dict(BAL)
for F in (F5, F4):
    left = dict(sys_bal)
    for a_, b_, v_ in F:
        left[a_] += v_; left[b_] -= v_
    assert not any(left.values()), left


def net(x, y, P, F, s, words, colors, a=""):
    out = ""
    for i, (p, q, v) in enumerate(F):
        (x1, y1), (x2, y2) = P[p], P[q]
        L = hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        ax, ay, bx, by = x1 + ux * 78, y1 + uy * 50, x2 - ux * 92, y2 - uy * 62
        t = .36 if (i % 2) else .58
        mx, my = ax + (bx - ax) * t, ay + (by - ay) * t
        out += f'<g {g(s, w=words, fx="pop", d=round((.55 if len(F) == 5 else .3) * i, 2))}><path d="M{ax:.0f} {ay:.0f}L{bx:.0f} {by:.0f}" stroke="{colors[i]}" stroke-width="8"/><path d="M{bx + ux * 22:.0f} {by + uy * 22:.0f}l{-ux * 30 - uy * 16:.0f} {-uy * 30 + ux * 16:.0f}l{uy * 32:.0f} {-ux * 32:.0f}z" fill="{colors[i]}"/><rect x="{mx - 42:.0f}" y="{my - 24:.0f}" width="84" height="48" rx="12" fill="#10253f"/><text x="{mx:.0f}" y="{my + 11:.0f}" text-anchor="middle" font-family="JB" font-weight="800" font-size="32" fill="#fff">{v}</text></g>'
    who = "".join(f'<g><rect x="{px - 76}" y="{py - 34}" width="152" height="68" rx="34" fill="{"#ff8d8d" if sys_bal[n] < 0 else "#58c17c"}"/><text x="{px}" y="{py + 13}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="36" fill="#10253f">{n}</text></g>' for n, (px, py) in P.items())
    return f'<svg style="position:absolute;left:{x}px;top:{y}px;overflow:visible" width="820" height="520" {a}>{out}{who}</svg>'


P5 = {"Ravi": (120, 60), "Asha": (120, 250), "Tara": (120, 440), "Joy": (690, 60), "Kabir": (690, 250), "Meera": (690, 440)}
P4 = {"Asha": (120, 50), "Tara": (120, 190), "Joy": (690, 120), "Ravi": (120, 380), "Kabir": (690, 310), "Meera": (690, 450)}
S.append(f"""<section class="scene" data-scene="mistake">{prog(3, (1, 2))}{ch("TEST 4", "The question that two apps missed")}
<div style="position:absolute;left:70px;top:235px;width:870px;height:800px;border-radius:20px;background:#192c4b;box-shadow:inset 0 0 0 2px #2c4570" {g(0, .1, fx="pop")}></div><div style="position:absolute;left:110px;top:262px;display:flex;align-items:center;gap:18px;font:900 70px Inter;color:{RED}" {g(0, w="पाँच", fx="pop")}>{badge("A", 76)}{badge("C", 76)}<span style="margin-left:12px">5 payments</span></div>
<div style="position:absolute;left:980px;top:235px;width:870px;height:800px;border-radius:20px;background:#192c4b;box-shadow:inset 0 0 0 2px #2c4570" {g(0, .2, fx="pop")}></div><div style="position:absolute;left:1020px;top:262px;display:flex;align-items:center;gap:18px;font:900 70px Inter;color:{GRN}" {g(0, w="चार", fx="pop")}>{badge("B", 76)}<span style="margin-left:12px">4 payments</span></div>
{net(95, 400, P5, F5, 1, "ज़्यादा", ["#ffd43b"] * 5)}<div style="position:absolute;left:110px;top:945px;font:700 34px Inter;color:#dbe6f5" {g(1, w="आसान", fx="pop")}>The shortcut: biggest debt → biggest claim</div>
<div style="position:absolute;left:1005px;top:398px;width:820px;height:248px;border-radius:24px;background:#22d3ff1c;box-shadow:inset 0 0 0 4px #22d3ff" {g(2, w="ग्रुप", fx="pop")}></div><div style="position:absolute;left:1005px;top:660px;width:820px;height:252px;border-radius:24px;background:#ff9ec41c;box-shadow:inset 0 0 0 4px #ff9ec4" {g(2, w="ग्रुप", fx="pop", d=.3)}></div>
{net(1005, 400, P4, F4, 2, "दो भुगतान", ["#22d3ff", "#22d3ff", "#ff9ec4", "#ff9ec4"])}<div style="position:absolute;left:1020px;top:945px;font:700 34px Inter;color:#dbe6f5" {g(2, w="अंदर", fx="pop")}>Two groups, each settles inside: 2 + 2</div></section>""")

# 9 ---- honest
S.append(f"""<section class="scene" data-scene="honest">{prog(3, (1, 2))}{ch("LET US BE FAIR", "How much does it matter?")}
{card(70, 250, 560, 330, two("Nobody pays a wrong amount", "every friend ends at 0", f"font-size:46px;color:{GRN}", 36), g(0, w="ग़लत नहीं", fx="pop"), "padding:60px 48px")}{card(70, 610, 560, 330, two("One payment more", "one extra transfer on the phone", f"font-size:46px;color:{YEL}", 36), g(0, w="ज़्यादा", fx="pop"), "padding:60px 48px")}
<div style="position:absolute;left:680px;top:250px;width:1170px;height:690px;border-radius:20px;background:#192c4b;box-shadow:inset 0 0 0 2px #2c4570" {g(1, .1, fx="pop")}></div><div style="position:absolute;left:730px;top:288px;font:700 36px Inter;color:#dbe6f5" {g(1, w="दो हज़ार", fx="pop")}>2,000 random trips, 6 friends each</div>
<div style="position:absolute;left:730px;top:360px;width:1060px;height:300px;display:grid;grid-template-columns:repeat(80,1fr);gap:3px" {g(1, w="दो हज़ार", fx="pop", d=.2)}>{"".join(f'<i style="border-radius:3px;background:{YEL if i % 113 == 40 else "#35507d"}"></i>' for i in range(2000))}</div>
<div style="position:absolute;left:730px;top:700px;display:flex;align-items:center;gap:40px" {g(1, w="अठारह", fx="pop")}><span style="font:900 170px/1 Inter Display,Inter;letter-spacing:-6px;color:{YEL}">18</span><span style="font:600 38px/1.4 Inter;color:#eef3fb">times the shortcut<br>needed an extra payment</span></div>
{tag(70, 970, "Our trip was made to show the difference", g(1, w="जान-बूझकर", fx="pop"), "b", 38)}</section>""")

# 9b --- one weak spot in each app
wkc = lambda i, w, s, c, h, p, x: f'<div style="position:absolute;left:{70 + i * 605}px;top:250px;width:570px;height:700px;border-radius:20px;background:#192c4b;box-shadow:inset 0 0 0 3px {CAR[w]};padding:42px 40px;box-sizing:border-box" {g(s, w=c, fx="pop")}><div style="display:flex;align-items:center;gap:22px">{badge(w, 84)}<div style="font:800 42px/1.12 Inter">{h}</div></div><div style="margin-top:34px;height:300px;border-radius:16px;background:#0c1a30;padding:28px 30px;box-sizing:border-box;font:600 31px/1.55 Inter;color:#eef3fb">{x}</div><p style="font:500 32px/1.4 Inter;color:#dbe6f5;margin:28px 0 0">{p}</p></div>'
S.append(f"""<section class="scene" data-scene="weak">{prog(3, (1, 2))}{ch("NOT IN THE TEST LIST", "One weak spot in each app")}
{wkc(0, "A", 0, "ऐप ए", "Editing can go wrong", "The most serious one: the numbers can change.", f'1. Edit “Taxi”<br><span {g(0, w="नया दोस्त", fx="pop")}>2. Add a new friend</span><br><span style="color:{RED}" {g(0, w="बिगड़", fx="pop")}>3. Payer and sharers jump back.<br>Save now, and it is wrong</span>')}
{wkc(1, "B", 1, "ऐप बी", "More than 20 people", "Big groups get the same shortcut as in A and C.", f'21 people, 7 small groups<br><span style="color:{RED}">App B: 20 payments</span><br><span style="color:{GRN}">Enough: 14 payments</span>')}
{wkc(2, "C", 1, "ऐप सी", "Many extra taps", "In a new trip nobody is ticked.", '☐ Asha &nbsp; ☐ Kabir<br>☐ Meera &nbsp; ☐ Ravi<br>☐ Tara &nbsp; ☐ Joy<br>One tap for each friend')}</section>""")

# 10 ---- reveal
rv = lambda i, w, c: f'<div style="position:absolute;left:{70 + i * 605}px;top:235px;width:570px;height:500px;border-radius:24px;overflow:hidden;background:linear-gradient(#58b4f0,#a9dcfb 62%,#6fbf73 62%)" {g(0, .1 + i * .12, fx="pop")}><div style="position:absolute;left:0;right:0;top:404px;height:58px;background:#4a5468;border-top:6px solid #f2efe6"></div>{live(285, 440, "ljeep", jeep(w, .92))}<div style="position:absolute;left:0;right:0;top:26px;text-align:center" {g(0, w=c, fx="pop")}><span style="display:inline-block;background:#10253f;color:#fff;border-radius:20px;padding:10px 40px;font:900 66px Inter">{WHO[w]}</span></div></div>'
sc_ = lambda i, w, c: f'<div style="position:absolute;left:{70 + i * 605}px;top:755px;width:570px;height:130px;border-radius:20px;background:#192c4b;box-shadow:inset 0 0 0 3px {CAR[w]};text-align:center;font:900 82px/130px Inter Display,Inter;letter-spacing:-3px" {g(1, w=c, fx="pop", d=i * .1)}>{PTS[w]}<span style="font-size:46px;letter-spacing:0;color:#9fb3cf"> / 12</span></div>'
S.append(f"""<section class="scene" data-scene="reveal">{prog(4, (1, 2, 3))}{ch("THE NAMES", "Who built which app?")}
{rv(0, "A", "चैट")}{rv(1, "B", "क्लॉड")}{rv(2, "C", "जेमिनाय")}{sc_(0, "A", "ग्यारह")}{sc_(1, "B", "बारह")}{sc_(2, "C", "बारह")}
<div style="position:absolute;left:70px;top:912px;font:700 38px Inter;color:{YEL}" ><span {g(1, w="हमेशा", fx="pop")}>This is not a ranking of the three AIs.</span> <span {g(1, w="प्रॉम्प्ट", fx="pop")}>One prompt, one day, one try.</span></div>
<div style="position:absolute;left:70px;top:972px;font:600 32px Inter;color:#dbe6f5" ><span {g(2, w="एक जैसे", fx="pop")}>Not quite equal:</span> <span {g(2, w="ऐप में पूछा", fx="pop")}>ChatGPT and Gemini in their apps,</span> <span {g(2, w="नोट", fx="pop")}>model not noted.</span> <span {g(3, w="हेल्पर", fx="pop")}>Claude: a separate helper, Sonnet 5.6.</span></div></section>""")

# 11 ---- lessons
les = lambda i, t, p, s, w, x, w2, w3: f'<div style="position:absolute;left:{70 + i * 605}px;top:250px;width:570px;height:660px;border-radius:20px;background:#192c4b;box-shadow:inset 0 0 0 2px #2c4570;padding:48px 44px;box-sizing:border-box" {g(s, w=w, fx="pop")}><div style="width:92px;height:92px;border-radius:50%;background:{YEL};color:#10253f;font:900 52px/92px Inter;text-align:center">{i + 1}</div><div style="font:800 46px/1.15 Inter;margin-top:32px;height:110px">{t}</div><div style="margin-top:28px;border-radius:16px;background:#0c1a30;padding:26px 28px;font:600 30px/1.5 JB;color:#cfe0f5;font-variant-ligatures:none" {g(s, w=w2, fx="pop")}>{x}</div><p style="font:500 31px/1.4 Inter;color:#dbe6f5;margin:26px 0 0" {g(s, w=w3, fx="pop")}>{p}</p></div>'
S.append(f"""<section class="scene" data-scene="lesson">{prog(4, (1, 2, 3))}{ch("FOR YOUR PROMPTS", "Three lessons")}
{les(0, "Write it with numbers", "All three got this right", 0, "पहली", "“100 shared by 3<br>must add up<br>exactly”", "सौ", "सही")}{les(1, "Keep one example with a known answer", "You check, not the AI", 1, "दूसरी", "6 friends,<br>7 expenses<br>→ 4 payments", "उदाहरण", "पता")}{les(2, "Mistake? Send the example back", "Not only “it is wrong”", 1, "तीसरी", "“Your app says 5.<br>4 are enough:<br>here is the list.”", "वही", "वापस")}</section>""")

# 12 ---- cinematic
S.append(f"""<section class="scene" data-scene="demo">{V2CSS}{prog(None, (1, 2, 3, 4))}{ch("THE WHOLE ROAD", "One trip, three apps")}
<div class="cine" data-live="lcine" style="background:#58b4f0">{land()}<div class="st3"><div class="w3">{WORLD}</div></div>{SHADE}<div class="capt" style="z-index:32"><b>01</b><span></span></div></div></section>""")

# 13 ---- repo
S.append(f"""<section class="scene" data-scene="repo">{prog(None, (1, 2, 3, 4))}{ch("THE CODE", "Check it yourself")}
<div class="gh" style="left:70px;top:250px;width:1060px;height:440px" {g(0, fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} projects / <b>ai-faceoff</b></div>{"".join(f'<div class="row" style="font-size:28px;padding:17px 28px" {g(0, w=w) if w else ""}><span>📄 {a}</span><span>{b}</span></div>' for a, b, w in (("PROMPT.md", "word for word", "प्रॉम्प्ट"), ("answers/", "the three apps, unchanged", "तीनों"), ("tests/LIST.md", "what each test wants", "टेस्ट"), ("faceoff.py", "the twelve tests", None), ("how_often.py", "2,000 random trips", None)))}</div>
<div data-live="lapps">{phone("B", 1210, 235, 300, 455, 1240, g(0, .3, fx="pop"))}{phone("A", 1540, 235, 300, 455, 0, g(0, .45, fx="pop"))}</div>
{term(70, 715, 1780, 310, "Terminal · the first two lines only once · Python 3.10 or newer", [tl(PS + "pip install -r requirements.txt", g(1, .1)), tl(PS + "playwright install chromium", g(1, .3)), tl(PS + "python faceoff.py", typed(1, w="कमांड", n=20)), tl("<span style=color:#58c17c;white-space:pre> 2 Share 100 by three        ChatGPT ok    Gemini ok    Claude ok</span>", g(1, w="बारह")), tl("<span style=color:#ffd43b;white-space:pre> 4 Fewest possible payments  ChatGPT FAIL  Gemini FAIL  Claude ok</span>", g(1, w="बारह", d=.4))], g(1, .05, fx="pop"), 27)}</section>""")

# 14 + 15 ---- challenge, outro
S.append(f"""<section class="scene" data-scene="challenge">{prog(None, (1, 2, 3, 4))}{ch("YOUR TURN", "Test your favourite AI")}
{card(70, 250, 1140, 330, f'<p style="margin:0;font:800 34px Inter;color:#9fb3cf">1</p><h3 style="font-size:54px;margin-top:10px">Give it the same prompt</h3><p style="font-size:42px;margin-top:22px;color:#eef3fb" {g(0, w="ट्रिप", fx="pop")}>then type in our trip</p>', g(0, w="प्रॉम्प्ट", fx="pop"), "padding:44px 54px")}
{card(70, 620, 1140, 330, f'<p style="margin:0;font:800 34px Inter;color:#9fb3cf">2</p><h3 style="font-size:54px;margin-top:10px">5 payments, or 4?</h3><p style="font-size:42px;margin-top:22px;color:#eef3fb" {g(1, w="अंदाज़ा", fx="pop")}>💬 And was your guess about A, B, C right?</p>', g(1, w="पाँच", fx="pop"), "padding:44px 54px")}
<div style="position:absolute;left:1260px;top:250px;width:590px;height:700px;border-radius:20px;overflow:hidden;background:linear-gradient(#58b4f0,#a9dcfb 55%,#6fbf73 55%)"><div style="position:absolute;left:0;right:0;top:470px;height:60px;background:#4a5468;border-top:6px solid #f2efe6"></div>{"".join(f'<div style="position:absolute;left:{90 + i * 200}px;top:476px">{gate(i + 1, .5)}</div>' for i in range(3))}{live(300, 510, "ljeep", jeep("C", .9))}</div></section>""")
S.append(f"""<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:280px;width:1660px;font-size:80px" {g(0, w="सुंदर")}>“A beautiful answer? Ask it one question</div><div class="quote" style="left:130px;top:430px;width:1660px;color:#ffd43b;font-size:80px" {g(0, w="जवाब आप")}>to which you know the answer.”</div>
{card(130, 770, 1000, 150, '<p style="margin:0">Ideas for later</p><h3>A WhatsApp bot for the shop</h3>', g(1, .1, fx="pop"), "padding:22px 30px")}<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div></section>""")

JS = "(function(){" + HILLJS + r"""
const cl=(x)=>Math.max(0,Math.min(1,x)),eo=(x)=>1-Math.pow(1-cl(x),3),io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},sm=(a,b,x)=>cl((x-a)/(b-a));
const back=(x)=>{x=cl(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const cam=(K,t)=>{let c=K[0][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];c={};for(const k in A)c[k]=A[k]+(B[k]-A[k])*u;}if(t>=K[K.length-1][0])c=K[K.length-1][1];return c;};
const place=(w,c,t)=>{const q=Math.sin(t*.7)*.5;w.style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+q*.3}deg) rotateY(${c.yaw+q}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;};
const cap=(e,list,at,t,on)=>{let i=0;at.forEach((x,k)=>{if(t>=x)i=k});e.querySelector('b').textContent='0'+(i+1);e.querySelector('span').textContent=list[i];const q=t-at[i];e.style.opacity=on*cl(q/.35);e.style.transform=`translateX(${(1-eo(q/.5))*-30}px)`;};
const V=(x,y,z,d,yaw,pitch)=>({x,y,z,d,yaw,pitch}),LN=JSON.parse('__LN__');
const path=(K,t)=>{let i=0;while(i<K.length-2&&t>K[i+1][0])i++;const [a,x]=K[i],[b,y]=K[i+1],u=cl((t-a)/(b-a));return x+(y-x)*u;};
function road(el,t,K,cx){hills(el,cx,t);
 el.querySelectorAll('.jp').forEach(j=>{const w=j.dataset.car,x=path(K[w],t);j.style.transform=`translate3d(${x}px,${LN[w][1]-18}px,${LN[w][0]}px)`;jeepLife(j,t,x);});
 el.querySelectorAll('.gt').forEach(e=>{const x=path(K[e.dataset.car],t),u=sm(-330,-190,x-+e.dataset.x)*(1-sm(330,480,x-+e.dataset.x));e.querySelector('.bar').setAttribute('transform',`rotate(${-78*u} 58 -96)`);});}
window.LIVE.ljeep=function(el,t){jeepLife(el,t,t*420);};
const pop=(x,on,off,t)=>{const v=back(sm(on,on+.45,t));x.style.opacity=sm(on,on+.15,t)*(1-sm(off,off+.25,t));x.style.transform=`translateY(${(1-v)*70}px)`;};
const scroll=(p,y)=>{const s=p.querySelector('.shotp'),k=+s.dataset.k;s.style.top=-y*k+'px';};
window.LIVE.lapps=function(el,t,s){const st=s.steps,L=s.lens,q=(x)=>el.querySelector(x);if(!q('.apA'))return;const go=(a,b,y)=>io(cl((t-a)/(b-a)))*y;
 scroll(q('.apA'),go(st[2]+.2,st[2]+2.4,560));scroll(q('.apB'),go(st[1]+.3,st[1]+L[1]*.45,1390));scroll(q('.apC'),go(st[2]+.4,st[2]+L[2]*.42,1230)+go(st[2]+L[2]*.45,st[2]+L[2]*.62,390));};
window.LIVE.ltap=function(el,t,s){const st=s.steps,L=s.lens,d=el.querySelector('.dot'),a=st[0]+L[0]*.3,P=[[a,150,150,0],[a+1.2,325,150,0],[a+2.4,150,290,230],[a+3.6,180,250,330],[st[1]+.4,180,470,330],[st[1]+2,300,300,1700],[st[1]+4,190,300,1700],[s.dur,190,320,1300]];
 let i=0;while(i<P.length-2&&t>P[i+1][0])i++;const A=P[i],B=P[i+1],u=io(cl((t-A[0])/(B[0]-A[0])));d.style.left=A[1]+(B[1]-A[1])*u+'px';d.style.top=A[2]+(B[2]-A[2])*u+'px';const near=Math.min(...P.map(p=>Math.abs(t-p[0])));d.style.transform=`scale(${near<.25?.7+near:1})`;scroll(el.querySelector('.tp'),A[3]+(B[3]-A[3])*u);};
window.LIVE.lhook=function(el,t,s){
 const st=s.steps,L=s.lens,q=(x)=>el.querySelector(x),a=st[0],b=st[1],c=st[2];
 const K={A:[[0,1250],[a+L[0]*.62,2080],[b,2090],[c,3150],[s.dur+1,4500]],B:[[0,1150],[a+L[0]*.75,2520],[b,2700],[c,3700],[s.dur+1,5300]],C:[[0,1050],[a+L[0]*.62,1990],[b,2000],[c,3050],[s.dur+1,4400]]};
 const cx=path([[0,1300],[a+L[0]*.6,2250],[b,2400],[c,3350],[s.dur+1,4900]],t);road(el,t,K,cx);
 place(q('.w3'),cam([[0,V(1250,60,0,-60,-24,-7)],[a+L[0]*.6,V(2250,40,0,160,-6,-9)],[b,V(2400,40,0,330,4,-10)],[b+L[1]*.6,V(3000,20,0,420,10,-12)],[c,V(3350,20,0,560,0,-13)],[s.dur+1,V(4900,20,0,620,0,-13)]],t),t);
 pop(q('.nm'),b+.1,c-.2,t);el.querySelectorAll('.nn').forEach((x,i)=>{const v=back(sm(b+L[1]*[0,.1,.24][i],b+L[1]*[0,.1,.24][i]+.4,t));x.style.transform=`scale(${v})`;});
 el.querySelectorAll('.pp').forEach((x,i)=>{pop(x,c+L[2]*[.2,.26,.32][i],s.dur+5,t);scroll(x,io(cl((t-c-L[2]*.4)/5))*[520,700,620][i]);});
 cap(q('.hcap'),['One question, two misses','Same app, one try each','Guess: who built which?'],[.3,b,c+.1],t,1-sm(c+L[2]*.72,c+L[2]*.76,t));
 el.querySelectorAll('.hchips .chip').forEach((x,i)=>{const at=c+L[2]*[.76,.82,.9][i],v=back(sm(at,at+.4,t));x.style.opacity=sm(at,at+.2,t);x.style.transform=`translateY(${(1-v)*40}px)`;});
};
window.LIVE.lcine=function(el,t,s){
 const st=s.steps,q=(x)=>el.querySelector(x),on=sm(.05,.7,t),[a,b,c,d,e]=st;el.style.opacity=on;
 const K={A:[[0,-300],[b,900],[c,1700],[d,2100],[e,4500],[s.dur+.6,5000]],B:[[0,-120],[b,1080],[c,1850],[d,2150],[e,4700],[s.dur+.6,5250]],C:[[0,-420],[b,800],[c,1600],[d,2050],[e,4350],[s.dur+.6,4850]]};
 const cx=path([[0,-200],[b,1000],[c,1750],[d,2200],[e,4500],[s.dur+.6,5050]],t);road(el,t,K,cx);
 place(q('.w3'),cam([[0,V(-150,90,250,-260,-30,-5)],[b-.2,V(900,40,0,120,-10,-8)],[b+.8,V(1250,60,100,-120,18,-6)],[c+.3,V(1800,10,0,520,4,-13)],[d+.2,V(2350,30,0,60,-22,-10)],[(d+e)/2,V(3300,10,0,460,0,-16)],[e+.3,V(4650,30,0,240,16,-9)],[s.dur+.6,V(5080,40,0,60,8,-6)]],t),t);
 cap(q('.capt'),['One prompt, three cars','100 ÷ 3: all three pass','11 tests together','4 tolls or 5 tolls','Everyone gets home'],[.3,b,c,d,e+.2],t,on);
};})();
"""
JS = JS.replace("__LN__", json.dumps(LANES))

for part_ in S:                                                            # every cue word must really be spoken in its line
    k = re.search(r'data-scene="(\w+)"', part_)[1]
    for t in re.findall(r"<[^>]*data-s=[^>]*>", part_):
        s, w = re.search(r'data-s="(\d+)"', t)[1], re.search(r'data-w="([^"]+)"', t)
        if k != "intro" and (int(s) >= len(SAY[k]) or (w and w[1] not in val(SAY[k][int(s)]))): raise SystemExit(f"{k} line {s}: '{w and w[1]}' is not spoken")
page = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}.brand{{z-index:40}}.ed .body,.term .body,.win,.card h3{{font-variant-ligatures:none;font-feature-settings:"calt" 0,"liga" 0}}.grid{{position:absolute;border-radius:14px;overflow:hidden;background:#10231c;box-shadow:0 24px 60px #0006;color:#eef7f1;font-family:Inter;font-weight:600}}.grid span{{min-width:0;overflow:hidden;display:flex;align-items:center;padding:0 16px;border-right:1px solid #2f5a47;border-top:1px solid #2f5a47;white-space:nowrap}}.grid .rn{{justify-content:center;padding:0;background:#214a36;color:#cfe8da;font-weight:700}}.bub.j{{background:#10253f}}.hcap,.capt{{background:#0b1a2dd9;border-radius:16px;padding:14px 24px!important}}.ed .body,.term .body{{font-family:JB,'Noto Sans Devanagari'}}</style></head><body><div class="bgfx"></div>
<div class="brand"><img src="../../assets/brand/logo_v2.png" style="height:56px">Python for <i>AI</i></div>
{"".join(S)}<script>{LIVEJS}{JS}</script></body></html>'''
(HERE / "templates" / "pfa_ai_faceoff.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S))
