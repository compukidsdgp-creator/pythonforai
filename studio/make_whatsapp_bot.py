#!/usr/bin/env python3
"""Builds templates/pfa_whatsapp_bot.html. World: the lobby of a small hotel. A guest is a message, the robot is the bot, the pigeonholes are the owner's answers, the bell calls a person, the seal is Meta's signature.
Every number on the screen comes from projects/whatsapp-desk (answers.md, bot.py, tests/real_run.json) and from Meta's price page, read on 29 December 2026."""
import html
import json
import re
import sys
from pathlib import Path

from lobby import LOBCSS, LOBJS, bell, counter, door, guest, holes, owner, robot, room, seal

from screens import SCRCSS, SCRJS, Player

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
    names = ["1 Your answers", "2 The test", "3 A person", "4 Meta's rules", "5 The door"]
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
import textwrap

P = Player("pfa_whatsapp_bot", {k: [val(x) for x in v] for k, v in SAY.items()})
LOG = P.log
PL = LOG["places"]
mid = lambda k: [PL[k][0] + PL[k][2] / 2, PL[k][1] + PL[k][3] / 2]
FULL = [0, 0, 1280]
W_ = dict(x=70, y=235, w=1170, h=700)
side = lambda y, h, t, p, a, c=YEL: card(1290, y, 560, h, f'<h3 style="font-size:44px;line-height:1.2;color:{c}">{t}</h3><p style="font-size:32px;line-height:1.3;margin-top:12px">{p}</p>', a, "padding:28px 38px")
assert [a[-1].strip() if "Practice goes on" not in a[-1] else a[-2].strip() for _, a in LOG["practice"]] == ["(hello)", "(Opening hours)", "(Payment)", "(Kurta price)", "(person)"]
assert LOG["wrong_signature"] == 403 and LOG["codes"] == [200] * 3 and LOG["answers_for_three_copies"] == 1 and LOG["quiet"]
Q = {q: [x for x in a if x.startswith("  bot>") or x.startswith("  (")] for q, a in LOG["practice"] + LOG["coaching"]}


def chat(q, s, w, d2=1.0, wide=200):
    """One question and the bot's real answer from the recording."""
    out = [tl("you&gt; " + html.escape(q), g(s, w=w, fx="pop"))]
    for i, x in enumerate(a for a in Q[q] if "automatic answer" not in a):
        out += [tl(("       " if k else "") + html.escape(y), g(s, d2 + .3 * i, w=w), "ok" if "bot>" in x else "") for k, y in enumerate(textwrap.wrap(x, wide) if len(x) > wide else [x])]
    return out


# ---- see it work
S.append(f"""<section class="scene" data-scene="live">{SCRCSS}{ch("THE REAL PROGRAM", "See it work")}
{term(70, 235, 1780, 600, "python practice.py · you are the customer", chat("Sunday ko khula hai?", 0, "संडे", 2.2) + chat("UPI chalega?", 1, "यूपीआई", .9) + chat("mera kurta phata hua nikla", 1, "मेरा कुर्ता", 1.6), g(0, .05, fx="pop"), 34)}
{tag(1210, 880, "🏪 An invented shop. You are the customer", g(0, w="काल्पनिक", fx="pop", until=1), "", 30)}{tag(70, 880, "✍️ The owner’s own words", g(0, w="अपने शब्दों", fx="pop", until=1), "b", 44)}{tag(70, 880, "🔔 This one goes to a person", g(1, w="इंसान", fx="pop", until=2), "", 44)}
{P.show("live", 330, 225, 1260, 790, [(2, None, 0, "desk_two", FULL, None), (2, "घंटी", .1, "desk_bell", FULL, None), (2, "आशा", 0, "desk_bell", [60, 380, 620], None), (2, "पर बॉट", 0, "desk_bell", [40, 60, 900], None), (2, "वो भी", -1.2, "desk_bell", FULL, None)], g(2, .05, fx="pop"), title="the desk of the shop · invented customers")}
{tag(700, 955, "How does it know when to be quiet?", g(2, w="ख़ुद जवाब", fx="pop"), "", 40)}</section>""")

