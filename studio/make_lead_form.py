#!/usr/bin/env python3
"""Builds templates/pfa_lead_form.html. World: a harbour at night. Boats are enquiries, the lighthouse is the instant reply, the tug is the AI that colours the sails, the shop on the pier sleeps.
Every number on the screen comes from projects/lead-desk/tests/real_run.json."""
import html
import json
import quopri
import re
import sys
from pathlib import Path

from harbour import HARCSS, HARJS, HEAT, boat, lighthouse, pier, sea, shop, sky, tug

from screens import SCRCSS, SCRJS, Player

HERE = Path(__file__).resolve().parent
PRO = HERE.parent / "projects/lead-desk"

src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, ch, g, typed, icon = (NS[k] for k in ("CSS", "ch", "g", "typed", "icon"))
editor = lambda x, y, w, h, name, lines, size=27: NS["editor"](x, y, w, h, name, lines).replace('class="body"', f'class="body" style="font-size:{size}px;line-height:1.62"')
INTRO, V2CSS, LIVEJS, HOOK_CSS = (NS[k] for k in ("INTRO", "V2CSS", "LIVEJS", "HOOK_CSS"))
SPEC = json.loads((HERE / "specs/pfa_lead_form.json").read_text(encoding="utf-8"))
SAY = {s["id"]: s["say"] for s in SPEC["scenes"]}
val = lambda x: x if isinstance(x, str) else next(iter(x.values()))
D = json.loads((PRO / "tests/real_run.json").read_text(encoding="utf-8"))
X = D["sorted"]
BAD = [x for x in X if x["ai"] != x["ours"]]
RIGHT, HOTS = 30 - len(BAD), sum(x["ai"] == x["ours"] == "hot" for x in X)
FIRST, LATE = [max(r["mail_s"] for r in D["replies"] if r["order"] == o) for o in ("reply first", "AI first")]
assert (RIGHT, HOTS, sum(x["ours"] == "hot" for x in X), round(FIRST, 1)) == (25, 10, 10, .1) and 3.4 < min(r["mail_s"] for r in D["replies"] if r["order"] == "AI first") <= LATE < 3.7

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
dot = lambda h, s=30: f'<i style="display:inline-block;width:{s}px;height:{s}px;border-radius:50%;background:{HEAT[h]};vertical-align:-4px;margin-right:14px"></i>'
WATER = '<div style="position:absolute;left:0;right:0;bottom:0;height:{h}px;background:linear-gradient(#17427c,#0c2348)"></div>'
S = []


def prog(on=None, done=()):
    names = ["1 Save", "2 Reply", "3 Sort", "4 Remind"]
    return '<div class="prog">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


BOATS = [("5 cotton kurta chahiye, 20 February ko shaadi hai", "Instagram", "hot"), ("cotton saree ka price kya hai?", "Instagram", "warm"), ("Mujhe job chahiye sales ka", "Website", "cold"), ("Need 40 T-shirts with print for college fest", "Website", "hot"), ("Is this dress available in XL?", "Google", "warm")]
assert all(any(x["text"].startswith(t[:22]) and x["ai"] == h for x in X) for t, _, h in BOATS)
WORLD = f'''{sea()}<div class="h10 lhp">{lighthouse(1.0)}</div><div class="h10" style="transform:translate3d(-2150px,150px,-230px)">{pier(800)}</div><div class="h10" style="transform:translate3d(-1750px,152px,-228px)">{shop(1.25)}</div>
<div class="h10 beam bm1"><svg width="2600" height="600"><defs><linearGradient id="bg1"><stop offset="0" stop-color="#fff3b8" stop-opacity=".85"/><stop offset="1" stop-color="#fff3b8" stop-opacity="0"/></linearGradient></defs><path d="M0 292L2600 60V540L0 308z" fill="url(#bg1)"/></svg></div>
{"".join(f'<div class="h10 bt" data-i="{i}" data-h="{h}"><div class="rl">{boat(1.15)}</div><div class="msgc" style="top:-425px"><i>From {s}</i>{t}</div></div>' for i, (t, s, h) in enumerate(BOATS))}<div class="h10 tgb">{tug(1.0)}</div>'''

# 1 ---- cold open
S.append(f"""<section class="scene" data-scene="hook">{HARCSS}{V2CSS}{HOOK_CSS}
<div class="hk" data-live="lhook" style="background:#0c2348">{sky()}<div class="st3"><div class="w3">{WORLD}</div></div>
<div class="clk" style="position:absolute;right:80px;top:60px;font:900 84px JB;color:#fff;text-shadow:0 4px 24px #000a">11:00 PM</div>
<div class="env2" style="position:absolute;right:80px;top:210px;opacity:0"><div class="bub" style="position:relative;font-size:44px;padding:24px 38px">✉️ “Namaste Asha, we have your enquiry.”<small>sent <b style="color:#1f8a4c">0.1 seconds</b> after the click, test mail server on the same computer</small></div></div>
<div class="lst" style="position:absolute;right:80px;top:150px;opacity:0"><div class="ui" style="position:relative;width:640px;padding:30px 36px"><div style="font:800 40px Inter;margin-bottom:16px">☀️ To contact today</div>{"".join(f'<div style="font:600 32px/1.7 Inter;white-space:nowrap">{dot(h, 24)}{t}</div>' for t, h in (("Asha: 5 cotton kurta", "hot"), ("Ravi: 40 T-shirts", "hot")))}</div></div>
<div class="hcap"><b>01</b><span></span></div>
<div class="hchips"><div class="chip y"><span class="ic">🐍</span>Python</div><div class="chip"><span class="ic">🤖</span>Free AI, on your computer</div><div class="chip y"><span class="ic">0</span>Free</div></div></div></section>""")
S.append(INTRO)

