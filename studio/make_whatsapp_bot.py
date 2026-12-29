#!/usr/bin/env python3
"""Builds templates/pfa_whatsapp_bot.html. World: the lobby of a small hotel. A guest is a message, the robot is the bot, the pigeonholes are the owner's answers, the bell calls a person, the seal is Meta's signature.
Every number on the screen comes from projects/whatsapp-desk (answers.md, bot.py, tests/real_run.json) and from Meta's price page, read on 29 December 2026."""
import html
import json
import re
import sys
from pathlib import Path

from lobby import LOBCSS, LOBJS, bell, counter, door, guest, holes, owner, robot, room, seal

HERE = Path(__file__).resolve().parent
PRO = HERE.parent / "projects/whatsapp-desk"

src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, ch, g, typed, icon = (NS[k] for k in ("CSS", "ch", "g", "typed", "icon"))
editor = lambda x, y, w, h, name, lines, size=27: NS["editor"](x, y, w, h, name, lines).replace('class="body"', f'class="body" style="font-size:{size}px;line-height:1.62"')
INTRO, V2CSS, LIVEJS, HOOK_CSS = (NS[k] for k in ("INTRO", "V2CSS", "LIVEJS", "HOOK_CSS"))
SPEC = json.loads((HERE / "specs/pfa_whatsapp_bot.json").read_text(encoding="utf-8"))
SAY = {s["id"]: s["say"] for s in SPEC["scenes"]}
val = lambda x: x if isinstance(x, str) else next(iter(x.values()))

sys.path.insert(0, str(PRO))
import bot as BOT  # noqa: E402

ANS = BOT.answers()
TITLES = [t for t, _ in ANS]
ROWS = json.loads((PRO / "tests/real_run.json").read_text(encoding="utf-8"))["rows"]
TORN = "The kurta I got yesterday is torn"
assert (len(ROWS), sum(r["ai"] == r["ours"] for r in ROWS), sum(r["ai"] not in (0, r["ours"]) for r in ROWS)) == (40, 37, 2)
assert ANS[next(r for r in ROWS if r["text"] == TORN)["ai"] - 1][0] == "Exchange" == TITLES[5] and (BOT.MONTH_CAP, BOT.PER_CHAT, TITLES[2]) == (900, 12, "Kurta price")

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
mono = lambda t: f'<span style="font-family:JB;font-variant-ligatures:none">{html.escape(t)}</span>'
live = lambda x, y, what, body, a="": f'<div style="position:absolute;left:{x}px;top:{y}px" {a}><div data-live="{what}">{body}</div></div>'
S = []


def prog(on=None, done=()):
    names = ["1 Meta's rules", "2 Your answers", "3 The test", "4 A person", "5 The door"]
    return '<div class="prog">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