# ---- the four steps
why = lambda i, s, t, p, bad, w, w2, c: card(70 + i * 455, 250, 415, 640, f'<div style="width:86px;height:86px;border-radius:50%;background:{c};color:#10253f;font:900 50px/86px Inter;text-align:center">{i + 1}</div><h3 style="font-size:50px;line-height:1.15;margin-top:26px">{t}</h3><p style="font-size:35px;line-height:1.35;margin-top:16px;color:#dbe6f5">{p}</p><div style="position:absolute;left:30px;right:30px;bottom:34px;border-radius:14px;background:#3a1a26;color:#ffb3ad;font:600 30px/1.35 Inter;padding:22px 24px" {g(s, w=w2, fx="pop")}><b>Without it:</b> {bad}</div>', g(s, w=w, fx="pop"), "padding:40px 34px")
S.append(f"""<section class="scene" data-scene="way">{ch("THE WORKFLOW", "Four steps, and why in this order")}
{why(0, 0, "Save", "first of all", "the computer stops, and the message is lost", "सेव", "खोएगा", "#7ee7ff")}{why(1, 1, "Trouble word?", "before the AI", "an upset customer talks to a machine", "शिकायत", "नाराज़", RED)}{why(2, 2, "The AI picks", "only a number, never a text", "it could invent a price", "तीसरा", "नंबर", YEL)}{why(3, 2, "A person", "when there is any doubt", "a fast wrong answer", "चौथा", "ग़लत जवाब", GRN)}
{tag(70, 935, "This is the order inside bot.py", g(2, w="देर", fx="pop"), "b", 38)}</section>""")

# ---- install
cmd = lambda x, y, w, n, c, t, a, size=36: f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px" {a}><div style="position:absolute;left:-14px;top:-22px;width:74px;height:74px;border-radius:50%;background:{YEL};color:#10253f;font:900 42px/74px Inter;text-align:center;z-index:9">{n}</div><div class="win term" style="position:relative;left:0;top:0;width:{w}px;height:112px"><div class="body" style="font-size:{size}px;line-height:1.5;padding:28px 12px 0 84px;white-space:nowrap">{PS}{c}</div></div><div style="font:600 31px Inter;color:#cfe0f5;margin:8px 0 0 24px">{t}</div></div>'
S.append(f"""<section class="scene" data-scene="install">{ch("SET IT UP", "Four steps, no Meta account")}
{card(70, 240, 860, 180, two("🐍 Python 3.11 or newer", "python.org · free", "font-size:44px", 34), g(0, w="पाइथन", fx="pop"), "padding:38px 46px")}{card(990, 240, 860, 180, two("🦙 Ollama", "ollama.com · free, the AI stays on your computer", "font-size:44px", 33), g(0, w="ओलामा", fx="pop"), "padding:38px 46px")}
<div class="gh" style="left:70px;top:440px;width:1780px;height:160px" {g(1, .1, fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} pythonforai / projects / <b>whatsapp-desk</b></div><div style="display:flex;gap:36px;align-items:center;padding:16px 34px;font:700 34px Inter;color:#e6edf3"><span style="background:#238636;border-radius:10px;padding:12px 26px">Code ▾ Download ZIP</span><span {g(1, w="ज़िप", fx="pop")}>→ unzip → <b style="color:{YEL}">projects / whatsapp-desk</b> → open a terminal there</span></div></div>
{cmd(84, 645, 820, 1, "pip install -r requirements.txt", "", g(2, w="पहली", fx="pop"), 34)}{cmd(1004, 645, 846, 2, "ollama pull qwen3.5:4b", "", g(2, w="दूसरी", fx="pop"))}{cmd(84, 790, 820, 3, "python practice.py", "you are the customer", g(2, w="तीसरी", fx="pop"))}
<div class="win term" style="left:1004px;top:790px;width:846px;height:176px" {g(2, w="दूसरे टर्मिनल", fx="pop")}><div class="body" style="font-size:26px;line-height:1.9;padding:38px 12px 0 40px;white-space:nowrap">{PS}set SHOP_DB=practice.db<br>{PS}streamlit run desk.py --server.address localhost</div></div><div style="position:absolute;left:990px;top:768px;width:74px;height:74px;border-radius:50%;background:{YEL};color:#10253f;font:900 42px/74px Inter;text-align:center;z-index:9" {g(2, w="दूसरे टर्मिनल", fx="pop")}>4</div><div style="position:absolute;left:1024px;top:974px;font:600 30px Inter;color:#cfe0f5" {g(2, w="डेस्क खोलिए", fx="pop")}>a second terminal · Mac, Linux: export</div></section>""")



# 5 ---- the owner writes, the AI picks