P = Player("pfa_lead_form", {k: [val(x) for x in v] for k, v in SAY.items()})
LOG = P.log
LINK = LOG["link"].split("//")[1]
HEATS = [x[1] for x in LOG.get("board_new", [])]
prog = lambda on=None, done=(): '<div class="prog">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(["1 Save", "2 Reply", "3 Sort", "4 Remind"])) + "</div>"
MAIL = lambda t: html.escape(quopri.decodestring(t.split("\n\n", 1)[1]).decode()).strip().replace("\n", "<br>")
SUBJ = lambda t: re.search(r"Subject: (.*)", t)[1]
mailcard = lambda x, y, w, h, m, a, size=33: f'<div class="ui" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;padding:38px 46px;box-sizing:border-box" {a}><div style="font:600 27px JB;color:#51617a">outbox · To: {re.search("To: (.*)", m)[1]}</div><div style="font:800 {size + 5}px Inter;margin:12px 0 20px;padding-bottom:18px;border-bottom:2px solid #dfe6ef">{SUBJ(m)}</div><div style="font:500 {size}px/1.45 Inter">{MAIL(m)}</div></div>'
num = lambda x, y, n, c=YEL: f'<div style="position:absolute;left:{x}px;top:{y}px;width:74px;height:74px;border-radius:50%;background:{c};color:#10253f;font:900 42px/74px Inter;text-align:center;z-index:9;box-shadow:0 8px 24px #0008">{n}</div>'
FULL, TOPB = [0, 0, 1280], [60, 95, 700]
PO, LE = LOG["places"]["Behen ki shaadi hai"], LOG["places"]["Lehenga ki range"]
WB = LOG["warm_button"]
near = lambda b: [60, max(0, b[1] - 150), 700]

# 2 ---- see it work
S.append(f"""<section class="scene" data-scene="live">{SCRCSS}{ch("THE REAL PROGRAM", "See it work")}
{P.show("live", 90, 225, 400, 790, [(0, None, 0, "f_a", [0, 30, 390], None)] + P.typing(0, "लिखती", 0, "f_n", .2) + P.typing(0, "लिखती", .9, "f_m", .12) + P.typing(0, "बहन", 0, "f_w", .22) + [(1, None, 0, "f_y", None, None), (1, "सेंड", .1, "f_y", None, [47, 435]), (1, "सेव", 0, "f_z", None, None)], g(0, .05, fx="pop"), "pho")}
{P.show("live", 560, 300, 1290, 640, [(0, None, 0, "f_a", [0, 330, 390], None)] + P.typing(0, "लिखती", 0, "f_n", .2) + P.typing(0, "लिखती", .9, "f_m", .12) + [(0, "बहन", -.7, "f_m05", [0, 548, 390], None)] + P.typing(0, "बहन", 0, "f_w", .22), g(0, .3, fx="pop", until=1), title="a closer look", wide=(390, 780))}
{tag(560, 230, "📱 The customer's phone, through a link", g(0, w="फ़ोन", fx="pop", until=1), "", 36)}{tag(1340, 230, "Invented name and enquiry", g(0, w="पूजा", fx="pop", until=1), "b", 34)}
{P.show("live", 560, 300, 1290, 640, [(1, None, 0, "f_y", [0, 240, 390], None), (1, "सेंड", .1, "f_y", None, [47, 435]), (1, "सेव", 0, "f_z", [0, 60, 390], None)], g(1, .05, fx="pop", until=2), title="a closer look", wide=(390, 780))}
{mailcard(560, 235, 1290, 710, LOG["mail"], g(1, w="मेल भी", fx="pop", until=2), 36)}{tag(560, 960, "Written at once, without any AI", g(1, w="तुरंत", fx="pop", until=2), "b", 36)}
{P.show("live", 540, 225, 1310, 790, [(2, None, 0, "board_pooja_new", FULL, None), (2, "बोर्ड", .4, "board_pooja_new", TOPB, None), (2, "सेकंड", 0, "board_pooja_hot", near(PO), None), (2, "क्या ए-आई", 0, "board_pooja_hot", [0, 0, 1280], None)], g(2, .05, fx="pop"), title="localhost:8502 · the board of the shop")}
{tag(990, 860, "🔴 Hot = talk to her today", g(2, w="हॉट", fx="pop"), "", 44)}{tag(990, 940, "Is the AI always right?", g(2, w="हर बार", fx="pop"), "b", 40)}</section>""")

# 3 ---- the way, with a reason for each step
why = lambda i, s, t, p, bad, w, w2, c: card(70 + i * 455, 440, 415, 560, f'<div style="width:86px;height:86px;border-radius:50%;background:{c};color:#10253f;font:900 50px/86px Inter;text-align:center">{i + 1}</div><h3 style="font-size:56px;margin-top:22px">{t}</h3><p style="font-size:34px;line-height:1.35;margin-top:12px;color:#dbe6f5">{p}</p><div style="position:absolute;left:34px;right:34px;bottom:34px;border-radius:14px;background:#3a1a26;color:#ffb3ad;font:600 29px/1.35 Inter;padding:20px 22px" {g(s, w=w2, fx="pop")}><b>Without it:</b> {bad}</div>', g(s, w=w, fx="pop"), "padding:36px 36px")
S.append(f"""<section class="scene" data-scene="way">{prog()}{ch("THE WORKFLOW", "Four steps, and why in this order")}
{"".join(f'<div style="position:absolute;left:{70 + i * 420}px;top:250px;width:390px;height:120px;border-radius:18px;background:#192c4b;display:flex;align-items:center;justify-content:center;gap:16px;font:800 38px Inter" {g(0, w=w, fx="pop")}>{e} {n}</div>' for i, (e, n, w) in enumerate((("📷", "Instagram", "इंस्टाग्राम"), ("💬", "WhatsApp", "वॉट्सऐप"), ("🏪", "The counter", "काउंटर"))))}
{arrow(1330, 275, g(0, w="एक ही", fx="pop"), 130)}<div style="position:absolute;left:1480px;top:250px;width:370px;height:120px;border-radius:18px;background:{YEL};color:#10253f;font:900 42px/120px Inter;text-align:center" {g(0, w="एक ही", fx="pop")}>One form</div>
{why(0, 1, "Save", "first, before anything can fail", "an enquiry is lost, and nobody knows", "सेव", "बची रहेगी", "#7ee7ff")}{why(1, 1, "Reply", "the customer is waiting now", "he asks the next shop", "दूसरा", "इंतज़ार", GRN)}{why(2, 2, "Sort", "the AI needs time, so it comes later", f"AI first: {max(r['mail_s'] for r in D['replies'] if r['order'] == 'AI first'):.1f} s of waiting", "छँटाई", "साढ़े", YEL)}{tag(980, 1015, "and sometimes the AI is off", g(2, w="कभी बंद", fx="pop"), "", 30)}{why(3, 3, "Remind", "one list, every morning", "a list that nobody opens", "याद", "लिस्ट", "#ff9ec4")}</section>""")