at = lambda x, y, z, body, cls="", more="": f'<div class="h12 {cls}" {more} style="transform:translate3d({x}px,{y}px,{z}px)">{body}</div>'
put = lambda x, y, body, cls="", more="", a="": f'<div style="position:absolute;left:{x}px;top:{y}px" class="{cls}" {more} {a}>{body}</div>'
nook = lambda x, y, w, h, body, a, what="lidle": f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:20px;overflow:hidden;background:linear-gradient(#143349,#1d4a5e 74%,#c8b48d 74%)" {a}><div data-live="{what}" style="position:absolute;inset:0">{body}</div></div>'
A1 = ANS[0][1]
CLOCK = '<svg viewBox="-90 -90 180 180" width="180" height="180" style="position:absolute;left:-90px;top:-90px"><circle r="84" fill="#fdf8ea" stroke="#a87443" stroke-width="12"/><path d="M0 0L-24 -42" stroke="#22304a" stroke-width="10" stroke-linecap="round"/><path d="M0 0V-62" stroke="#22304a" stroke-width="7" stroke-linecap="round"/><circle r="8" fill="#22304a"/></svg>'
say3 = lambda cls, t, s="", b="": f'<div class="h12 {cls}"><div class="say3 {b}">{t}{f"<small>{s}</small>" if s else ""}</div></div>'
WORLD = f'''{room()}{at(-1650, 300, -745, door(1.15))}{at(-1360, -170, -735, seal(1.1))}{at(-620, -330, -745, CLOCK)}{at(330, -40, -742, holes(TITLES, .92))}{at(-330, 110, -330, robot(1.08))}{at(0, 96, -290, counter(1260, 204))}{at(470, 88, -282, bell(1.05))}
<div class="h12 own3">{owner(1.15)}</div><div class="h12 gb">{guest("teal", 1.12)}</div><div class="h12 ga">{guest("red", 1.12)}</div><div class="h12 cdf"><div style="position:absolute;left:-60px;top:-42px;width:120px;height:84px;border-radius:12px;background:#fdf8ea;border:7px solid #ffd43b;font:900 54px/70px Inter;text-align:center;color:#10253f;box-sizing:border-box">1</div></div>'''

# 1 ---- cold open
S.append(f"""<section class="scene" data-scene="hook">{LOBCSS}{V2CSS}{HOOK_CSS}
<div class="hk" data-live="lhook" style="background:#0f2a3d"><div class="st3"><div class="w3">{WORLD}{say3("b1", "Open on Sunday?", "11 pm")}{say3("b2", "Yes, every day, 10 to 8", "the owner's own words", "b")}{say3("b3", "My kurta is torn!")}{say3("b4", "A person will answer you", "", "b")}</div></div><div class="ngt" style="position:absolute;inset:0;background:#040a1c;opacity:0;mix-blend-mode:multiply"></div>
<div class="hcap"><b>01</b><span></span></div>
<div class="hchips"><div class="chip y"><span class="ic">🐍</span>Python</div><div class="chip"><span class="ic">✅</span>Official API</div><div class="chip y"><span class="ic">🤖</span>Free AI</div></div></div></section>""")
S.append(INTRO)

# 2 ---- two doors
S.append(f"""<section class="scene" data-scene="doors">{ch("FIRST DECISION", "Two doors to WhatsApp")}
{nook(70, 250, 860, 560, put(270, 545, door(.8, "QR CODE TOOLS", False)) + put(600, 548, guest("orange", 1.0)), g(0, w="क्यू-आर", fx="pop"))}{nook(990, 250, 860, 560, put(290, 545, door(.8)) + put(470, 200, seal(.95)) + put(660, 548, guest("green", 1.0)), g(2, .1, fx="pop"))}
{tag(110, 850, "Drives your normal WhatsApp from behind", g(0, w="पीछे से", fx="pop"), "", 34)}{tag(110, 940, "⛔ Against the rules. The number can be banned", g(1, w="बंद हो", fx="pop"), "", 34)}
{tag(1030, 850, "WhatsApp Cloud API, made by Meta", g(2, w="क्लाउड", fx="pop"), "b", 34)}{tag(1030, 940, "✅ We take this door", g(2, w="दरवाज़े", fx="pop"), "b", 34)}
<div style="position:absolute;left:170px;top:440px;transform:rotate(-9deg);background:#ef4444;color:#fff;font:900 66px Inter;border-radius:18px;padding:16px 40px" {g(1, w="नंबर बंद", fx="pop")}>NUMBER BANNED</div></section>""")

# 3 ---- price
row = lambda y, ic, t, s, p, c, a: f'<div style="position:absolute;left:70px;top:{y}px;width:1780px;height:150px;border-radius:20px;background:#192c4b;display:flex;align-items:center;gap:36px;padding:0 50px;box-sizing:border-box" {a}><span style="font-size:70px">{ic}</span><b style="font:900 62px Inter Display,Inter;color:{c};white-space:nowrap;width:270px">{p}</b><div style="flex:1"><div style="font:800 42px Inter">{t}</div><div style="font:500 32px Inter;color:#b9c9de;margin-top:6px">{s}</div></div></div>'
S.append(f"""<section class="scene" data-scene="price">{prog(1)}{ch("RULE BOOK", "What does Meta charge in India?")}
{row(250, "💬", "A customer writes to you", "any time", "free", GRN, g(0, .1, fx="pop"))}
<div style="position:absolute;left:1160px;top:276px;transform:rotate(-4deg);background:#ef4444;color:#fff;font:900 44px Inter;border-radius:14px;padding:14px 30px" {g(0, w="अक्टूबर", fx="pop", until=1)}>Changed: October 2026</div>
{row(420, "↩️", "Your first 1,000 replies in a month", "for each number, within 24 hours", "free", GRN, g(1, w="एक हज़ार", fx="pop"))}
{row(590, "↩️", "Every reply after that", "by the bot or by a person", "₹0.115", YEL, g(1, w="उसके बाद", fx="pop"))}
{row(760, "📣", "A template with advertising", "only with permission, not in this project", "₹0.8631", RED, g(2, w="विज्ञापन", fx="pop"))}
{tag(70, 940, "Before tax. Checked on 29 December 2026", g(2, w="उनतीस", fx="pop"), "b", 34)}{tag(830, 940, "Look at Meta's price page before you start", g(2, w="पेज", fx="pop"), "", 34)}</section>""")

# 4 ---- three rules
hg = '<svg viewBox="-70 -100 140 200" width="196" height="280"><path d="M-60 -92H60M-60 92H60" stroke="#e8b93a" stroke-width="16" stroke-linecap="round"/><path d="M-46 -84Q-46 -30 -8 0Q-46 30 -46 84H46Q46 30 8 0Q46 -30 46 -84z" fill="#dff1ff" opacity=".35"/><path d="M-36 -44Q-26 -18 -4 0H4Q26 -18 36 -44zM-42 80Q-34 44 0 40Q34 44 42 80z" fill="#ffd43b"/><path d="M0 0V46" stroke="#ffd43b" stroke-width="6"/></svg>'
S.append(f"""<section class="scene" data-scene="rules">{prog(1)}{ch("RULE BOOK", "Three rules of Meta")}
{card(70, 250, 565, 700, f'<div style="height:290px">{hg}</div><h3 style="font-size:62px;margin-top:24px;color:{YEL}">24 hours</h3><p style="font-size:35px;line-height:1.45;margin-top:18px;color:#dbe6f5">Free text only within 24 hours after the last message of the customer.</p><p style="font-size:32px;margin-top:22px;color:#9fb3cf" {g(0, w="खुलकर", fx="pop")}>Later: an approved template</p>', g(0, w="पहला", fx="pop"), "padding:44px 46px")}
{card(677, 250, 565, 700, f'<div style="position:relative;height:290px"><div style="position:absolute;left:120px;top:290px">{owner(.84)}</div></div><h3 style="font-size:62px;margin-top:24px;color:{GRN}">A person</h3><p style="font-size:35px;line-height:1.45;margin-top:18px;color:#dbe6f5">Every customer can reach a human.</p><p style="font:700 32px JB;margin-top:22px;color:#ffd43b" {g(1, w="रास्ता", fx="pop")}>Write PERSON</p>', g(1, .1, fx="pop"), "padding:44px 46px")}
{card(1284, 250, 566, 700, f'<div style="position:relative;height:290px"><div style="position:absolute;left:130px;top:290px">{robot(.72)}</div></div><h3 style="font-size:62px;margin-top:24px;color:#7ee7ff">Only your shop</h3><p style="font-size:35px;line-height:1.45;margin-top:18px;color:#dbe6f5">No bot that chats about everything.</p><p style="font-size:32px;margin-top:22px;color:{RED}" {g(2, w="मना", fx="pop")}>General AI assistants: not allowed</p>', g(2, .1, fx="pop"), "padding:44px 46px")}</section>""")

# 5 ---- the owner writes, the AI picks
S.append(f"""<section class="scene" data-scene="answers">{prog(2, (1,))}{ch("STEP 2", "The owner writes. The AI only picks")}
{editor(70, 250, 900, 470, "answers.md", [("## Opening hours", g(0, w="मालिक")), (html.escape(A1[:A1.rindex(" ", 0, 44)]), g(0, w="मालिक", d=.3)), (html.escape(A1[A1.rindex(" ", 0, 44):].strip()), g(0, w="मालिक", d=.3)), ("", ""), ("## Kurta price", g(0, w="सादी")), ("Cotton kurta: 490 rupees each.", g(0, w="सादी", d=.3)), ("For 5 or more: 450 rupees each.", g(0, w="सादी", d=.3))], 32)}
<div class="ph" style="left:1040px;top:250px;width:810px;height:770px" {g(1, .1, fx="pop")}><div class="top">Demo Kapda Ghar</div><div class="m c" style="top:130px" {g(1, w="संडे", fx="pop")}>Sunday ko khula hai?</div><div class="m o" style="top:240px;width:600px" {g(1, w="हूबहू", fx="pop")}>{html.escape(A1)}<br><br><span style="color:#51617a">{html.escape(BOT.HELLO)}</span></div></div>
{card(70, 760, 430, 260, f'<p style="margin:0;font:600 32px Inter;color:#9fb3cf">The AI says only</p><div style="font:900 130px/1 JB;color:{YEL};margin-top:14px">1</div>', g(1, w="एक नंबर", fx="pop"), "padding:36px 44px")}{card(540, 760, 430, 260, f'<p style="margin:0;font:600 32px Inter;color:#9fb3cf">No answer fits</p><div style="font:900 130px/1 JB;color:{RED};margin-top:14px">0 <span style="font-size:80px">🔔</span></div>', g(2, w="ज़ीरो", fx="pop"), "padding:36px 44px")}
{tag(1090, 940, "The price is always the owner's price", g(2, w="दाम", fx="pop"), "b", 34)}</section>""")

# 6 ---- the test
okc = sum(r["ai"] == r["ours"] for r in ROWS)
def dot(i, r):
    s, w, d, c, m = (1, "सैंतीस", round(i * .03, 2), GRN, "✓") if r["ai"] == r["ours"] else (2, "दो ग़लत", 0, RED, "✗") if r["ai"] else (1, "बिना", 0, YEL, "🔔")
    box = "border-radius:16px;display:flex;align-items:center;justify-content:center"
    return f'<i style="width:72px;height:72px;{box};font:900 38px Inter;font-style:normal;color:#10253f;background:#2b426a;position:relative"><b style="position:absolute;inset:0;{box};background:{c}" {g(s, d, w=w, fx="pop")}>{m}</b></i>'


dots = "".join(dot(i, r) for i, r in enumerate(ROWS))
S.append(f"""<section class="scene" data-scene="test">{prog(3, (1, 2))}{ch("STEP 3", "40 messages. The answers written down first")}
<div style="position:absolute;left:70px;top:260px;width:900px;display:grid;grid-template-columns:repeat(10,72px);gap:18px" {g(0, w="चालीस", fx="pop")}>{dots}</div>
{card(1020, 250, 400, 350, f'<div style="font:900 150px/1 Inter Display,Inter;color:{GRN}">{okc}</div><p style="font-size:38px;margin-top:20px">right, of 40</p><p style="font-size:32px;margin-top:8px;color:#9fb3cf" {g(1, w="छह", fx="pop")}>about 6 s each</p>', g(1, w="सैंतीस", fx="pop"), "padding:44px 46px")}{card(1450, 250, 400, 350, f'<div style="font:900 150px/1 Inter Display,Inter;color:{RED}">2</div><p style="font-size:38px;margin-top:20px">wrong answers</p><p style="font-size:32px;margin-top:8px;color:{YEL}">1 needless 🔔</p>', g(2, .1, fx="pop"), "padding:44px 46px")}
<div class="bub" style="left:110px;top:680px" {g(0, w="हिंदी", fx="pop", until=2)}>“Sunday ko khula hai?”<small>Hindi in English letters, and English</small></div>{tag(1020, 720, "📝 Right answer: 1", g(0, w="नोट", fx="pop", until=2), "b", 46)}
<div class="ph" style="left:70px;top:650px;width:1780px;height:370px" {g(2, w="ग्राहक", fx="pop")}><div class="m c" style="top:44px;font-size:42px">{html.escape(TORN)}</div><div class="m o" style="top:158px;font-size:42px;right:auto;left:330px;width:760px;background:#ffd9d6" {g(2, w="एक्सचेंज", fx="pop")}>{html.escape(ANS[5][1])}</div><div style="position:absolute;left:44px;bottom:36px;font-size:90px" {g(2, w="भेज दिए", fx="pop")}>😠</div></div></section>""")

# 7 ---- the word rule
flow = lambda x, t, s, c, a: f'<div style="position:absolute;left:{x}px;top:270px;width:500px;height:230px;border-radius:22px;background:#192c4b;box-shadow:inset 0 0 0 4px {c};padding:44px 40px;box-sizing:border-box" {a}><div style="font:800 46px Inter;color:{c}">{t}</div><div style="font:500 34px Inter;margin-top:16px;color:#dbe6f5">{s}</div></div>'
S.append(f"""<section class="scene" data-scene="trouble">{prog(3, (1, 2))}{ch("THE REPAIR", "Trouble? No machine, please")}
{flow(70, "1 · Trouble word?", "plain Python, no AI", RED, g(0, w="सादा नियम", fx="pop"))}{arrow(600, 350, g(0, w="सादा नियम", fx="pop", d=.4), 80)}{flow(710, "2 · The AI picks", "only if there is none", "#7ee7ff", g(0, w="सादा नियम", fx="pop", d=.6))}{arrow(1240, 350, g(0, w="सादा नियम", fx="pop", d=.8), 80)}{flow(1350, "3 · The answer", "in the owner's words", GRN, g(0, w="सादा नियम", fx="pop", d=1))}
{nook(70, 550, 1160, 470, put(250, 430, guest("purple", 1.15)) + put(880, 440, robot(.95)), g(0, .1, fx="pop", until=1))}<div class="bub" style="left:400px;top:600px" {g(0, w="शिकायत", fx="pop", until=1)}>😠 “It is torn!”</div><div style="position:absolute;left:560px;top:780px;font:900 110px Inter;color:{RED}" {g(0, w="बुरा", fx="pop", until=1)}>✗</div>
<div style="position:absolute;inset:0" {g(1, .05, fx="pop")}>{editor(70, 550, 1160, 270, "bot.py", [('TROUBLE = ("torn", "broken", "damaged", "refund",', g(1, .1)), ('           "phata", "toota", "फटा", "टूटा", ...)', g(1, .1))], 36)}</div>
{nook(1280, 550, 570, 470, put(280, 400, bell(2.1)), g(1, w="सीधा इंसान", fx="pop"), "lbell")}
{card(70, 860, 1160, 160, two("Add your own words", "read the chats of the first weeks", f"font-size:46px;color:{YEL}", 36), g(1, w="अपने शब्द", fx="pop"), "padding:34px 50px")}</section>""")

# 8 ---- the desk
S.append(f"""<section class="scene" data-scene="person">{prog(4, (1, 2, 3))}{ch("STEP 4", "The bell rings on your desk")}
<div class="ui" style="left:70px;top:250px;width:620px;height:560px;padding:34px 40px;box-sizing:border-box" {g(0, fx="pop")}><div style="font:800 38px Inter;margin-bottom:20px">WhatsApp desk</div>{"".join(f'<div style="border:3px solid {b};border-radius:16px;padding:20px 26px;margin-bottom:18px;background:{k}"><div style="font:800 34px Inter">{ic} {n}</div><div style="font:500 29px Inter;color:#51617a;margin-top:6px;white-space:nowrap">{m}</div></div>' for ic, n, m, b, k in (("🔔", "Asha Sen", "The kurta I got yesterday is torn", "#ffd43b", "#fff8dc"), ("🤖", "Ravi Das", "UPI chalega?", "#dfe6ef", "#fff"), ("🤖", "Meera Pal", "XL size milega?", "#dfe6ef", "#fff")))}</div>
<div class="ph" style="left:740px;top:250px;width:1110px;height:560px" {g(0, w="मालिक", fx="pop")}><div class="m c" style="top:44px">The kurta I got yesterday is torn</div><div class="m o" style="top:140px;width:640px" {g(0, w="लिखा", fx="pop")}>{html.escape(BOT.CALLED)}</div><div class="m o" style="top:290px;width:640px;background:#ffe9a8" {g(0, w="चुप", fx="pop")}>🧑 I am sorry! Bring it tomorrow, I will change it.</div><div style="position:absolute;left:36px;bottom:34px;border-radius:14px;background:#0b7285;color:#fff;font:800 32px/70px Inter;padding:0 40px" {g(1, w="एक बटन", fx="pulse")}>Finished: the bot may answer again</div></div>
{card(70, 850, 620, 170, two("🤐 One voice at a time", "a person talks, the bot is quiet", f"font-size:42px;color:{YEL}", 33), g(0, w="चुप", fx="pop"), "padding:38px 44px")}{card(740, 850, 1110, 170, two("⛔ The customer writes STOP", "then nobody writes: not the bot, not you", f"font-size:42px;color:{RED}", 34), g(1, w="स्टॉप", fx="pop"), "padding:38px 50px")}</section>""")

# 9 ---- the signature
S.append(f"""<section class="scene" data-scene="seal">{prog(5, (1, 2, 3, 4))}{ch("STEP 5", "Who is knocking at the door?")}
{nook(70, 250, 860, 520, put(250, 505, door(.72)) + put(430, 180, seal(.9), a=g(0, w="सिग्नेचर", fx="pop")) + put(620, 508, guest("green", .95)), g(0, .1, fx="pop"))}{nook(990, 250, 860, 520, put(250, 505, door(.72, "CLOSED", False)) + put(620, 508, guest("purple", .95)) + put(620, 90, seal(.8, False)), g(1, w="अलग", fx="pop"))}
{card(990, 250, 860, 520, f'<div style="font-size:120px">🎭</div><h3 style="font-size:58px;margin-top:20px;color:{RED}">“I am Meta. Trust me!”</h3><p style="font-size:38px;margin-top:20px">Your server has an address on the internet.<br>Anybody can knock.</p>', g(0, w="नक़ली", fx="pop", until=1), "padding:60px 56px")}
<div style="position:absolute;inset:0" {g(1, .05, fx="pop")}>{editor(70, 810, 1780, 210, "bot.py", [('mine = "sha256=" + hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()', g(1, .1)), ("hmac.compare_digest(mine, header)", g(1, w="मिलाता"))], 35)}</div></section>""")

# 10 ---- save first
stp = lambda x, n, t, s, c, a: f'<div style="position:absolute;left:{x}px;top:260px;width:400px;height:330px;border-radius:22px;background:#192c4b;padding:40px 36px;box-sizing:border-box;box-shadow:inset 0 8px 0 {c}" {a}><div style="font:900 60px JB;color:{c}">{n}</div><div style="font:800 42px/1.2 Inter;margin-top:22px">{t}</div><div style="font:500 32px/1.35 Inter;color:#b9c9de;margin-top:12px">{s}</div></div>'
S.append(f"""<section class="scene" data-scene="twice">{prog(5, (1, 2, 3, 4))}{ch("STEP 5", "Save first. Think later")}
{stp(70, "1", "Save", "in shop.db", "#7ee7ff", g(1, w="सेव", fx="pop"))}{stp(530, "2", "Say 200", "Meta knows: received", GRN, g(1, w="मिल गया", fx="pop"))}{stp(990, "3", "Think", "the AI needs 6 seconds", YEL, g(1, w="सोचते", fx="pop"))}{stp(1450, "4", "Answer", "one time", "#ff9ec4", g(1, w="एक ही", fx="pop"))}
<div style="position:absolute;left:70px;top:270px;width:1100px" {g(0, w="तुरंत", fx="pop", until=1)}><div class="bub" style="left:0;top:0">Meta: “Did you get it?”<small>no quick answer: the same message comes again</small></div></div>
{term(70, 650, 1780, 370, "the same message three times", [tl("POST /webhook  wamid.1   200", g(1, w="दोबारा")), tl("POST /webhook  wamid.1   200", g(1, w="दोबारा", d=.3)), tl("POST /webhook  wamid.1   200", g(1, w="दोबारा", d=.6)), tl("answers sent: 1", g(1, w="एक ही"), "ok")], g(0, w="वही मैसेज", fx="pop"), 42)}</section>""")

# 11 ---- the brake
S.append(f"""<section class="scene" data-scene="limit">{prog(5, (1, 2, 3, 4))}{ch("SAFETY", "The bot has a brake")}
{card(70, 250, 1780, 340, f'<div style="display:flex;justify-content:space-between;font:800 44px Inter"><span>Replies this month</span><span style="color:{YEL}" {g(0, w="नौ सौ", fx="pop")}>stop at 900</span></div><div style="position:relative;height:84px;border-radius:42px;background:#0f1f38;margin-top:44px;overflow:hidden"><div data-live="lfill" style="position:absolute;left:0;top:0;bottom:0;width:0;background:linear-gradient(90deg,{GRN},{YEL})"></div></div><div style="position:relative;height:60px;font:700 34px JB;color:#b9c9de;margin-top:16px"><span style="position:absolute;left:0">0</span><span style="position:absolute;left:87.5%;color:{YEL}">900</span><span style="position:absolute;right:0">1,000</span></div>', g(0, .1, fx="pop"), "padding:48px 56px")}
{nook(70, 640, 1130, 380, put(230, 360, robot(.82)) + put(900, 360, robot(.82)), g(1, .1, fx="pop"))}{"".join(f'<div style="position:absolute;left:{420 + (i % 2) * 210}px;top:{690 + i * 62}px;border-radius:16px;background:{"#fff" if i % 2 else "#d9fdd3"};color:#10253f;font:800 32px Inter;padding:10px 26px" {g(1, w="बॉट निकला", fx="pop", d=round(i * .35, 2))}>{t}</div>' for i, t in enumerate(("Hello!", "Hello!", "Hello!", "Hello!")))}
{card(1240, 640, 610, 380, f'<div style="font:900 170px/1 Inter Display,Inter;color:{YEL}">12</div><p style="font-size:40px;line-height:1.35;margin-top:22px">bot answers in one chat<br>and one day. Then: 🔔</p>', g(1, w="बारह", fx="pop"), "padding:48px 54px")}</section>""")

# 12 ---- cinematic
S.append(f"""<section class="scene" data-scene="demo">{V2CSS}{prog(None, (1, 2, 3, 4, 5))}{ch("ONE EVENING", "In the lobby")}
<div class="cine" data-live="lcine" style="background:#0f2a3d"><div class="st3"><div class="w3">{WORLD}{say3("b1", "Kurta price?")}{say3("b2", "490 rupees each", "the owner's own words", "b")}{say3("b3", "I want my money back")}{say3("b4", "I am here. What happened?", "a person", "b")}</div></div><div class="capt" style="z-index:32"><b>01</b><span></span></div></div></section>""")

# 13 ---- practice
S.append(f"""<section class="scene" data-scene="practice">{prog(None, (1, 2, 3, 4, 5))}{ch("TRY IT", "No Meta account needed")}
{term(70, 250, 1160, 770, "projects/whatsapp-desk", [tl(PS + "ollama pull qwen3.5:4b", g(0, w="ओलामा")), tl(PS + "python practice.py", g(0, w="प्रैक्टिस")), tl("you&gt; Sunday ko khula hai?", g(0, w="ग्राहक")), tl("  bot&gt; We are open every day from 10 am ...", g(0, w="ग्राहक", d=.7), "ok"), tl("  (Opening hours)", g(0, w="ग्राहक", d=.7)), tl("you&gt; UPI chalega?", g(1, w="वही")), tl("  bot&gt; Cash, UPI and cards in the shop. ...", g(1, w="वही", d=.5), "ok"), tl("  (Payment)", g(1, w="वही", d=.5)), tl("you&gt; mera kurta phata hai", g(1, w="बाहर")), tl("  bot&gt; Thank you. A person from the shop ...", g(1, w="बाहर", d=.4), "ok"), tl("  (person)", g(1, w="बाहर", d=.4))], g(0, .1, fx="pop"), 36)}
{card(1280, 250, 570, 370, f'<div style="font:900 170px/1 Inter Display,Inter;color:{GRN}">₹0</div><p style="font-size:40px;margin-top:26px">to learn and to test</p>', g(1, w="ख़र्च", fx="pop"), "padding:56px 54px")}{card(1280, 660, 570, 360, two("🔒 Stays at home", "the AI runs on your computer, nothing is sent", f"font-size:46px;color:{YEL}", 38), g(1, w="बाहर", fx="pop"), "padding:70px 54px")}</section>""")

# 14 ---- connect
S.append(f"""<section class="scene" data-scene="connect">{prog(None, (1, 2, 3, 4, 5))}{ch("THE REAL THING", "Meta's test number")}
{card(70, 250, 860, 250, two("developers.facebook.com", "make an app: “Connect with customers through WhatsApp”", "font:800 46px JB", 36), g(0, w="डेवलपर", fx="pop"), "padding:52px 50px")}{card(990, 250, 860, 250, f'<div style="display:flex;align-items:center;gap:40px"><span style="font:900 130px/1 Inter Display,Inter;color:{YEL}">5</span><p style="font-size:40px;line-height:1.35;margin:0">numbers that you add<br>can get test messages</p></div>', g(0, w="पाँच", fx="pop"), "padding:56px 54px")}
{term(70, 540, 860, 330, "terminal", [tl("set WA_TOKEN=...", g(1, w="चार")), tl("set WA_PHONE_ID=...", g(1, w="चार", d=.2)), tl("set WA_APP_SECRET=...", g(1, w="चार", d=.4)), tl("set WA_VERIFY=...", g(1, w="चार", d=.6))], g(1, .1, fx="pop"), 38)}
{term(990, 540, 860, 330, "two more windows", [tl(PS + "uvicorn server:app --port 8000 --no-access-log", g(1, w="पता")), tl(PS + "cloudflared tunnel --url http://localhost:8000", g(1, w="पता", d=.5)), tl("https://....trycloudflare.com/webhook", g(1, w="एच-टी", d=.2), "ok")], g(1, w="फिर", fx="pop"), 26)}
{tag(70, 910, "Tested with messages in Meta's format", g(2, w="फ़ॉर्मैट", fx="pop"), "b", 34)}{tag(800, 910, "Not tested with a real business number", g(2, w="बिज़नेस", fx="pop"), "", 34)}{tag(70, 985, "A real shop: the computer is always on", g(2, w="चालू", fx="pop"), "b", 34)}</section>""")

# 15 ---- repo
S.append(f"""<section class="scene" data-scene="repo">{ch("FREE CODE", "Take it from GitHub")}
{term(70, 250, 1060, 400, "projects/whatsapp-desk", [tl(PS + "pip install -r requirements.txt", g(0, w="कोड")), tl(PS + "ollama pull qwen3.5:4b", g(0, w="कोड", d=.4)), tl(PS + "python practice.py", g(0, w="चालीस")), tl(PS + "pytest", g(0, w="टेस्ट"))], g(0, .1, fx="pop"), 38)}
{card(1180, 250, 670, 400, f'<div style="font:900 170px/1 Inter Display,Inter;color:{GRN}">70</div><p style="font-size:38px;margin-top:22px">tests, all green</p><p style="font-size:38px;margin-top:10px">on Linux and Windows</p>', g(0, w="टेस्ट", fx="pop"), "padding:52px 56px")}
{card(70, 700, 700, 290, two("🔔 A chat for a person", "WhatsApp desk (part 3)", f"font-size:46px;color:{YEL}", 38), g(1, w="इंसान", fx="pop"), "padding:80px 50px")}{arrow(805, 810, g(1, w="इंसान", fx="pop", d=.3), 170)}{card(1010, 700, 840, 290, two("⚪ A new enquiry", "Mini CRM (part 2), the same shop.db", f"font-size:46px;color:{GRN}", 38), g(1, w="मिनी", fx="pop"), "padding:80px 50px")}</section>""")

# 16 ---- challenge
S.append(f"""<section class="scene" data-scene="challenge">{ch("YOUR TURN", "Seven answers, twenty questions")}
{nook(70, 250, 1130, 600, put(565, 560, holes(["?"] * 7, .92)), g(0, w="सात", fx="pop"))}
{card(1250, 250, 600, 280, f'<div style="font:900 140px/1 Inter Display,Inter;color:{YEL}">20</div><p style="font-size:40px;margin-top:18px">questions to your bot</p>', g(0, w="बीस", fx="pop"), "padding:42px 54px")}{card(1250, 570, 600, 280, f'<div style="font:900 140px/1 Inter Display,Inter;color:{GRN}">? / 20</div><p style="font-size:40px;margin-top:18px">were right</p>', g(1, w="सही", fx="pop"), "padding:42px 54px")}
{tag(70, 890, "💬 And your funniest mistake?", g(1, w="मज़ेदार", fx="pop"), "b", 44)}</section>""")
S.append(f"""<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:270px;width:1660px;font-size:76px" {g(0, w="मशीन")}>“Let a machine talk only where</div><div class="quote" style="left:130px;top:410px;width:1660px;color:#ffd43b;font-size:76px" {g(0, w="ग़लती")}>its mistake hurts nobody.”</div>
{card(130, 770, 960, 150, '<p style="margin:0">Ideas for later</p><h3>A support desk for complaints</h3>', g(1, .1, fx="pop"), "padding:22px 30px")}<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div></section>""")

JS = "(function(){" + LOBJS + r"""
const cl=(x)=>Math.max(0,Math.min(1,x)),eo=(x)=>1-Math.pow(1-cl(x),3),io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},sm=(a,b,x)=>cl((x-a)/(b-a));
const back=(x)=>{x=cl(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const cam=(K,t)=>{let c=K[0][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];c={};for(const k in A)c[k]=A[k]+(B[k]-A[k])*u;}if(t>=K[K.length-1][0])c=K[K.length-1][1];return c;};
const place=(w,c,t)=>{const q=Math.sin(t*.7)*.5;w.style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+q*.3}deg) rotateY(${c.yaw+q}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;};
const cap=(e,list,at,t,on)=>{let i=0;at.forEach((x,k)=>{if(t>=x)i=k});e.querySelector('b').textContent='0'+(i+1);e.querySelector('span').textContent=list[i];const q=t-at[i];e.style.opacity=on*cl(q/.35);e.style.transform=`translateX(${(1-eo(q/.5))*-30}px)`;};
const V=(x,y,z,d,yaw,pitch)=>({x,y,z,d,yaw,pitch});
const way=(K,t)=>{let p=K[0].slice(1);for(let i=0;i<K.length-1;i++)if(t>=K[i][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0]));p=[1,2].map(k=>K[i][k]+(K[i+1][k]-K[i][k])*u);}return p;};
const walk=(e,K,t)=>{const p=way(K,t),q=way(K,t-.05),v=Math.min(1,Math.hypot(p[0]-q[0],p[1]-q[1])/12);e.style.transform=`translate3d(${p[0]}px,${300-Math.abs(Math.sin(t*9))*16*v}px,${p[1]}px) rotateZ(${Math.sin(t*9)*2.5*v}deg)`;};
const pin=(e,x,y,z,on,off,t)=>{const v=back(sm(on,on+.4,t));e.style.transform=`translate3d(${x}px,${y}px,${z}px)`;e.style.opacity=sm(on,on+.15,t)*(1-sm(off,off+.25,t));e.firstElementChild.style.transform=`translate(-50%,-100%) scale(${.7+.3*v})`;};
// A, B = the ways of the two guests, O = of the owner; p = [hole, light on, card starts, card lands]; r = [bell from, to]
function lobby(el,t,A,B,O,p,r){const q=(s)=>el.querySelector(s);walk(q('.ga'),A,t);walk(q('.gb'),B,t);walk(q('.own3'),O,t);
 hole(el,p[0],sm(p[1],p[1]+.3,t)*(1-sm(p[3]+.6,p[3]+1.2,t)));rob(el,t,sm(p[1]-.2,p[1]+.3,t)*(1-sm(p[2],p[2]+.4,t)));ringb(el,t,t>r[0]&&t<r[1]?1:0);
 const c=q('.cdf'),X=-138+(p[0]%4)*243-7,Y=p[0]<4?-272:-120,u=io(sm(p[2],p[3],t)),g=way(A,p[3]);c.style.opacity=sm(p[2]-.05,p[2]+.1,t)*(1-sm(p[3]+.1,p[3]+.4,t));c.firstElementChild.textContent=p[0]+1;c.style.transform=`translate3d(${X+(g[0]-X)*u}px,${Y+(20-Y)*u-Math.sin(u*Math.PI)*140}px,${-735+(g[1]+20+735)*u}px)`;}
window.LIVE.lidle=function(el,t){el.querySelectorAll('.rob').forEach((e,i)=>rob(e,t+i*1.3,i?0:.1));};
window.LIVE.lbell=function(el,t,s){const b=s.steps[1]+s.lens[1]*.35;ringb(el,t,t>b&&t<b+2?1:0);};
window.LIVE.lfill=function(el,t,s){const a=s.steps[0]+s.lens[0]*.25;el.style.width=90*io(sm(a,a+2.2,t))+'%';};
window.LIVE.lhook=function(el,t,s){
 const st=s.steps,L=s.lens,q=(x)=>el.querySelector(x),a=st[0],b=st[1],c=st[2],E=1e3;
 const p=[0,a+L[0]*.52,a+L[0]*.62,a+L[0]*.78],r=[b+L[1]*.76,b+L[1]*.98];
 const A=[[0,-760,-200],[a+1.1,-600,60],[b+.6,-600,60],[b+2.6,-1250,220]],B=[[0,-2300,-300],[b+.9,-2000,-300],[b+3.1,-580,70]],O=[[0,2300,-200],[r[0]+.4,2000,-200],[r[0]+2,700,-60]];
 lobby(el,t,A,B,O,p,r);q('.ngt').style.opacity=.34*(1-sm(c-.2,c+.8,t));
 pin(q('.b1'),-690,-95,70,a+L[0]*.3,b+.3,t);pin(q('.b2'),60,-60,30,p[3],b+.5,t);pin(q('.b3'),-680,-95,80,b+L[1]*.55,c+L[2]*.2,t);pin(q('.b4'),520,-110,-50,r[0]+1.6,c+L[2]*.3,t);
 place(q('.w3'),cam([[0,V(-620,-60,-200,420,-12,-4)],[a+L[0]*.45,V(-330,-70,-250,230,7,-3)],[p[3],V(-170,-90,-300,260,3,-3)],[b-.1,V(-220,-90,-200,330,-6,-3)],[b+1.3,V(120,-130,-500,-60,-8,-2)],[b+2.7,V(140,-120,-450,60,-4,-2)],[r[0]-.3,V(-330,-50,-200,260,8,-3)],[r[0]+.8,V(420,-40,-200,60,10,-3)],[c,V(360,-60,-200,280,6,-4)],[c+2.2,V(-60,-150,-300,980,-5,-7)],[s.dur+1,V(-120,-170,-300,1120,2,-7)]],t),t);
 cap(q('.hcap'),['11 pm: a question','The owner wrote it, the AI picks it','Not sure? The bell calls a person','The official way'],[.3,b+.1,b+L[1]*.6,c+.1],t,1-sm(c+L[2]*.5,c+L[2]*.54,t));
 el.querySelectorAll('.hchips .chip').forEach((x,i)=>{const at=c+L[2]*[.24,.36,.6][i],v=back(sm(at,at+.4,t));x.style.opacity=sm(at,at+.2,t);x.style.transform=`translateY(${(1-v)*40}px)`;});
};
window.LIVE.lcine=function(el,t,s){
 const st=s.steps,on=sm(.05,.7,t),q=(x)=>el.querySelector(x),a=st[1],b=st[2],c=st[3],d=st[4];el.style.opacity=on;
 const p=[2,a+1.2,b+.1,b+1.1],r=[c+.5,c+1.9];
 lobby(el,t,[[0,-1640,-640],[.5,-1640,-560],[a+.1,-600,60],[b+2,-600,60],[c+1.4,-1500,260]],[[0,-2500,-300],[b+1.2,-1900,-300],[c+.2,-580,70]],[[0,2300,-200],[c+1.1,1900,-200],[d+.4,560,30]],p,r);
 pin(q('.b1'),-690,-95,70,a+.3,b+1,t);pin(q('.b2'),60,-60,30,p[3],c-.1,t);pin(q('.b3'),-680,-95,80,c+.1,d+.6,t);pin(q('.b4'),540,-95,40,d+.6,1e3,t);
 place(q('.w3'),cam([[0,V(-1500,-120,-640,420,16,-3)],[a-.5,V(-900,-90,-400,420,-6,-4)],[a+.7,V(-420,-70,-200,260,-10,-4)],[a+1.7,V(60,-130,-600,60,6,-2)],[b+.4,V(-160,-90,-200,300,9,-4)],[c,V(-330,-60,-200,330,-3,-4)],[c+.9,V(200,-30,-280,120,-10,-3)],[d-.1,V(250,-30,-260,240,-4,-3)],[d+1.4,V(60,-70,-100,560,8,-5)],[s.dur+.5,V(20,-90,-100,760,3,-6)]],t),t);
 cap(q('.capt'),['The official door','A question, a number','The answer of the owner','A hard one: the bell','A person takes over'],[.3,a,b,c,d+.2],t,on);
};})();
"""

for part_ in S:                                                            # every cue word must really be spoken in its line
    k = re.search(r'data-scene="(\w+)"', part_)[1]
    for t in re.findall(r"<[^>]*data-s=[^>]*>", part_):
        s, w = re.search(r'data-s="(\d+)"', t)[1], re.search(r'data-w="([^"]+)"', t)
        if k != "intro" and (int(s) >= len(SAY[k]) or (w and w[1] not in val(SAY[k][int(s)]))): raise SystemExit(f"{k} line {s}: '{w and w[1]}' is not spoken")
page = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}.brand{{z-index:40}}.ed .body,.term .body,.win,.card h3{{font-variant-ligatures:none;font-feature-settings:"calt" 0,"liga" 0}}.grid{{position:absolute;border-radius:14px;overflow:hidden;background:#10231c;box-shadow:0 24px 60px #0006;color:#eef7f1;font-family:Inter;font-weight:600}}.grid span{{min-width:0;overflow:hidden;display:flex;align-items:center;padding:0 16px;border-right:1px solid #2f5a47;border-top:1px solid #2f5a47;white-space:nowrap}}.grid .rn{{justify-content:center;padding:0;background:#214a36;color:#cfe8da;font-weight:700}}.bub.j{{background:#10253f}}.hcap,.capt{{background:#0b1a2dd9;border-radius:16px;padding:14px 24px!important}}.ed .body,.term .body{{font-family:JB,'Noto Sans Devanagari'}}</style></head><body><div class="bgfx"></div>
<div class="brand"><img src="../../assets/brand/logo_v2.png" style="height:56px">Python for <i>AI</i></div>
{"".join(S)}<script>{LIVEJS}{JS}</script></body></html>'''
(HERE / "templates" / "pfa_whatsapp_bot.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S))