# 3 ---- price
row = lambda y, ic, t, s, p, c, a: f'<div style="position:absolute;left:70px;top:{y}px;width:1780px;height:150px;border-radius:20px;background:#192c4b;display:flex;align-items:center;gap:36px;padding:0 50px;box-sizing:border-box" {a}><span style="font-size:70px">{ic}</span><b style="font:900 62px Inter Display,Inter;color:{c};white-space:nowrap;width:270px">{p}</b><div style="flex:1"><div style="font:800 42px Inter">{t}</div><div style="font:500 32px Inter;color:#b9c9de;margin-top:6px">{s}</div></div></div>'


# 4 ---- three rules
hg = '<svg viewBox="-70 -100 140 200" width="196" height="280"><path d="M-60 -92H60M-60 92H60" stroke="#e8b93a" stroke-width="16" stroke-linecap="round"/><path d="M-46 -84Q-46 -30 -8 0Q-46 30 -46 84H46Q46 30 8 0Q46 -30 46 -84z" fill="#dff1ff" opacity=".35"/><path d="M-36 -44Q-26 -18 -4 0H4Q26 -18 36 -44zM-42 80Q-34 44 0 40Q34 44 42 80z" fill="#ffd43b"/><path d="M0 0V46" stroke="#ffd43b" stroke-width="6"/></svg>'
S.append(f"""<section class="scene" data-scene="answers">{prog(1)}{ch("THE ANSWERS", "The owner writes. The AI only picks")}
{editor(70, 250, 900, 470, "answers.md", [("## Opening hours", g(0, w="मालिक")), (html.escape(A1[:A1.rindex(" ", 0, 44)]), g(0, w="मालिक", d=.3)), (html.escape(A1[A1.rindex(" ", 0, 44):].strip()), g(0, w="मालिक", d=.3)), ("", ""), ("## Kurta price", g(0, w="सादी")), ("Cotton kurta: 490 rupees each.", g(0, w="सादी", d=.3)), ("For 5 or more: 450 rupees each.", g(0, w="सादी", d=.3))], 32)}
<div class="ph" style="left:1040px;top:250px;width:810px;height:770px" {g(1, .1, fx="pop")}><div class="top">Demo Kapda Ghar</div><div class="m c" style="top:130px" {g(1, w="संडे", fx="pop")}>Sunday ko khula hai?</div><div class="m o" style="top:240px;width:600px" {g(1, w="हूबहू", fx="pop")}>{html.escape(A1)}<br><br><span style="color:#51617a">{html.escape(BOT.HELLO)}</span></div></div>
{card(70, 760, 430, 260, f'<p style="margin:0;font:600 32px Inter;color:#9fb3cf">The AI says only</p><div style="font:900 130px/1 JB;color:{YEL};margin-top:14px">1</div>', g(1, w="एक नंबर", fx="pop"), "padding:36px 44px")}{card(540, 760, 430, 260, f'<p style="margin:0;font:600 32px Inter;color:#9fb3cf">No answer fits</p><div style="font:900 130px/1 JB;color:{RED};margin-top:14px">0 <span style="font-size:80px">🔔</span></div>', g(2, w="ज़ीरो", fx="pop"), "padding:36px 44px")}
{tag(1090, 940, "The price is always the owner's price", g(2, w="दाम", fx="pop"), "b", 34)}</section>""")


# 6 ---- the test
okc = sum(r["ai"] == r["ours"] for r in ROWS)
def dot(i, r):
    s, w, d, c, m = (1, "सैंतीस", round(i * .03, 2), GRN, "✓") if r["ai"] == r["ours"] else (2, "दो ग़लत", 0, RED, "✗") if r["ai"] else (1, "बेवजह", 0, YEL, "🔔")
    box = "border-radius:16px;display:flex;align-items:center;justify-content:center"
    return f'<i style="width:72px;height:72px;{box};font:900 38px Inter;font-style:normal;color:#10253f;background:#2b426a;position:relative"><b style="position:absolute;inset:0;{box};background:{c}" {g(s, d, w=w, fx="pop")}>{m}</b></i>'