# 4 ---- install
cmd = lambda x, y, w, n, c, t, a, size=38: f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px" {a}>{num(-14, -22, n)}<div class="win term" style="position:relative;left:0;top:0;width:{w}px;height:150px"><div class="body" style="font-size:{size}px;line-height:1.6;padding:44px 30px 0 84px;white-space:nowrap">{PS}{c}</div></div><div style="font:600 32px Inter;color:#cfe0f5;margin:14px 0 0 24px">{t}</div></div>'
S.append(f"""<section class="scene" data-scene="install">{ch("SET IT UP", "Five commands. Here are the first two")}
{card(70, 250, 860, 200, two("🐍 Python 3.11 or newer", "python.org · free", "font-size:48px", 36), g(0, w="पाइथन", fx="pop"), "padding:46px 50px")}{card(990, 250, 860, 200, two("🦙 Ollama", "ollama.com · free, runs on your computer", "font-size:48px", 36), g(0, w="ओलामा", fx="pop"), "padding:46px 50px")}
<div class="gh" style="left:70px;top:490px;width:1780px;height:200px" {g(1, .1, fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} compukidsdgp-creator / pythonforai / projects / <b>lead-desk</b></div><div style="display:flex;gap:40px;align-items:center;padding:26px 34px;font:700 36px Inter;color:#e6edf3"><span style="background:#238636;border-radius:10px;padding:14px 28px" {g(1, w="डाउनलोड", fx="pulse")}>Code ▾ Download ZIP</span><span {g(1, w="फ़ोल्डर", fx="pop")}>→ unzip → open the folder <b style="color:{YEL}">lead-desk</b> → open a terminal there</span></div></div>
{cmd(84, 760, 830, 1, "pip install -r requirements.txt", "libraries = ready-made code of others", g(2, w="पहली", fx="pop"), 35)}{cmd(1004, 760, 846, 2, "ollama pull qwen3.5:4b", "the model = the brain of the AI, 3.3 GB", g(2, w="दूसरी", fx="pop"))}{tag(1028, 985, "🧠 3.3 GB, downloaded once", g(2, w="तीन जीबी", fx="pop"), "", 34)}</section>""")

# 5 ---- start
S.append(f"""<section class="scene" data-scene="start">{ch("SET IT UP", "Three more, and it runs")}
{cmd(84, 260, 800, 3, "python practice.py", "30 invented enquiries", g(0, w="तीसरी", fx="pop"), 36)}
<div style="position:absolute;left:84px;top:510px;width:800px" {g(0, w="चौथी", fx="pop")}>{num(-14, -22, 4)}<div class="win term" style="position:relative;left:0;top:0;width:800px;height:190px"><div class="body" style="font-size:26px;line-height:1.75;padding:42px 10px 0 84px;white-space:pre-line">{PS}streamlit run board.py
--server.port 8502 --server.address localhost</div></div><div style="font:600 32px Inter;color:#cfe0f5;margin:14px 0 0 24px">the board, only for the shop</div></div>
{cmd(84, 800, 800, 5, "streamlit run form.py", "a second terminal: the form for customers", g(1, w="पाँचवीं", fx="pop"), 36)}
{P.show("start", 940, 235, 910, 500, [(0, "बोर्ड खुलता", 0, "board_0", FULL, None)], g(0, w="बोर्ड खुलता", fx="pop"), title="localhost:8502")}
<div {g(0, w="खुलता", d=2.2, fx="pulse")} style="position:absolute;left:84px;top:510px;width:800px;height:190px;border-radius:16px"></div>
{P.show("start", 1500, 330, 350, 690, [(1, "फ़ॉर्म", 0, "f_a", [0, 30, 390], None)], g(1, w="फ़ॉर्म", fx="pop", until=2), "pho")}
<div class="gh" style="left:940px;top:830px;width:910px;height:180px" {g(2, .1, fx="pop")}><div class="hd">📁 lead-desk / <b>outbox</b></div><div style="padding:24px 34px;font:600 33px JB;color:#e6edf3" {g(2, w="हर मेल", fx="pop")}>✉️ {SUBJ(LOG["mail"])}</div></div>
{tag(1420, 838, "read it here first", g(2, w="वहीं", fx="pop"), "b", 28)}{tag(960, 758, "📖 README = the guide next to the code", g(2, w="रीडमी", fx="pop"), "", 38)}</section>""")

# 6 ---- the AI sorts
hc = lambda i, n, c, t, q, s, w: f'<div style="position:absolute;left:1290px;top:{250 + i * 196}px;width:560px;height:176px;border-radius:20px;background:#192c4b;border-left:16px solid {c};padding:26px 34px;box-sizing:border-box" {g(s, w=w, fx="pop")}><div style="font:900 46px Inter;color:{c}">{n}</div><div style="font:600 31px/1.35 Inter;margin-top:8px">{t}<br><span style="color:#9fb3cf">{q}</span></div></div>'
S.append(f"""<section class="scene" data-scene="sort">{prog(3, (1, 2))}{ch("STEP 3", "The AI reads, one after the other")}
{P.show("sort", 70, 235, 1170, 700, [(0, None, 0, "board_0", FULL, None), (0, "ऊपर", 0, "board_1", [60, 95, 620], None), (0, "गिनती", .2, "board_2", None, None), (0, "दो,", .5, "board_4", None, None), (0, "फिर आठ", 0, "board_6", None, None), (0, "फिर दस", 0, "board_done", None, None), (1, None, .2, "board_done", FULL, None), (1, "तारीख़", .6, "board_done", [60, 260, 660], None), (2, None, .4, "board_done", [60, 95, 900], None), (2, "पहला फ़ोन", 0, "board_done", [60, 260, 660], None)], g(0, .05, fx="pop"), title="localhost:8502")}
{tag(90, 955, "⏩ Speeded up. About 9 seconds for each enquiry on our computer", g(0, w="असल", fx="pop", until=2), "", 32)}
{hc(0, "Hot", HEAT["hot"], "a date and a number", "“5 cotton kurta, 20 February”", 1, "तारीख़")}{hc(1, "Warm", HEAT["warm"], "asks the price or the size", "“cotton saree ka price kya hai?”", 1, "दाम")}{hc(2, "Cold", HEAT["cold"], "does not want to buy", "“Mujhe job chahiye”", 1, "ख़रीदना")}
<div style="position:absolute;left:1290px;top:850px;width:560px;height:150px;border-radius:20px;background:#173a2a;display:flex;align-items:center;gap:26px;padding:0 34px;box-sizing:border-box" {g(1, w="दसों", fx="pop")}><b style="font:900 82px Inter Display,Inter;color:{GRN}">{HOTS}/10</b><span style="font:700 34px/1.25 Inter">hot customers<br>found</span></div>
{tag(90, 955, "☎️ The first call goes to them", g(2, w="पहला फ़ोन", fx="pop"), "b", 40)}</section>""")

# 7 ---- wrong
S.append(f"""<section class="scene" data-scene="wrong">{prog(3, (1, 2))}{ch("A REAL MISTAKE", "So: is the AI always right?")}
{P.show("wrong", 70, 235, 1170, 700, [(0, None, 0, "change_a", FULL, None), (0, "लहँगे", 0, "change_a", [60, LE[1] - 170, 640], None), (0, "कोल्ड कह", 0, "change_a", [300, LE[1] - 130, 480], None), (1, "इसलिए", 0, "change_a", [60, LE[1] - 170, 640], None), (1, "क्लिक", .1, "change_a", None, [WB["x"] + WB["width"] / 2, WB["y"] + WB["height"] / 2]), (1, "क्लिक", .75, "change_b", None, None)], g(0, .05, fx="pop"), title="localhost:8502")}
{card(1290, 235, 560, 240, f'<div style="font:900 110px/1 Inter Display,Inter;color:{RED}">5 of 30</div><p style="font-size:36px;margin-top:20px">different from our answer</p>', g(0, w="पाँच बार", fx="pop"), "padding:44px 46px")}
{card(1290, 505, 560, 210, two("Cold = 7 days of waiting", "a buyer would be gone", f"font-size:40px;color:{HEAT['cold']}", 36), g(1, w="सात दिन", fx="pop"), "padding:50px 46px")}
{card(1290, 745, 560, 255, f'<h3 style="font-size:46px;line-height:1.2;color:{YEL}">The machine suggests.<br>A person decides.</h3>', g(2, w="मशीन", fx="pop"), "padding:62px 46px")}{tag(90, 955, "🔒 The AI cannot change your choice again", g(2, .2, fx="pop"), "b", 34)}</section>""")

# 8 ---- the morning
rem = [html.escape(x) for x in LOG["remind"].split("\n") if x.strip()]
S.append(f"""<section class="scene" data-scene="morning">{prog(4, (1, 2, 3))}{ch("STEP 4", "The list for the morning")}
{term(70, 250, 1160, 560, "a new terminal, in the same folder", [tl(PS + "python remind.py", typed(0, w="कमांड", n=20))] + [tl(x[:58] + ("…" if len(x) > 58 else ""), g(0, w="लिस्ट", d=round(.15 * i, 2)), "ok" if i == 0 else "") for i, x in enumerate(rem[:8])], g(0, .1, fx="pop"), 30)}
{"".join(f'<div style="position:absolute;left:1280px;top:{250 + i * 192}px;width:570px;height:172px;border-radius:20px;background:{HEAT[h]};color:#fff;padding:32px 40px;box-sizing:border-box" {g(0, w=w, fx="pop")}><div style="font:900 50px Inter">{n}</div><div style="font:700 38px Inter;margin-top:8px">{t}</div></div>' for i, (h, n, t, w) in enumerate((("hot", "Hot", "today", "हॉट आज"), ("warm", "Warm", "in 2 days", "वॉर्म"), ("cold", "Cold", "in 7 days", "कोल्ड"))))}
{card(70, 850, 1780, 160, f'<div style="display:flex;align-items:center;gap:34px"><span style="font-size:76px">⏰</span><div><h3 style="font-size:42px">Windows Task Scheduler<span {g(1, w="तय समय", fx="pop")}>, every day at 9:00</span></h3><p style="font-size:33px;margin-top:8px"><span {g(1, w="रीडमी", fx="pop")}>the exact line is in the README · Mac and Linux: cron</span> <b style="color:#ffd43b" {g(1, w="कंप्यूटर चालू", fx="pop")}>· the computer must be on</b></p></div></div>', g(1, w="टास्क", fx="pop"), "padding:34px 46px")}</section>""")