dots = "".join(dot(i, r) for i, r in enumerate(ROWS))
S.append(f"""<section class="scene" data-scene="test">{prog(2, (1,))}{ch("STEP 3", "40 messages. The answers written down first")}
<div style="position:absolute;left:70px;top:260px;width:900px;display:grid;grid-template-columns:repeat(10,72px);gap:18px" {g(0, w="चालीस", fx="pop")}>{dots}</div>
{card(1020, 250, 400, 350, f'<div style="font:900 150px/1 Inter Display,Inter;color:{GRN}">{okc}</div><p style="font-size:38px;margin-top:20px">right, of 40</p><p style="font-size:32px;margin-top:8px;color:#9fb3cf" {g(1, w="छह", fx="pop")}>about 6 s each</p>', g(1, w="सैंतीस", fx="pop"), "padding:44px 46px")}{card(1450, 250, 400, 350, f'<div style="font:900 150px/1 Inter Display,Inter;color:{RED}">2</div><p style="font-size:38px;margin-top:20px">wrong answers</p><p style="font-size:32px;margin-top:8px;color:{YEL}">1 needless 🔔</p>', g(2, .1, fx="pop"), "padding:44px 46px")}
<div class="bub" style="left:110px;top:680px" {g(0, w="हिंदी", fx="pop", until=2)}>“Sunday ko khula hai?”<small>Hindi in English letters, and English</small></div>{tag(1020, 720, "📝 Right answer: 1", g(0, w="नोट", fx="pop", until=2), "b", 46)}
<div class="ph" style="left:70px;top:650px;width:1780px;height:370px" {g(2, w="ग्राहक", fx="pop")}><div class="m c" style="top:44px;font-size:42px">{html.escape(TORN)}</div><div class="m o" style="top:158px;font-size:42px;right:auto;left:330px;width:760px;background:#ffd9d6" {g(2, w="एक्सचेंज", fx="pop")}>{html.escape(ANS[5][1])}</div><div style="position:absolute;left:44px;bottom:36px;font-size:90px" {g(2, w="भेज दिए", fx="pop")}>😠</div></div></section>""")


# 7 ---- the word rule
flow = lambda x, t, s, c, a: f'<div style="position:absolute;left:{x}px;top:270px;width:500px;height:230px;border-radius:22px;background:#192c4b;box-shadow:inset 0 0 0 4px {c};padding:44px 40px;box-sizing:border-box" {a}><div style="font:800 46px Inter;color:{c}">{t}</div><div style="font:500 34px Inter;margin-top:16px;color:#dbe6f5">{s}</div></div>'
S.append(f"""<section class="scene" data-scene="trouble">{prog(2, (1,))}{ch("THE REPAIR", "Trouble? No machine, please")}
{flow(70, "1 · Trouble word?", "plain Python, no AI", RED, g(0, w="सादा नियम", fx="pop"))}{arrow(600, 350, g(0, w="सादा नियम", fx="pop", d=.4), 80)}{flow(710, "2 · The AI picks", "only if there is none", "#7ee7ff", g(0, w="सादा नियम", fx="pop", d=.6))}{arrow(1240, 350, g(0, w="सादा नियम", fx="pop", d=.8), 80)}{flow(1350, "3 · The answer", "in the owner's words", GRN, g(0, w="सादा नियम", fx="pop", d=1))}
{nook(70, 550, 1160, 470, put(250, 430, guest("purple", 1.15)) + put(880, 440, robot(.95)), g(0, .1, fx="pop", until=1))}<div class="bub" style="left:400px;top:600px" {g(0, w="शिकायत", fx="pop", until=1)}>😠 “It is torn!”</div><div style="position:absolute;left:560px;top:780px;font:900 110px Inter;color:{RED}" {g(0, w="बुरा", fx="pop", until=1)}>✗</div>
<div style="position:absolute;inset:0" {g(1, .05, fx="pop")}>{editor(70, 550, 1160, 270, "bot.py", [('TROUBLE = ("torn", "broken", "damaged", "refund",', g(1, .1)), ('           "phata", "toota", "फटा", "टूटा", ...)', g(1, .1))], 36)}</div>
{nook(1280, 550, 570, 470, put(280, 400, bell(2.1)), g(1, w="सीधा इंसान", fx="pop"), "lbell")}
{card(70, 860, 1160, 160, two("Add your own words", "the list came after the test: not measured again", f"font-size:46px;color:{YEL}", 36), g(1, w="अपने शब्द", fx="pop"), "padding:34px 50px")}</section>""")
# ---- the desk
S.append(f"""<section class="scene" data-scene="person">{prog(3, (1, 2))}{ch("THE DESK", "A person takes over")}
{P.show("person", **W_, keys=[(0, None, 0, "desk_bell", FULL, None), (0, "सबसे ऊपर", 0, "desk_bell", [60, 380, 600], None), (0, "खोला", .1, "desk_bell", None, mid("open")), (0, "खोला", .8, "desk_asha", FULL, None), (0, "अपने", 0, "desk_t00", [540, 330, 700], None), (0, "कल", 0, "desk_t01", None, None), (0, "हम बदल", 0, "desk_t02", None, None), (0, "हम बदल", 1.0, "desk_sent", FULL, None), (1, "चुप", 0, "desk_finished", [330, 60, 700], None), (1, "यह बटन", .1, "desk_finished", [540, 300, 620], mid("finished")), (1, "यह बटन", .9, "desk_free", [520, 90, 700], None)], a=g(0, .05, fx="pop"), title="localhost:8501 · the desk of the shop")}
{side(235, 200, "🔔 The bell", "the page looks every 5 seconds", g(0, w="घंटी", fx="pop"))}{side(460, 200, "🤐 One voice", "a person talks, the bot is quiet", g(1, w="चुप", fx="pop"), GRN)}{side(685, 200, "⛔ STOP", "then nobody writes: not the bot, not you", g(1, w="स्टॉप", fx="pop"), RED)}{tag(90, 955, "🤖 Don’t forget “Finished”: until then the bot is quiet", g(1, w="मत भूलिए", fx="pop"), "b", 38)}</section>""")