# 9 ---- the link
S.append(f"""<section class="scene" data-scene="link">{ch("SHOW IT TO SOMEBODY", "A test link for any phone")}
{card(70, 240, 1230, 150, two("Install cloudflared", "free, from Cloudflare. The download page is linked in the README", "font-size:44px", 34), g(0, w="इंस्टॉल", fx="pop"), "padding:30px 46px")}
{term(70, 420, 1230, 250, "a third terminal", [tl(PS + "cloudflared tunnel --url http://localhost:8501", typed(0, w="तीसरे", n=40)), tl("https://" + LINK, g(0, w="लिंक मिल", fx="pop"), "ok")], g(0, w="तीसरे", fx="pop"), 33)}
<div style="position:absolute;left:70px;top:700px;width:1230px;font:700 36px JB;display:grid;gap:16px">{"".join(f'<div style="background:#192c4b;border-radius:16px;padding:20px 30px;white-space:nowrap" {g(1, w=w, fx="pop")}>…trycloudflare.com<b style="color:{YEL}">/?from={n}</b></div>' for n, w in (("instagram", "इंस्टाग्राम"), ("whatsapp", "वॉट्सऐप")))}</div>
{P.show("link", 1420, 225, 400, 790, [(0, "लिंक मिल", 0, "f_a", [0, 30, 390], None)], g(0, w="लिंक मिल", fx="pop", until=1), "pho")}
{P.show("link", 1330, 225, 520, 440, [(1, None, 0, "chart", [765, 280, 480], None), (1, "कहाँ से", .6, "chart", [765, 300, 400], None)], g(1, w="बोर्ड", fx="pop"), title="on the board")}
{tag(1330, 700, "⏳ Only for a test", g(2, w="टेस्ट", fx="pop"), "", 38)}{tag(1330, 775, "Window closed, link gone", g(2, w="विंडो", fx="pop"), "", 38)}{tag(1330, 850, "✅ Send the form (8501)", g(2, w="फ़ॉर्म का", fx="pop"), "b", 38)}{tag(1330, 925, "⛔ Never the board (8502)", g(2, w="बोर्ड का", fx="pop"), "", 38)}</section>""")

# 10 ---- a new client
CT = [l for l in (PRO / "client.toml").read_text(encoding="utf-8").replace("Demo Kapda Ghar", "Demo Mithai Ghar").replace("clothing shop", "sweet shop").replace('"clothes"', '"sweets"').replace("For example: 5 cotton kurtas for a wedding on 20 February", "For example: 20 boxes of kaju katli …").split("\n") if l and not l.startswith("#")][:7]
S.append(f"""<section class="scene" data-scene="client">{ch("MAKE IT YOUR OWN", "A new client is one file")}
{card(70, 240, 1180, 130, '<h3 style="font-size:42px">📁 lead-desk → 📁 lead-desk-mithai</h3>', g(0, w="फ़ोल्डर", fx="pop"), "padding:40px 46px")}{tag(860, 278, "a clean copy for each shop", g(0, w="डेटा", fx="pop"), "", 28)}
{editor(70, 400, 1180, 560, "client.toml", [(l, g(*((0, None, "एक फ़ाइल") if i == 0 else (1, None, w)))) for i, (l, w) in enumerate(zip(CT, ("नाम", "बेचती", "बेचती", "उदाहरण", "जवाब", "जवाब", "जवाब")))], 31)}
{tag(90, 985, "👀 Let the owner read the reply once", g(1, w="पढ़वा", fx="pop"), "b", 36)}
{P.show("client", 1380, 215, 400, 800, [(0, None, 0, "f_a", [0, 30, 390], None)], g(0, .1, fx="pop", until=2), "pho")}{tag(1290, 540, "the old shop", g(0, w="नया क्लाइंट", fx="pop", until=2), "", 34)}
{P.show("client", 1380, 215, 400, 800, [(2, None, 0, "g_a", [0, 30, 390], None)] + P.typing(2, "कबीर", 0, "g_n", .16) + P.typing(2, "कबीर", .6, "g_m", .1) + P.typing(2, "पचास", 0, "g_w", .12) + [(2, "माँगी", .6, "g_z", None, None)], g(2, .05, fx="pop"), "pho")}
{P.show("client", 70, 400, 1180, 560, [(2, None, 0, "board_b", [60, 90, 760], None)], g(2, w="इसी दुकान", fx="pop"), title="the board of the sweet shop")}</section>""")

# 11 ---- the demo
qs = lambda i, t, p, w: card(970, 250 + i * 180, 880, 160, f'<div style="display:flex;gap:30px;align-items:center"><span style="flex:none;width:84px;height:84px;border-radius:50%;background:{YEL};color:#10253f;font:900 46px/84px Inter;text-align:center">{i + 1}</span><div><h3 style="font-size:38px">{t}</h3><p style="font-size:30px;margin-top:6px">{p}</p></div></div>', g(1, w=w, fx="pop"), "padding:36px 40px")
S.append(f"""<section class="scene" data-scene="show">{ch("FOR FREELANCERS", "A demo in five minutes")}
{P.show("show", 90, 225, 390, 770, [(0, None, 0, "f_a", [0, 30, 390], None), (0, "सवाल", 0, "f_w18", None, None), (0, "लैपटॉप", 0, "f_z", None, None)], g(0, .05, fx="pop"), "pho")}
{"".join(f'<div style="position:absolute;left:520px;top:{250 + i * 180}px;width:410px;height:160px;border-radius:18px;background:#192c4b;padding:28px 30px;box-sizing:border-box;font:700 30px/1.3 Inter" {g(0, w=w, fx="pop")}><span style="color:{YEL}">{m}</span><br>{t}</div>' for i, (m, t, w) in enumerate((("Minute 1", "the link on his phone", "फ़ोन पर"), ("Minute 2", "his own daily question", "सवाल"), ("Rule", "invented names only", "बनावटी"), ("Minute 3 to 5", "the board on your laptop", "लैपटॉप"))))}
{qs(0, "Where do enquiries come from?", "each place gets its own link", "कहाँ-कहाँ")}{qs(1, "Who answers today, and when?", "the text of the instant reply", "कौन")}{qs(2, "How many get lost in a week?", "count now, and again after 2 weeks", "कितनी")}{tag(990, 830, "This number shows if it helped", g(1, w="फ़र्क़", fx="pop"), "", 42)}</section>""")

# 12 ---- agree
need = lambda i, e, t, w: f'<div style="position:absolute;left:{70 + i * 450}px;top:250px;width:420px;height:300px;border-radius:20px;background:#192c4b;padding:36px;box-sizing:border-box" {g(0, w=w, fx="pop")}><div style="font-size:84px;line-height:1">{e}</div><div style="font:800 38px/1.25 Inter;margin-top:26px">{t}</div></div>'
S.append(f"""<section class="scene" data-scene="agree">{ch("BE HONEST", "Today it is a sample. A real shop needs more")}
{need(0, "🔗", "a permanent link", "पक्का")}{need(1, "🖥️", "a computer that is always on", "कंप्यूटर")}{need(2, "🤖", "a check against robots", "रोबोट")}{need(3, "🔐", "a login for the board", "लॉगिन")}
<div style="position:absolute;left:70px;top:590px;width:1780px;height:420px;border-radius:14px;background:repeating-linear-gradient(#fdf8ea 0 82px,#d9e4f2 82px 85px);color:#33230f;padding:18px 50px;box-sizing:border-box;font:800 42px/85px Inter" {g(1, .1, fx="pop")}><div style="font-size:36px;color:#8a6a3a">Agree on this in writing, before you start</div><div {g(1, w="ख़र्च", fx="pop")}>☐ Who pays the monthly cost?</div><div {g(1, w="खाते", fx="pop")}>☐ Whose email account sends the reply?</div><div {g(1, w="डेटा", fx="pop")}>☐ Who sees the customers' data, and when is it deleted?</div><div style="position:absolute;left:1130px;top:188px" {g(1, w="ठीक", fx="pop")}>☐ Who repairs it?</div></div></section>""")

# 13 ---- cinematic
S.append(f"""<section class="scene" data-scene="demo">{V2CSS}{prog(None, (1, 2, 3, 4))}{ch("ONE NIGHT", "At the harbour")}
<div class="cine" data-live="lcine" style="background:#0c2348">{sky()}<div class="st3"><div class="w3">{WORLD.replace("lg\"", "lgd\"").replace("#lg)", "#lgd)").replace("bg1", "bgd")}</div></div><div class="capt" style="z-index:32"><b>01</b><span></span></div></div></section>""")


# 14 ---- what you can do now
S.append(f"""<section class="scene" data-scene="recap">{prog(None, (1, 2, 3, 4))}{ch("WHAT YOU HAVE BUILT", "You can do this now")}
{P.show("recap", 70, 235, 560, 560, [(0, None, 0, "f_z", [0, 90, 390], None)], g(0, w="फ़ॉर्म", fx="pop"), title="the form", wide=(390, 780))}{P.show("recap", 670, 235, 560, 560, [(0, None, 0, "board_done", [60, 250, 400], None)], g(0, w="ए-आई", fx="pop"), title="the AI")}{P.show("recap", 1270, 235, 580, 560, [(0, None, 0, "change_b", [320, LE[1] - 160, 420], None)], g(0, w="बोर्ड", fx="pop"), title="a person decides")}
{"".join(f'<div style="position:absolute;left:{70 + i * 600}px;top:840px;width:560px;height:150px;border-radius:20px;background:#192c4b;box-shadow:inset 0 0 0 3px {YEL};font:800 42px/150px Inter;text-align:center" {g(1, w=w, fx="pop")}>{t}</div>' for i, (t, w) in enumerate((("📚 a coaching centre", "कोचिंग"), ("💇 a salon", "सलून"), ("🍬 a sweet shop", "मिठाई"))))}{tag(520, 1012, "🧭 and explain why each step is there", g(1, w="समझा", fx="pop"), "b", 38)}</section>""")

# 15 ---- repo
S.append(f"""<section class="scene" data-scene="repo">{ch("THE CODE", "Free on GitHub")}
<div class="gh" style="left:70px;top:250px;width:1060px;height:560px" {g(0, fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} projects / <b>lead-desk</b></div>{"".join(f'<div class="row" style="display:flex;justify-content:space-between;padding:17px 28px;border-top:1px solid #30363d;font:600 32px JB;color:#e6edf3" {g(0, w=w, fx="pop")}><span>📄 {n}</span><span style="font:500 29px Inter;color:#9fb3cf">{t}</span></div>' for n, t, w in (("form.py", "for the customer", "पूरा"), ("board.py", "for the shop", "पूरा"), ("client.toml", "the one file to change", "कोड"), ("practice.py", "30 invented enquiries", "नमूना"), ("remind.py", "the morning list", "सारे टेस्ट"), ("README.md", "every step in words", "लिंक")))}</div>
{card(1170, 250, 680, 560, f'<div style="font-size:110px;line-height:1">🔑</div><h3 style="font-size:46px;margin-top:26px">The email password</h3><p style="font-size:36px;line-height:1.45;margin-top:18px">goes into {mono("secrets.toml")}.<br><b style="color:#ff8f8f" {g(0, w="कभी मत", fx="pop")}>This file never goes to GitHub.</b></p>', g(0, w="पासवर्ड", fx="pop"), "padding:52px 50px")}</section>""")