S.append(f"""<section class="scene" data-scene="doors">{ch("FIRST DECISION", "Two doors to WhatsApp")}
{nook(70, 250, 860, 560, put(270, 545, door(.8, "QR CODE TOOLS", False)) + put(600, 548, guest("orange", 1.0)), g(0, w="क्यू-आर", fx="pop"))}{nook(990, 250, 860, 560, put(290, 545, door(.8)) + put(470, 200, seal(.95)) + put(660, 548, guest("green", 1.0)), g(1, .1, fx="pop"))}
{tag(110, 850, "Drives your normal WhatsApp from behind", g(0, w="पीछे से", fx="pop"), "", 34)}{tag(110, 940, "⛔ Against the rules. The number can be banned", g(0, w="बंद हो", fx="pop"), "", 34)}
{tag(1030, 850, "WhatsApp Cloud API, made by Meta", g(1, w="क्लाउड", fx="pop"), "b", 34)}{tag(1030, 940, "✅ We take this door", g(1, w="इसी से", fx="pop"), "b", 34)}
<div style="position:absolute;left:170px;top:440px;transform:rotate(-9deg);background:#ef4444;color:#fff;font:900 66px Inter;border-radius:18px;padding:16px 40px" {g(0, w="नंबर बंद", fx="pop")}>NUMBER BANNED</div>{tag(1420, 940, "API = the door for programs", g(1, w="दरवाज़ा", fx="pop"), "", 32)}</section>""")
S.append(f"""<section class="scene" data-scene="price">{prog(4, (1, 2, 3))}{ch("RULE BOOK", "What does Meta charge in India?")}
{row(250, "💬", "A customer writes to you", "any time", "free", GRN, g(0, .1, fx="pop"))}
<div style="position:absolute;left:1160px;top:276px;transform:rotate(-4deg);background:#ef4444;color:#fff;font:900 44px Inter;border-radius:14px;padding:14px 30px" {g(0, w="अक्टूबर", fx="pop", until=1)}>Changed: October 2026</div>
{row(420, "↩️", "Your first 1,000 replies in a month", "for each number, within 24 hours", "free", GRN, g(1, w="एक हज़ार", fx="pop"))}
{row(590, "↩️", "Every reply after that", "by the bot or by a person", "₹0.115", YEL, g(1, w="उसके बाद", fx="pop"))}
{row(760, "📣", "A template with advertising", "only with permission, not in this project", "₹0.8631", RED, g(1, w="बारह पैसे", d=.8, fx="pop"))}
{tag(70, 940, "Before tax. Checked on 29 December 2026", g(1, w="थोड़ा कम", d=1, fx="pop"), "b", 34)}{tag(830, 940, "Look at Meta's price page before you start", g(1, w="टैक्स", d=.6, fx="pop"), "", 34)}</section>""")
S.append(f"""<section class="scene" data-scene="rules">{prog(4, (1, 2, 3))}{ch("RULE BOOK", "Three rules of Meta")}
{card(70, 250, 565, 700, f'<div style="height:290px">{hg}</div><h3 style="font-size:62px;margin-top:24px;color:{YEL}">24 hours</h3><p style="font-size:35px;line-height:1.45;margin-top:18px;color:#dbe6f5">Free text only within 24 hours after the last message of the customer.</p><p style="font-size:32px;margin-top:22px;color:#9fb3cf" {g(0, w="खुलकर", fx="pop")}>Later: an approved template</p>', g(0, w="आख़िरी", fx="pop"), "padding:44px 46px")}
{card(677, 250, 565, 700, f'<div style="position:relative;height:290px"><div style="position:absolute;left:120px;top:290px">{owner(.84)}</div></div><h3 style="font-size:62px;margin-top:24px;color:{GRN}">A person</h3><p style="font-size:35px;line-height:1.45;margin-top:18px;color:#dbe6f5">Every customer can reach a human.</p><p style="font:700 32px JB;margin-top:22px;color:#ffd43b" {g(1, w="पहुँचने", fx="pop")}>Write PERSON</p>', g(1, .1, fx="pop"), "padding:44px 46px")}
{card(1284, 250, 566, 700, f'<div style="position:relative;height:290px"><div style="position:absolute;left:130px;top:290px">{robot(.72)}</div></div><h3 style="font-size:62px;margin-top:24px;color:#7ee7ff">Only your shop</h3><p style="font-size:35px;line-height:1.45;margin-top:18px;color:#dbe6f5">No bot that chats about everything.</p><p style="font-size:32px;margin-top:22px;color:{RED}" {g(1, w="मना", fx="pop")}>General AI assistants: not allowed</p>', g(1, w="हर विषय", fx="pop"), "padding:44px 46px")}</section>""")
# ---- the server
S.append(f"""<section class="scene" data-scene="server">{prog(5, (1, 2, 3, 4))}{ch("THE SERVER", "Safe and calm")}
{nook(70, 240, 860, 400, put(230, 390, door(.56)) + put(400, 130, seal(.8), a=g(0, w="सिग्नेचर", fx="pop")) + put(620, 392, guest("green", .8)), g(0, w="सर्वर", fx="pop"))}{nook(990, 240, 860, 400, put(230, 390, door(.56, "CLOSED", False)) + put(620, 392, guest("purple", .8)) + put(620, 80, seal(.66, False)), g(0, w="नक़ली", fx="pop"))}
{tag(1010, 585, "wrong signature: 403, not let in", g(0, w="अलग", fx="pop"), "", 34)}
{tag(90, 585, "server = a program that takes messages", g(0, w="यानी इंटरनेट", fx="pop"), "b", 32)}{term(70, 680, 1780, 350, "our test with the real server", [tl("POST /webhook  wamid.same   200", g(1, w="तीन बार")), tl("POST /webhook  wamid.same   200", g(1, w="तीन बार", d=.4)), tl("POST /webhook  wamid.same   200", g(1, w="तीन बार", d=.8)), tl("answers sent: 1", g(1, w="एक ही"), "ok")], g(1, .1, fx="pop"), 40)}
{tag(1130, 890, "📨 No quick answer? Meta sends it again", g(1, w="वरना", fx="pop"), "", 32)}{tag(1130, 780, "Save first → no double answer", g(1, w="सेव", fx="pop"), "b", 38)}</section>""")

S.append(f"""<section class="scene" data-scene="connect">{ch("THE REAL THING", "Meta's test number")}
{card(70, 250, 860, 250, two("developers.facebook.com", "make an app: “Connect with customers through WhatsApp”", "font:800 46px JB", 36), g(0, w="डेवलपर", fx="pop"), "padding:52px 50px")}{card(990, 250, 860, 250, f'<div style="display:flex;align-items:center;gap:40px"><span style="font:900 130px/1 Inter Display,Inter;color:{YEL}">5</span><p style="font-size:40px;line-height:1.35;margin:0">numbers that you add<br>can get test messages</p></div>', g(0, w="पाँच", fx="pop"), "padding:56px 54px")}
{term(70, 540, 860, 330, "terminal", [tl("set WA_TOKEN=...", g(1, w="चार")), tl("set WA_PHONE_ID=...", g(1, w="चार", d=.2)), tl("set WA_APP_SECRET=...", g(1, w="चार", d=.4)), tl("set WA_VERIFY=...", g(1, w="चार", d=.6))], g(1, .1, fx="pop"), 38)}
{term(990, 540, 860, 330, "two more terminals", [tl(PS + "uvicorn server:app --port 8000 --no-access-log", g(1, w="कमांड")), tl(PS + "cloudflared tunnel --url http://localhost:8000", g(1, w="कमांड", d=.5)), tl("https://....trycloudflare.com/webhook", g(1, w="वही पता"), "ok")], g(1, w="एक कमांड", fx="pop"), 26)}
{tag(70, 910, "Tested with messages in Meta's format", g(2, w="फ़ॉर्मैट", fx="pop"), "b", 34)}{tag(800, 910, "Not tested with a real business number", g(2, w="बिज़नेस", fx="pop"), "", 34)}{tag(70, 985, "✅ Tell your client. Start with the test number", g(2, w="क्लाइंट", fx="pop"), "b", 34)}{tag(1010, 800, "Meta → Webhook: this address + “messages”", g(1, w="वेबहुक", fx="pop"), "b", 30)}</section>""")
# ---- a new client
CF = [l for l in LOG["coaching_file"].split("\n") if l][:4]
S.append(f"""<section class="scene" data-scene="client">{ch("MAKE IT YOUR OWN", "A new client is two files")}
{editor(70, 240, 860, 200, "client.toml", [('shop = "Demo Coaching"', g(0, w="नाम")), ('kind = "coaching centre"', g(0, w="नाम", d=.3))], 34)}{editor(70, 470, 860, 330, "answers.md", [(l[:46] + ("…" if len(l) > 46 else ""), g(0, w="उनके जवाब", d=round(.3 * i, 2))) for i, l in enumerate(CF)], 28)}
{tag(70, 840, "📁 A clean copy of the folder for each client", g(0, w="फ़ोल्डर", fx="pop"), "", 36)}{tag(70, 925, "✍️ The owner reads each answer with you", g(0, w="जवाब", fx="pop"), "b", 36)}
{term(990, 240, 860, 620, "python practice.py", chat("naya batch kab se hai?", 1, "नया बैच", 1.2, 44) + chat("fees kam ho sakti hai?", 1, "फ़ीस", 1.4, 44), g(1, .05, fx="pop"), 29)}
{tag(1010, 900, "Same code", g(1, w="कोड वही", fx="pop"), "b", 40)}{tag(1270, 900, "Check the trouble words", g(1, w="शिकायत", fx="pop"), "", 40)}</section>""")