# 16 ---- challenge
S.append(f"""<section class="scene" data-scene="challenge">{ch("YOUR TURN · 15 MINUTES", "One shop near you")}
{card(70, 250, 1140, 240, f'<h3 style="font-size:52px">1 · Change {mono("client.toml")}</h3><p style="font-size:40px;margin-top:16px">its name and its reply<span {g(0, w="अभ्यास", fx="pop")}>. Only for practice</span></p>', g(0, w="टॉमल", fx="pop"), "padding:54px 52px")}{card(70, 520, 1140, 240, '<h3 style="font-size:52px">2 · Ask ten questions</h3><p style="font-size:40px;margin-top:16px">like its customers would</p>', g(0, w="दस सवाल", fx="pop"), "padding:54px 52px")}{card(70, 790, 1140, 210, '<h3 style="font-size:52px">💬 ? / 10 right, and which shop?</h3>', g(1, w="कितने", fx="pop"), "padding:70px 52px")}
{P.show("challenge", 1340, 225, 400, 790, [(0, None, 0, "g_a", [0, 30, 390], None), (0, "दस सवाल", 0, "g_w18", None, None)], g(0, .1, fx="pop"), "pho")}</section>""")
S.append(f"""<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:280px;width:1660px;font-size:80px" {g(0, w="पहले जवाब")}>“Answer the customer first.</div><div class="quote" style="left:130px;top:430px;width:1660px;color:#ffd43b;font-size:80px" {g(0, w="बाद में")}>Think later.”</div>
{card(130, 770, 1000, 150, '<p style="margin:0">Ideas for later</p><h3>A customer diary for the same shop</h3>', g(1, .1, fx="pop"), "padding:22px 30px")}<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div></section>""")