# ---- a demo
st4 = lambda i, t, p, s, w: f'<div style="position:absolute;left:{70 + (i % 2) * 900}px;top:{250 + (i // 2) * 250}px;width:870px;height:225px;border-radius:20px;background:#192c4b;padding:36px 42px;box-sizing:border-box;display:flex;gap:34px;align-items:center" {g(s, w=w, fx="pop")}><span style="flex:none;width:100px;height:100px;border-radius:50%;background:{YEL};color:#10253f;font:900 56px/100px Inter;text-align:center">{i + 1}</span><div><h3 style="font:800 44px Inter;margin:0">{t}</h3><p style="font:500 34px/1.3 Inter;margin:10px 0 0;color:#cfe0f5">{p}</p></div></div>'
S.append(f"""<section class="scene" data-scene="show">{ch("FOR FREELANCERS", "A demo in fifteen minutes")}
{st4(0, "Seven answers", "in the owner’s own words", 0, "सात जवाब")}{st4(1, "Give him your laptop", "he plays the customer", 0, "लैपटॉप")}{st4(2, "Twenty questions", "count together: how many were right?", 0, "बीस")}{st4(3, "Ask him", "“Who answers the messages at night?”", 1, "रात वाले")}
{tag(70, 800, "📊 ? / 20 right: this number convinces, not you", g(1, w="गिनिए", fx="pop"), "b", 46)}</section>""")

# ---- agree
S.append(f"""<section class="scene" data-scene="agree">{ch("BE HONEST", "Agree on this in writing")}
<div style="position:absolute;left:70px;top:250px;width:1780px;height:600px;border-radius:14px;background:repeating-linear-gradient(#fdf8ea 0 117px,#d9e4f2 117px 120px);color:#33230f;padding:0 60px;box-sizing:border-box;font:800 50px/120px Inter" {g(0, .1, fx="pop")}><div style="font-size:40px;color:#8a6a3a">Before you start</div><div {g(0, w="चालू", fx="pop")}>☐ Who keeps the computer on, day and night?</div><div {g(0, w="बिल", fx="pop")}>☐ On whose name does the bill of Meta come?</div><div {g(0, w="पुराने", fx="pop")}>☐ Who changes the old answers?</div><div {g(0, w="पढ़ेगा", fx="pop")}>☐ Who reads the chats, and when are they deleted?</div></div></section>""")

# ---- what you can do now
S.append(f"""<section class="scene" data-scene="recap">{ch("WHAT YOU HAVE LEARNT", "You can do this now")}
{"".join(f'<div style="position:absolute;left:{70 + i * 455}px;top:250px;width:415px;height:210px;border-radius:20px;background:#192c4b;padding:34px;box-sizing:border-box" {g(0, w=w, fx="pop")}><div style="font:900 56px Inter;color:{YEL}">{i + 1}</div><div style="font:800 42px Inter;margin-top:14px">{t}</div></div>' for i, (t, w) in enumerate((("Save", "सेव"), ("Trouble word?", "शिकायत"), ("The AI picks", "ए-आई"), ("A person", "इंसान"))))}
{P.show("recap", 70, 500, 870, 500, [(0, None, 0, "desk_sent", FULL, None)], g(0, w="यही क्रम", fx="pop"), title="your own bot, running")}
{"".join(f'<div style="position:absolute;left:990px;top:{500 + i * 170}px;width:860px;height:150px;border-radius:20px;background:#192c4b;box-shadow:inset 0 0 0 3px {YEL};font:800 46px/150px Inter;padding-left:44px;box-sizing:border-box" {g(0, w=w, fx="pop")}>{t}</div>' for i, (t, w) in enumerate((("🌐 a bot on a website", "वेबसाइट"), ("✈️ a bot on Telegram", "टेलीग्राम"), ("✅ the same order of steps", "चलता हुआ"))))}</section>""")
S.append(f"""<section class="scene" data-scene="repo">{ch("FREE CODE", "Take it from GitHub")}
<div class="gh" style="left:70px;top:250px;width:1060px;height:560px" {g(0, fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} projects / <b>whatsapp-desk</b></div>{"".join(f'<div class="row" style="display:flex;justify-content:space-between;padding:17px 28px;border-top:1px solid #30363d;font:600 32px JB;color:#e6edf3" {g(0, w=w, fx="pop")}><span>📄 {n}</span><span style="font:500 29px Inter;color:#9fb3cf">{t}</span></div>' for n, t, w in (("practice.py", "try it without Meta", "पूरा"), ("answers.md", "the owner's words", "कोड"), ("client.toml", "the name of the client", "फ़्री"), ("server.py", "the door for Meta", "गिटहब"), ("desk.py", "the desk with the bell", "चालीस"), ("tests/", "76 tests, 40 messages", "टेस्ट")))}</div>
{card(1180, 250, 670, 260, two("Mini CRM (part 2)", "works together, see the README", f"font-size:46px;color:{GRN}", 36), g(0, w="लिंक", fx="pop"), "padding:70px 50px")}{card(1180, 550, 670, 260, two("🔔 A chat for a person", "is a new enquiry there", f"font-size:44px;color:{YEL}", 36), g(0, w="डिस्क्रिप्शन", fx="pop"), "padding:70px 50px")}</section>""")
S.append(f"""<section class="scene" data-scene="challenge">{ch("YOUR TURN", "Seven answers, twenty questions")}
{nook(70, 250, 1130, 600, put(565, 560, holes(["?"] * 7, .92)), g(0, w="सात", fx="pop"))}
{card(1250, 250, 600, 280, f'<div style="font:900 140px/1 Inter Display,Inter;color:{YEL}">20</div><p style="font-size:40px;margin-top:18px">questions to your bot</p>', g(0, w="बीस", fx="pop"), "padding:42px 54px")}{card(1250, 570, 600, 280, f'<div style="font:900 140px/1 Inter Display,Inter;color:{GRN}">? / 20</div><p style="font-size:40px;margin-top:18px">were right</p>', g(1, w="सही", fx="pop"), "padding:42px 54px")}
{tag(70, 890, "💬 And your funniest mistake?", g(1, w="मज़ेदार", fx="pop"), "b", 44)}</section>""")
S.append(f"""<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:270px;width:1660px;font-size:76px" {g(0, w="मशीन")}>“Let a machine talk only where</div><div class="quote" style="left:130px;top:410px;width:1660px;color:#ffd43b;font-size:76px" {g(0, w="ग़लती")}>its mistake hurts nobody.”</div>
{card(130, 770, 960, 150, '<p style="margin:0">Ideas for later</p><h3>A support desk for complaints</h3>', g(1, .1, fx="pop"), "padding:22px 30px")}<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div></section>""")

JS = SCRJS + "(function(){" + LOBJS + r"""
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