JS = SCRJS + "(function(){" + HARJS + r"""
const cl=(x)=>Math.max(0,Math.min(1,x)),eo=(x)=>1-Math.pow(1-cl(x),3),io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},sm=(a,b,x)=>cl((x-a)/(b-a));
const back=(x)=>{x=cl(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const cam=(K,t)=>{let c=K[0][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];c={};for(const k in A)c[k]=A[k]+(B[k]-A[k])*u;}if(t>=K[K.length-1][0])c=K[K.length-1][1];return c;};
const place=(w,c,t)=>{const q=Math.sin(t*.7)*.5;w.style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+q*.3}deg) rotateY(${c.yaw+q}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;};
const cap=(e,list,at,t,on)=>{let i=0;at.forEach((x,k)=>{if(t>=x)i=k});e.querySelector('b').textContent='0'+(i+1);e.querySelector('span').textContent=list[i];const q=t-at[i];e.style.opacity=on*cl(q/.35);e.style.transform=`translateX(${(1-eo(q/.5))*-30}px)`;};
const V=(x,y,z,d,yaw,pitch)=>({x,y,z,d,yaw,pitch}),LX=-1000,LY=150,LZ=-200;
// B = one line per boat: where it comes from, where it stops, when it starts, when the light answers, when the tug gives it a colour
function world(el,t,B,tugs,day){
 el.querySelectorAll('.wv').forEach(w=>{const i=+w.dataset.i;w.style.transform=`translate3d(${-((t*(26+i*16))%260)*(i%2?-1:1)}px,${+w.dataset.y+Math.sin(t*1.1+i)*5}px,${w.dataset.z}px)`;});
 el.querySelector('.lhp').style.transform=`translate3d(${LX}px,${LY}px,${LZ}px)`;el.querySelector('.dawn').style.opacity=day;
 let aim=null,power=0;
 el.querySelectorAll('.bt').forEach((b,i)=>{const p=B[i];if(!p){b.style.opacity=0;return;}const u=io(cl((t-p.from)/(p.len||3))),[y,r]=bob(t,i*1.9),x=p.x0+(p.x1-p.x0)*u;b.style.opacity=sm(p.from,p.from+.4,t);b.style.transform=`translate3d(${x}px,${p.y+y}px,${p.z}px)`;b.querySelector('.rl').style.transform=`rotate(${r}deg)`;
  sail(b,b.dataset.h,sm(p.heat,p.heat+.6,t));const m=b.querySelector('.msgc'),v=back(sm(p.msg,p.msg+.4,t));m.style.opacity=sm(p.msg,p.msg+.15,t)*(1-sm(p.msgEnd,p.msgEnd+.3,t));m.style.transform=`translate(-50%,0) scale(${.7+.3*v})`;
  const w=sm(p.light-.25,p.light,t)*(1-sm(p.light+1.5,p.light+2.1,t));if(w>power){power=w;aim=[x,p.y-150];}});
 const bm=el.querySelector('.bm1'),idle=aim?0:1,ang=aim?Math.atan2(aim[1]-(LY-622),aim[0]-LX):Math.sin(t*.55)*.5+.12;bm.style.transform=`translate3d(${LX}px,${LY-622}px,${LZ+4}px) rotate(${ang}rad)`;bm.style.opacity=(aim?.35+.65*power:.32)*(1-day*.85);
 el.querySelectorAll('.glow').forEach(g=>g.setAttribute('r',170+90*power));
 const g=el.querySelector('.tgb');let k=0;tugs.forEach((q,i)=>{if(t>=q[0])k=i;});const a=tugs[k],n=tugs[k+1]||a,u=n===a?0:io((t-a[0])/(n[0]-a[0])),[y,r]=bob(t,4.4);g.style.transform=`translate3d(${a[1]+(n[1]-a[1])*u}px,${a[2]+(n[2]-a[2])*u+y-24}px,-60px) rotate(${r}deg)`;tugLife(g,t,u>0&&u<1);}
window.LIVE.lbob=function(el,t){const [y,r]=bob(t,el.parentNode.offsetLeft*.7);el.style.transform=`translateY(${y}px) rotate(${r}deg)`;};
window.LIVE.ltug=function(el,t){const [y,r]=bob(t,2);el.style.transform=`translateY(${y}px) rotate(${r}deg)`;tugLife(el,t,1);};
window.LIVE.lrace=function(el,t,s){const st=s.steps,L=s.lens,q=(x)=>el.querySelector(x),a=st[0]+L[0]*.32,u=cl((t-a)/3.5),b=st[1]+L[1]*.18,w=cl((t-b)/.1);q('.r1').style.width=u*1420+'px';q('.t1').textContent=(u*3.5).toFixed(1)+' s';q('.r2').style.width=w*1420*.0286+20*w+'px';q('.t2').textContent=(w*.1).toFixed(1)+' s';};
const pop=(x,on,off,t)=>{const v=back(sm(on,on+.45,t));x.style.opacity=sm(on,on+.15,t)*(1-sm(off,off+.25,t));x.style.transform=`scale(${.7+.3*v})`;x.style.transformOrigin='100% 0';};
window.LIVE.lhook=function(el,t,s){
 const st=s.steps,L=s.lens,q=(x)=>el.querySelector(x),a=st[0],b=st[1],c=st[2],E=1e3,day=io(sm(c+L[2]*.36,c+L[2]*.56,t)),hit=a+L[0]*.72;
 const B=[{x0:900,x1:-120,y:170,z:-196,from:0,len:2.6,msg:.5,msgEnd:b+1,light:hit,heat:c+1.1},{x0:1500,x1:560,y:176,z:-150,from:b+.2,len:3,msg:b+1.4,msgEnd:c-.3,light:b+2.2,heat:c+1.7},{x0:1900,x1:1120,y:165,z:-240,from:b+1.2,len:3,msg:E,msgEnd:E,light:b+3.8,heat:c+2.3}];
 world(el,t,B,[[0,2300,200,120],[c-1.4,2300,200,120],[c+.9,150,215,60],[c+1.5,820,215,60],[c+2.1,1380,215,60],[c+3.2,1700,225,100],[c+5,1900,225,100]],day);
 q('.clk').textContent=day>.5?'8:00 AM':'11:00 PM';q('.clk').style.opacity=1-sm(b,b+.3,t)+sm(c+L[2]*.3,c+L[2]*.34,t)*0;
 pop(q('.env2'),hit+.1,c-.2,t);pop(q('.lst'),c+L[2]*.5,c+L[2]+3,t);
 place(q('.w3'),cam([[0,V(-560,-170,-200,330,-13,-2)],[hit,V(-420,-190,-200,160,-6,-1)],[b+.4,V(-330,-190,-200,120,-2,-1)],[c-.2,V(150,-140,-200,420,8,-2)],[c+2.6,V(520,-60,-150,120,12,-3)],[c+L[2]*.45,V(-60,-150,-200,1150,-5,-3)],[s.dur+1,V(-60,-160,-200,1000,5,-4)]],t),t);
 cap(q('.hcap'),['A customer, at night','The light answers','The AI finds the buyers','The morning list'],[.3,hit,c+.1,c+L[2]*.4],t,1-sm(c+L[2]*.72,c+L[2]*.76,t));
 el.querySelectorAll('.hchips .chip').forEach((x,i)=>{const at=c+L[2]*[.76,.82,.9][i],v=back(sm(at,at+.4,t));x.style.opacity=sm(at,at+.2,t);x.style.transform=`translateY(${(1-v)*40}px)`;});
};
window.LIVE.lcine=function(el,t,s){
 const st=s.steps,L=s.lens,on=sm(.05,.7,t),q=(x)=>el.querySelector(x),a=st[1],b=st[2],c=st[3],d=st[4],E=1e3;el.style.opacity=on;
 const B=[{x0:1300,x1:-80,y:170,z:-196,from:-1,len:3.4,msg:E,msgEnd:E,light:a+.5,heat:b+.6},{x0:1700,x1:420,y:176,z:-150,from:-.4,len:3.6,msg:E,msgEnd:E,light:a+1.3,heat:b+1.2},{x0:2100,x1:930,y:165,z:-240,from:.2,len:3.6,msg:E,msgEnd:E,light:a+2,heat:b+1.8},{x0:2500,x1:180,y:120,z:-640,from:.4,len:4.4,msg:E,msgEnd:E,light:E,heat:b+2.4},{x0:2700,x1:760,y:122,z:-700,from:.8,len:4.6,msg:E,msgEnd:E,light:E,heat:b+2.7}];
 world(el,t,B,[[0,2300,210,120],[b-.6,2000,210,60],[b+.4,130,215,60],[b+1.1,700,215,60],[b+1.8,1180,215,60],[b+2.8,1560,220,60]],io(sm(d-.3,d+1.2,t)));
 place(q('.w3'),cam([[0,V(700,-120,-200,120,20,-5)],[a-.3,V(520,-150,-200,160,12,-3)],[a+.7,V(-560,-330,-200,-20,-14,6)],[b-.2,V(-420,-300,-200,60,-8,4)],[b+.7,V(180,-30,-200,60,-6,-2)],[c-.2,V(900,-40,-200,120,10,-3)],[c+1,V(330,-60,-300,760,0,-9)],[d-.1,V(300,-80,-300,700,-3,-8)],[d+1,V(-60,-60,-200,60,-10,-2)],[s.dur+.5,V(-90,-60,-200,-40,-4,-2)]],t),t);
 cap(q('.capt'),['Enquiries in the dark','The lighthouse answers','Red, orange, blue','Nobody is lost','Morning: hot first'],[.3,a,b,c,d+.2],t,on);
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
(HERE / "templates" / "pfa_lead_form.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S))
