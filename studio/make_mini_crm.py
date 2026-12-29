#!/usr/bin/env python3
"""Builds templates/pfa_mini_crm.html. World: a small model railway. A train is an open order, a coach is a customer's card, the signal is the next step, the last station is SOLD.
Every number on the screen comes from projects/mini-crm (practice data, tests/first_try.json, tests/real_run.json)."""
import html
import json
import re
import sys
import tempfile
from pathlib import Path

from railway import COL, RAILCSS, RAILJS, coach, engine, land, rails, signal, sky, station

HERE = Path(__file__).resolve().parent
PRO = HERE.parent / "projects/mini-crm"

src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, ch, g, typed, icon = (NS[k] for k in ("CSS", "ch", "g", "typed", "icon"))
editor = lambda x, y, w, h, name, lines, size=27: NS["editor"](x, y, w, h, name, lines).replace('class="body"', f'class="body" style="font-size:{size}px;line-height:1.62"')
INTRO, V2CSS, LIVEJS, HOOK_CSS = (NS[k] for k in ("INTRO", "V2CSS", "LIVEJS", "HOOK_CSS"))
SPEC = json.loads((HERE / "specs/pfa_mini_crm.json").read_text(encoding="utf-8"))
SAY = {s["id"]: s["say"] for s in SPEC["scenes"]}
val = lambda x: x if isinstance(x, str) else next(iter(x.values()))

sys.path.insert(0, str(PRO))
import crm  # noqa: E402
import practice  # noqa: E402

DB = crm.connect(Path(tempfile.mkdtemp()) / "shop.db")
practice.fill(DB)
TODAY, NUM = crm.today(DB), crm.numbers(DB)
assert (len(TODAY), NUM["late"], sum(NUM["stages"][s][0] for s in crm.OPEN), NUM["stages"]["price"][1]) == (7, 4, 9, 3650000)
neha = next(d for d in TODAY if d["name"] == "Neha Gupta")
assert neha["value"] == 1450000 and neha["next_on"] == str(crm.in_days(-5))
TRY = json.loads((PRO / "tests/first_try.json").read_text(encoding="utf-8"))["briefs"]
POOJA = next(b for b in TRY if b["name"] == "Pooja Shaw")["raw"]["care"]
RUN = json.loads((PRO / "tests/real_run.json").read_text(encoding="utf-8"))["stories"]
HIT = sum(n in s["ai"] for s in RUN for n in s["ours"])
assert (HIT, len(RUN), sum(len(s["ours"]) for s in RUN)) == (12, 8, 16) and POOJA.startswith("Do not send photos")
sys.path.insert(0, str(PRO / "tests"))
from long_stories import STORIES  # noqa: E402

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
MID = "chahiye"


def prog(on=None, done=()):
    names = ["1 Tables", "2 One rule", "3 Today", "4 One card", "5 AI points"]
    return '<div class="prog">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


at = lambda x, y, z, body, cls="", more="": f'<div class="h12 {cls}" {more} style="transform:translate3d({x}px,{y}px,{z}px)">{body}</div>'
# a small window on the model railway, for the flat scenes. The rail is 64 px above the lower edge.
scenic = lambda x, y, w, h, body, a, what="lidle", night="": f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:20px;overflow:hidden;background:{"linear-gradient(#070d24,#16305f 62%,#31598f)" if night else "linear-gradient(#5db4ee,#cfeaf8 70%)"}" {a}><div data-live="{what}" style="position:absolute;inset:0"><div style="position:absolute;left:0;right:0;bottom:0;height:96px;background:{"#24503a" if night else "#78bd7e"}"></div><div style="position:absolute;left:{w // 2}px;bottom:64px">{rails(w + 200)}</div><div style="position:absolute;left:0;bottom:64px">{body}</div></div></div>'
put = lambda x, body, cls="", more="": f'<div class="{cls}" {more} style="position:absolute;left:{x}px;top:0">{body}</div>'
ASHA = [("blue", "Asha Sen", "9000000001"), ("orange", "Asha S", "asha@example.com"), ("purple", "Asha Sen", "phone and email")]
WORLD = f'''{land()}{at(0, 111, -600, rails())}{at(0, 171, -40, rails())}{at(-1250, 164, -58, station("TALKING", 1.1))}{at(700, 164, -58, station("PRICE GIVEN", 1.1))}{at(2500, 164, -58, station("SOLD", 1.25))}
{at(1240, 168, -20, signal(1.05, "sgn sga"))}{"".join(at(0, 111, -596, coach(1, *c), "ash", f'data-i="{i}"') for i, c in enumerate(ASHA))}{at(0, 111, -596, engine(1, "green"), "ase")}
{at(0, 171, -36, coach(1, "red", "Neha Gupta", crm.rupees(neha["value"])) + '<div style="position:absolute;left:390px">' + engine(1, "red") + "</div>", "nht")}{at(0, 171, -36, coach(1, "teal", "Ravi Das", "₹9,200") + '<div style="position:absolute;left:390px">' + engine(1, "orange") + "</div>", "rvt")}'''
flag = lambda cls, t, s: f'<div class="h12 {cls}"><div class="note" style="top:-320px">{t}<small>{s}</small></div></div>'

# 1 ---- cold open
S.append(f"""<section class="scene" data-scene="hook">{RAILCSS}{V2CSS}{HOOK_CSS}
<div class="hk" data-live="lhook" style="background:#5db4ee">{sky()}<div class="st3"><div class="w3">{WORLD}{flag("fl0", "No date. No reminder.", "price given, then nothing")}{"".join(flag(f"fa{i}", "?", "") for i in range(3))}</div></div>
<div class="dayc" style="position:absolute;right:80px;top:60px;font:900 84px JB;color:#fff;text-shadow:0 4px 24px #000c">Day 1</div>
<div class="lst" style="position:absolute;right:80px;top:60px;opacity:0"><div class="ui" style="position:relative;width:680px;padding:30px 36px"><div style="font:800 40px Inter;margin-bottom:14px">To do today</div>{"".join(f'<div style="display:flex;justify-content:space-between;font:600 32px/1.7 Inter;white-space:nowrap"><span>🔴 {n}</span><span style="color:#51617a">{t}</span></div>' for n, t in (("Neha Gupta", "Ask about the advance"), ("Asha Sen", "Ask if the price is fine")))}</div></div>
<div class="hcap"><b>01</b><span></span></div>
<div class="hchips"><div class="chip y"><span class="ic">🐍</span>Python</div><div class="chip"><span class="ic">🗃️</span>SQLite, one file</div><div class="chip y"><span class="ic">0</span>Free</div></div></div></section>""")
S.append(INTRO)

# 2 ---- how an order gets lost
S.append(f"""<section class="scene" data-scene="lost">{ch("THE PROBLEM", "How does an order get lost?")}
<div class="bub" style="left:70px;top:270px" {g(0, w="ग्राहक", fx="pop")}>“I will think about it.”<small>the customer</small></div><div class="bub" style="left:640px;top:480px;background:#10253f;color:#fff" {g(0, w="ठीक है", fx="pop")}>“OK.”<small style="color:#a9bdd8">you</small></div>
{card(70, 700, 860, 300, f'<h3 style="font-size:44px">Neha, 6 pagdi and a sherwani</h3><p style="font-size:36px;line-height:1.75;margin-top:18px">Price given: <b>{crm.rupees(neha["value"])}</b><br>Next talk: <b style="color:{RED}" {g(1, w="तारीख़", fx="pop")}>nobody wrote a day</b></p>', g(0, w="रुक जाती", fx="pop"), "padding:44px 50px")}
{scenic(980, 270, 870, 730, put(250, coach(.95, "red", "Neha Gupta", crm.rupees(neha["value"]))) + put(620, engine(.95, "red")) + put(800, signal(1.0, "sgn")), g(1, w="गाड़ी", fx="pop"), night=1)}</section>""")

# 3 ---- what a CRM is
ask = lambda i, q, t, w, c: card(70 + i * 452, 260, 420, 330, f'<div style="font:900 46px Inter;color:{c}">{q}</div><p style="font-size:35px;line-height:1.35;margin-top:26px;color:#eef3fb">{t}</p>', g(0, w=w, fx="pop"), "padding:46px 40px")
S.append(f"""<section class="scene" data-scene="what">{ch("THE FIX", "CRM: a diary of your customers")}
<div style="position:absolute;left:880px;top:148px;font:800 44px Inter;white-space:nowrap" ><span style="color:{YEL}" {g(0, w="कस्टमर", fx="pop")}>Customer</span> <span style="color:#7ee7ff" {g(0, w="रिलेशनशिप", fx="pop")}>Relationship</span> <span style="color:{GRN}" {g(0, w="मैनेजमेंट", fx="pop")}>Management</span></div>
{ask(0, "Who?", "Asha Sen<br>9000000001", "कौन है", "#7ee7ff")}{ask(1, "Wants what?", "5 cotton kurta, a wedding on 20 February", "क्या चाहिए", YEL)}{ask(2, "Said what?", "Likes the yellow one. Only pure cotton", "क्या बात", "#ff9ec4")}{ask(3, "What is next?", "Ask if the price is fine, on Sunday", "आगे क्या", GRN)}
<div style="position:absolute;left:70px;top:650px;width:1776px;display:grid;grid-template-columns:repeat(4,1fr);gap:20px">{"".join(f'<div style="height:130px;border-radius:18px;padding:0 30px;display:flex;align-items:center;gap:20px;font:800 36px/1.15 Inter;background:{b};color:{c}" {g(1, w=w, fx="pop", d=d)}><b style="font:800 30px JB;opacity:.7">{n}</b>{t}</div>' for n, t, b, c, w, d in (("1", "Lead form", "#192c4b", "#cfe0f5", "सीरीज़", 0), ("2", "Mini CRM", YEL, "#10253f", "दूसरा", 0), ("3", "WhatsApp bot", "#192c4b", "#cfe0f5", "दूसरा", .3), ("…", "17 parts planned", "#192c4b", "#cfe0f5", "दूसरा", .5)))}</div>
{tag(70, 850, "One made-up shop for the whole series", g(1, w="नमूना", fx="pop"), "", 38)}{tag(980, 850, "Part 2 also runs alone", g(1, w="अकेला", fx="pop"), "b", 38)}</section>""")

# 4 ---- tables
tab = lambda x, y, n, cols, a, c: f'<div style="position:absolute;left:{x}px;top:{y}px;width:560px;border-radius:18px;background:#192c4b;box-shadow:inset 0 0 0 3px {c}" {a}><div style="background:{c};color:#10253f;border-radius:18px 18px 0 0;padding:14px 30px;font:800 36px JB">{n}</div><div style="padding:20px 30px;font:600 31px/1.6 JB;color:#dbe6f5">{"<br>".join(cols)}</div></div>'
link_ = lambda x, y, w, h, a: f'<svg style="position:absolute;left:{x}px;top:{y}px;overflow:visible" width="{w}" height="{h}" {a}><path d="M0 {h}H{w // 2}V0H{w}" stroke="{YEL}" stroke-width="7" fill="none"/><circle cx="{w}" cy="0" r="11" fill="{YEL}"/><circle cx="0" cy="{h}" r="11" fill="{YEL}"/></svg>'
STG = ["New", "Talking", "Price given", "Sold", "Not now"]
assert list(crm.STAGES.values()) == STG
S.append(f"""<section class="scene" data-scene="tables">{prog(1)}{ch("STEP 1", "One file, four main tables")}
{tab(70, 260, "customers", ["name", "phone, email"], g(0, w="कस्टमर्स", fx="pop"), "#7ee7ff")}{tab(680, 260, "activities", ["what was said", "at (day and time)"], g(0, w="ऐक्टिविटीज़", fx="pop"), "#ff9ec4")}{tab(1290, 260, "deals", ["what, price, stage", "next step, next day"], g(1, w="डील्स", fx="pop"), YEL)}{tab(1290, 560, "moves", ["old stage, new stage", "at (day and time)"], g(1, w="मूव्स", fx="pop"), GRN)}
{card(70, 560, 1170, 194, f'<div style="display:flex;align-items:center;gap:34px"><span style="font-size:88px">🗃️</span><div><h3 style="font:800 50px JB">shop.db</h3><p style="font-size:34px;margin-top:8px;color:#dbe6f5">SQLite, already inside Python</p></div></div>', g(0, w="एक ही फ़ाइल", fx="pop"), "padding:38px 50px")}
<div style="position:absolute;left:70px;top:850px;display:flex;gap:24px;align-items:center">{"".join((f'<span style="color:{YEL};font:900 46px Inter" {g(1, w=w, fx="pop")}>{"/" if i == 4 else "›"}</span>' if i else "") + f'<span style="border-radius:60px;padding:22px 42px;font:800 40px Inter;white-space:nowrap;background:{b};color:#10253f" {g(1, w=w, fx="pop")}>{t}</span>' for i, (t, w, b) in enumerate(zip(STG, ("नया", "बातचीत", "दाम", "बिक", "अभी नहीं"), ("#dbe6f5", "#7ee7ff", YEL, GRN, "#b9c7da"))))}</div></section>""")

# 5 ---- the rule
S.append(f"""<section class="scene" data-scene="rule">{prog(2, (1,))}{ch("STEP 2", "No next step? Then no save")}
<div class="ui" style="left:70px;top:250px;width:760px;height:400px;padding:26px 46px;box-sizing:border-box" {g(0, fx="pop")}><div style="font:800 38px Inter;margin-bottom:16px">After the talk with Neha</div><label>Next step</label><div class="in" {g(0, w="क़दम", fx="mark")}></div><label style="margin-top:18px">On</label><div class="in"></div><div style="margin-top:18px;display:inline-block;border-radius:12px;background:#0b7285;color:#fff;font:800 30px/62px Inter;padding:0 40px">Save the talk</div></div>
<div style="position:absolute;left:70px;top:680px;width:760px;height:110px;border-radius:16px;background:#fde8e8;color:#8f1d1d;font:700 34px/110px Inter;padding-left:46px;box-sizing:border-box" {g(0, w="सेव ही", fx="pop")}>What is the next step, and on which day?</div>
{editor(880, 250, 970, 400, "crm.py", [("CREATE TABLE deals (", g(1, .1)), ("  ...", g(1, .1)), ("  CHECK (stage IN ('won', 'lost')", g(1, w="चेक")), ("    OR (next_step IS NOT NULL", g(1, w="चेक", d=.5)), ("    AND next_on IS NOT NULL))", g(1, w="चेक", d=.9))], 35)}
{card(880, 680, 970, 110, '<h3 style="font-size:38px;white-space:nowrap">🛡️ A bug in the code? The database still says no.</h3>', g(1, w="मना", fx="pop"), "padding:34px 44px")}
{term(70, 830, 1780, 200, "python", [tl('&gt;&gt;&gt; con.execute("UPDATE deals SET next_on = NULL WHERE id = 9")', g(2, w="मिटाकर")), tl("sqlite3.IntegrityError: CHECK constraint failed: stage IN ('won', 'lost') OR (next_step IS NOT NULL …", g(2, w="चेक"), "err")], g(2, .1, fx="pop"), 28)}</section>""")

# 6 ---- after every talk
seg = lambda on, w: "".join(f'<span style="position:relative;flex:1;height:64px;border-radius:12px;background:#eef2f7;font:700 27px/64px Inter;text-align:center;color:#51617a;white-space:nowrap">{t}{f"<b style=position:absolute;inset:0;border-radius:12px;background:#0b7285;color:#fff {g(0, w=w, fx=chr(112) + chr(111) + chr(112))}>{t}</b>" if t == on else ""}</span>' for t in STG)
why = lambda i, t, n, w: f'<div style="display:flex;align-items:center;gap:24px;font:700 34px Inter;margin-top:20px" {g(1, w=w, fx="pop")}><span style="width:190px">{t}</span><span style="height:44px;width:{n * 220}px;background:{RED};border-radius:8px"></span><b>{n}</b></div>'
assert dict(NUM["lost"]) == {"price": 1, "no stock": 1}
S.append(f"""<section class="scene" data-scene="talk">{prog(2, (1,))}{ch("EVERY TIME", "After a talk, fill in three things")}
<div class="ui" style="left:70px;top:250px;width:1000px;height:640px;padding:38px 50px;box-sizing:border-box" {g(0, fx="pop")}><div style="font:800 38px Inter;margin-bottom:24px">Asha Sen · 5 cotton kurta</div><label>1 · What was said?</label><div class="in" style="height:96px;line-height:96px"><span {typed(0, w="क्या बात", n=44)}>Likes the yellow one. Only pure cotton, please</span></div><label style="margin-top:26px">2 · Where does it stand?</label><div style="display:flex;gap:12px">{seg("Price given", "कहाँ पहुँचा")}</div>
<div style="display:grid;grid-template-columns:1.6fr 1fr;gap:20px;margin-top:32px"><div><label>3 · Next step</label><div class="in"><span {g(0, w="अगला")}>Ask if the price is fine</span></div></div><div><label>On</label><div class="in"><span {g(0, w="किस दिन")}>2026/12/27</span></div></div></div><div style="margin-top:34px;display:inline-block;border-radius:12px;background:#0b7285;color:#fff;font:800 30px/62px Inter;padding:0 40px">Save the talk</div></div>
{card(1120, 250, 730, 190, two("🏁 Sold?", "then it needs a price", f"font-size:46px;color:{GRN}", 36), g(1, w="दाम होना", fx="pop"), "padding:42px 50px")}{card(1120, 465, 730, 190, two("⏸️ Not now?", "then write the reason", f"font-size:46px;color:{YEL}", 36), g(1, w="नहीं बिका", fx="pop"), "padding:42px 50px")}
{card(1120, 680, 730, 210, why(0, "price", 1, "वजहों") + why(1, "no stock", 1, "वजहों"), g(1, w="वजहों", fx="pop"), "padding:28px 50px")}{tag(70, 930, "All of it is saved together, or nothing is saved", g(1, w="पता चले", fx="pop"), "b", 38)}</section>""")

# 7 ---- the list of today
ago = lambda d: (lambda n: "today" if n == 0 else f"{n} days late")((crm.date.today() - crm.date.fromisoformat(d["next_on"])).days)
trow = lambda i, d: f'<div style="position:relative;display:grid;grid-template-columns:56px 270px 1fr 160px 190px;align-items:center;height:84px;border-top:2px solid #dfe6ef;font:600 31px Inter;white-space:nowrap" {g(0, w="सात", fx="pop", d=round(i * .12, 2))}>{f"<i style=position:absolute;inset:4px_-16px;border-radius:14px;background:#ffd43b66 {g(1, w=chr(0x928) + chr(0x947) + chr(0x939) + chr(0x93e))}></i>".replace("4px_-16px", "&quot;4px -16px&quot;").replace("style=position:absolute;inset:&quot;4px -16px&quot;;border-radius:14px;background:#ffd43b66", "style=&quot;position:absolute;inset:4px -16px;border-radius:14px;background:#ffd43b66&quot;").replace("&quot;", chr(34)) if d["name"] == "Neha Gupta" else ""}<span style="position:relative">{"🔴" if d["next_on"] < str(crm.date.today()) else "🟢"}</span><b style="position:relative">{d["name"]}</b><span style="position:relative;color:#34435a">{d["next_step"]}</span><span style="position:relative">{crm.rupees(d["value"]) if d["value"] else "–"}</span><span style="position:relative;color:{"#b3261e" if d["next_on"] < str(crm.date.today()) else "#1f8a4c"}">{ago(d)}</span></div>'
S.append(f"""<section class="scene" data-scene="today">{prog(3, (1, 2))}{ch("STEP 3", "Who is waiting for you today?")}
<div class="ui" style="left:70px;top:250px;width:1280px;height:700px;padding:26px 44px;box-sizing:border-box" {g(0, fx="pop")}><div style="font:800 36px Inter;margin-bottom:16px">Today</div>{"".join(trow(i, d) for i, d in enumerate(TODAY))}</div>
{card(1400, 250, 450, 220, f'<div style="font:900 110px/1 Inter Display,Inter;color:{YEL}">{len(TODAY)}</div><p style="font-size:34px;margin-top:8px">to do today</p>', g(0, w="सात", fx="pop"), "padding:34px 44px")}{card(1400, 490, 450, 220, f'<div style="font:900 110px/1 Inter Display,Inter;color:{RED}">{NUM["late"]}</div><p style="font-size:34px;margin-top:8px">late</p>', g(0, w="चार", fx="pop"), "padding:34px 44px")}{card(1400, 730, 450, 220, two("Longest wait", f'always on top<br><span style="color:#9fb3cf" {g(1, w="जब तक", fx="pop")}>until you act</span>', f"font-size:44px;color:{GRN}", 36), g(1, w="छिप", fx="pop"), "padding:36px 44px")}</section>""")

# 8 ---- three cards
mini3 = "".join(put(300 + i * 590, coach(.98, *c)) for i, c in enumerate(ASHA))
S.append(f"""<section class="scene" data-scene="cards">{prog(4, (1, 2, 3))}{ch("STEP 4", "Three cards, but one Asha")}
{scenic(70, 250, 1780, 340, "".join(f'<div {g(0, w=w, fx="pop")}>{put(300 + i * 590, coach(.98, *c))}</div>' for i, (c, w) in enumerate(zip(ASHA, ("फ़ोन नंबर", "ईमेल", "दोनों")))), g(0, .1, fx="pop"))}
{tag(70, 625, "For the computer: three different people", g(0, w="तीन अलग", fx="pop"), "", 40)}
<div class="ui" style="left:70px;top:730px;width:1060px;height:290px;padding:34px 46px;box-sizing:border-box" {g(1, .1, fx="pop")}><div style="font:600 27px Inter;color:#51617a;white-space:nowrap">The same <b style="color:#b3261e" {g(1, w="नंबर", fx="mark")}>phone number</b>. Ask the customer when you are not sure.</div><div style="font:700 34px/1.55 Inter;margin-top:14px">Asha Sen · 9000000001 · no email<br>Asha Sen · 9000000001 · asha@example.com</div><div style="display:flex;gap:22px;margin-top:18px">{"".join(f'<span style="border:3px solid #c3cfde;border-radius:12px;padding:12px 30px;font:700 28px Inter">{t}</span>' for t in ("One person: join", "Two people"))}</div></div>
{card(1180, 730, 670, 290, two("The computer asks", "you decide", f"font-size:52px;color:{GRN}", 42), g(1, w="पूछता", fx="pop"), "padding:80px 56px")}</section>""")

# 9 ---- a family
fam = lambda x, col, n, t, w: f'<div class="ui" style="left:{x}px;top:250px;width:560px;height:330px;padding:40px 46px;box-sizing:border-box;border-top:14px solid {COL[col][0]}" {g(0, w=w, fx="pop")}><div style="font:800 46px Inter">{n}</div><div style="font:700 36px JB;margin-top:18px;color:#b3261e">9000000005</div><div style="font:600 32px/1.4 Inter;margin-top:22px;color:#51617a">{t}</div></div>'
S.append(f"""<section class="scene" data-scene="family">{prog(4, (1, 2, 3))}{ch("WHY ASK?", "One phone, two people")}
{fam(70, "teal", "Sunita Devi", "asked for a cotton saree", "सुनीता")}{fam(670, "green", "Rakesh Devi", "wants 2 formal shirts", "राकेश")}
<div style="position:absolute;left:1280px;top:250px;width:570px;height:330px;border-radius:20px;background:#3a1c26;box-shadow:inset 0 0 0 3px {RED};padding:44px 46px;box-sizing:border-box" {g(0, w="अपने-आप", fx="pop")}><div style="font:800 44px/1.2 Inter;color:{RED}">❌ Joined by itself</div><p style="margin:20px 0 0;font:500 35px/1.4 Inter;color:#f4dfe3">His shirts land in her story. She gets his call.</p></div>
<div style="position:absolute;left:70px;top:620px;display:flex;gap:30px" {g(1, .1, fx="pop")}><span style="border-radius:20px;background:#22365a;color:#9fb3cf;padding:36px 60px;font:800 46px Inter">One person: join</span><span style="border-radius:20px;background:#fff;color:#10253f;padding:36px 60px;font:800 46px Inter;box-shadow:0 0 0 8px {GRN}" {g(1, w="टू पीपल", fx="pulse")}>Two people</span></div><div style="position:absolute;left:850px;top:700px;font-size:90px" {g(1, w="टू पीपल", fx="pop")}>👆</div>
{editor(70, 830, 1160, 180, "crm.py", [("INSERT OR IGNORE INTO not_same VALUES (7, 8)", g(1, w="याद"))], 36)}{card(1280, 830, 570, 180, two("Asked once", "never again", f"font-size:46px;color:{GRN}", 36), g(1, w="दोबारा", fx="pop"), "padding:38px 46px")}</section>""")

# 10 ---- join
STORY = [("2 days ago", "Is one day enough to change the size?", "purple"), ("3 days ago", "Can I get the same kurta in size XXL?", "orange"), ("6 days ago", "Likes the yellow one. Only pure cotton", "blue"), ("8 days ago", "Wants 5 cotton kurta for a wedding", "blue")]
S.append(f"""<section class="scene" data-scene="join">{prog(4, (1, 2, 3))}{ch("STEP 4", "Join with a link. Delete nothing")}
{scenic(70, 250, 1780, 320, "".join(put(0, coach(.94, *c), "jc", f'data-i="{i}"') for i, c in enumerate(ASHA)), g(0, .1, fx="pop"), "ljoin")}
{editor(70, 610, 800, 290, "same_person", [("customer_id   main_id", g(0, w="लिंक")), ("     2     ->    1", g(0, w="लिंक", d=.4)), ("     3     ->    1", g(0, w="लिंक", d=.8))], 38)}
<div class="ui" style="left:910px;top:610px;width:940px;height:410px;padding:28px 42px;box-sizing:border-box" {g(1, w="पूरी कहानी", fx="pop")}><div style="font:800 34px Inter;margin-bottom:12px">Asha's story</div>{"".join(f'<div style="display:flex;align-items:center;gap:20px;height:74px;border-top:2px solid #dfe6ef;font:600 29px Inter;white-space:nowrap"><i style="width:16px;height:44px;border-radius:6px;background:{COL[c][0]}"></i><span style="width:150px;color:#6b7b93;font-size:25px">{d}</span>{t}</div>' for d, t, c in STORY)}</div>
<div style="position:absolute;right:90px;top:596px;border-radius:14px;background:{YEL};color:#10253f;font:800 28px Inter;padding:12px 24px;white-space:nowrap;box-shadow:0 14px 40px #0008" {g(1, w="ईमेल", fx="pop")}>✉️ new mail from asha@example.com</div>
{card(70, 920, 800, 100, f'<h3 style="font-size:35px;white-space:nowrap;color:{GRN}">↩️ Separate: as before <span {g(2, w="पहले जैसे", fx="pop")}>✅ tested</span></h3>', g(2, w="सेपरेट", fx="pop"), "padding:30px 40px")}</section>""")

# 11 ---- the AI wrote it wrong
S.append(f"""<section class="scene" data-scene="brief">{prog(5, (1, 2, 3, 4))}{ch("FIRST TRY", "We let the AI write")}
<div class="bub" style="left:920px;top:250px;font-size:60px;padding:50px 60px" {g(0, w="लंबी", fx="pop", until=1)}>A long story …<small>Who reads it all before the call?</small></div>
{card(70, 250, 800, 330, f'<h3 style="font-size:46px">🤖 Free AI, on your computer</h3><p style="font-size:36px;line-height:1.5;margin-top:22px;color:#dbe6f5">Reads the story, writes three lines:<br>what they want, what was last,<br>what to be careful about</p>', g(0, w="फ़्री ए-आई", fx="pop"), "padding:46px 50px")}
{card(920, 250, 930, 330, f'<div style="display:flex;gap:70px"><div {g(1, w="नंबर", fx="pop")}><div style="font-size:90px">✅</div><h3 style="font-size:46px;margin-top:16px;color:{GRN}">The numbers</h3><p style="font-size:34px;margin-top:8px">all in the story</p></div><div {g(1, w="मतलब", fx="pop")}><div style="font-size:90px">❌</div><h3 style="font-size:46px;margin-top:16px;color:{RED}">The meaning</h3><p style="font-size:34px;margin-top:8px">wrong in some lines</p></div></div>', g(1, .1, fx="pop"), "padding:42px 60px")}
<div class="ui" style="left:70px;top:630px;width:800px;height:270px;padding:44px 50px;box-sizing:border-box" {g(1, w="पूजा", fx="pop")}><div style="font:600 32px Inter;color:#51617a">Our plan for Pooja, 22 December</div><div style="font:800 64px Inter;margin-top:26px">Send photos</div></div>
<div style="position:absolute;left:920px;top:630px;width:930px;height:270px;border-radius:20px;background:#3a1c26;box-shadow:inset 0 0 0 4px {RED};padding:44px 50px;box-sizing:border-box" {g(1, w="बाद तक", fx="pop")}><div style="font:600 32px Inter;color:#f4b8bd">The AI wrote</div><div style="font:800 48px/1.25 Inter;margin-top:20px;color:#fff">“{html.escape(POOJA)}”</div></div>
{tag(70, 940, "14 invented customers, model qwen3.5:4b", g(1, w="नंबर", fx="pop"), "b", 34)}</section>""")

# 12 ---- now it only points
asha = STORIES[0]
got = next(s for s in RUN if s["name"] == "Asha")["ai"]
S.append(f"""<section class="scene" data-scene="points">{prog(5, (1, 2, 3, 4))}{ch("STEP 5", "Now the AI only points")}
<div class="ui" style="left:70px;top:250px;width:1060px;height:770px;padding:24px 44px;box-sizing:border-box" {g(0, .1, fx="pop")}>{"".join(f'<div style="position:relative;display:flex;align-items:center;height:71px;font:600 32px Inter;white-space:nowrap;{"border-top:2px solid #dfe6ef" if i else ""}">{f"<i style={chr(34)}position:absolute;inset:4px -18px;border-radius:14px;background:#ffd43b99{chr(34)} {g(0, w=chr(0x924) + chr(0x940) + chr(0x928) + chr(32) + chr(0x928) + chr(0x94b) + chr(0x91f), fx=chr(112) + chr(111) + chr(112), d=round(.25 * got.index(i + 1), 2))}></i>" if i + 1 in got else ""}<b style="position:relative;width:70px;font:700 30px JB;color:#6b7b93">{i + 1}</b><span style="position:relative">{html.escape(t)}</span></div>' for i, t in enumerate(asha[2]))}</div>
{card(1180, 250, 670, 180, f'<div style="font:600 32px Inter;color:#9fb3cf">The AI answers only</div><div style="font:800 62px JB;color:{YEL};margin-top:10px">{got}</div>', g(0, w="बताता", fx="pop"), "padding:32px 46px")}{card(1180, 455, 670, 160, two("Your own words", "shown exactly as you wrote them", f"font-size:42px;color:{GRN}", 33), g(0, w="शब्द", fx="pop"), "padding:32px 46px")}
{card(1180, 640, 670, 380, f'<div style="font:900 130px/1 Inter Display,Inter;letter-spacing:-5px;color:{YEL}" {g(1, w="बारह", fx="pop")}>{HIT} / 16</div><p style="font-size:35px;line-height:1.4;margin-top:20px">important notes found,<br>in 8 invented stories</p><p style="font-size:35px;margin-top:12px;color:{RED};font-weight:700" {g(1, w="छूट", fx="pop")}>{16 - HIT} missed: read the story too</p><div style="position:absolute;right:36px;top:52px;width:200px;font:700 29px/1.3 Inter;color:#9fb3cf" {g(1, w="पहले से", fx="pop")}>16 marked by us, before the AI</div>', g(1, .1, fx="pop"), "padding:40px 46px")}</section>""")

# 13 ---- money
met = lambda i, t, v: f'<div><div style="font:600 30px Inter;color:#51617a">{t}</div><div style="font:800 62px Inter;margin-top:8px;white-space:nowrap">{v}</div></div>'
S.append(f"""<section class="scene" data-scene="money">{prog(None, (1, 2, 3, 4, 5))}{ch("NUMBERS", "Python counts, in whole paise")}
<div class="ui" style="left:70px;top:250px;width:1780px;height:210px;padding:46px 60px;box-sizing:border-box;display:flex;justify-content:space-between" {g(0, fx="pop")}>{met(0, "To do today", len(TODAY))}{met(1, "Open deals", 9)}{met(2, "Prices given", crm.rupees(NUM["stages"]["price"][1]))}{met(3, "Sold", crm.rupees(NUM["stages"]["won"][1]))}</div>
{card(70, 500, 860, 220, f'<p style="margin:0;font:600 34px Inter;color:#9fb3cf">On the page</p><div style="display:flex;align-items:center;gap:36px;margin-top:20px;white-space:nowrap"><b style="font:800 58px JB">₹14,500</b><span style="color:{YEL};font:900 56px Inter">=</span><b style="font:800 58px JB;color:{GRN}">1450000</b></div>', g(0, w="पूरे पैसों", fx="pop"), "padding:36px 50px")}{card(970, 500, 880, 220, two("In shop.db", "a whole number of paise", "font-size:48px", 38), g(0, w="सेव", fx="pop"), "padding:56px 50px")}
{term(70, 760, 1780, 250, "python", [tl("&gt;&gt;&gt; 0.1 + 0.2", g(1, w="जोड़िए")), tl("0.30000000000000004", g(1, w="जवाब"), "err")], g(1, .1, fx="pop"), 50)}</section>""")

# 14 ---- cinematic
S.append(f"""<section class="scene" data-scene="demo">{V2CSS}{prog(None, (1, 2, 3, 4, 5))}{ch("ONE DAY", "On the railway")}
<div class="cine" data-live="lcine" style="background:#5db4ee">{sky()}<div class="st3"><div class="w3">{WORLD}{flag("fd0", "Ask about the advance", "today")}{flag("fd1", "Show the sample", "today")}</div></div><div class="capt" style="z-index:32"><b>01</b><span></span></div></div></section>""")

# 15 ---- safe
S.append(f"""<section class="scene" data-scene="safe">{prog(None, (1, 2, 3, 4, 5))}{ch("IN A REAL SHOP", "Three habits")}
{card(70, 250, 565, 660, f'<div style="font-size:120px;line-height:1">🖥️</div><h3 style="font-size:48px;margin-top:34px">Only on your computer</h3><p style="font-size:34px;line-height:1.45;margin-top:22px;color:#dbe6f5">The page shows customer data and has no login yet. It refuses to start for others.</p>', g(0, w="डेटा", fx="pop"), "padding:52px 46px")}
{card(677, 250, 565, 660, f'<div style="font-size:120px;line-height:1">💾</div><h3 style="font-size:48px;margin-top:34px">One copy a day</h3><p style="font-size:34px;line-height:1.45;margin-top:22px;color:#dbe6f5">Press “Save a copy of shop.db”.</p><p style="font-size:34px;line-height:1.45;margin-top:22px;color:{RED}" {g(1, w="हाथ से", fx="pop")}>Copying the open file by hand can miss the newest lines.</p>', g(1, .1, fx="pop"), "padding:52px 46px")}
{card(1284, 250, 566, 660, f'<div style="font-size:120px;line-height:1">✏️</div><h3 style="font-size:48px;margin-top:34px">Write only what you need</h3><p style="font-size:34px;line-height:1.6;margin-top:22px;color:#dbe6f5">✅ size, colour, day, budget<br><span style="color:{RED}" {g(2, w="बीमारी", fx="pop")}>❌ illness, religion, family</span></p>', g(2, .1, fx="pop"), "padding:52px 46px")}</section>""")

# 16 ---- repo
S.append(f"""<section class="scene" data-scene="repo">{ch("FREE CODE", "Take it from GitHub")}
{term(70, 250, 1060, 400, "projects/mini-crm", [tl(PS + "pip install -r requirements.txt", g(0, w="कोड")), tl(PS + "python practice.py", g(0, w="नमूना")), tl("18 invented enquiries are in shop.db.", g(0, w="नमूना", d=.4)), tl(PS + "streamlit run desk.py --server.address localhost", g(0, w="गिटहब"))], g(0, .1, fx="pop"), 33)}
{card(1180, 250, 670, 400, f'<div style="font:900 130px/1 Inter Display,Inter;color:{GRN}">54</div><p style="font-size:36px;margin-top:18px">tests, all green</p><p style="font-size:36px;margin-top:10px">on Linux and Windows</p>', g(0, w="टेस्ट", fx="pop"), "padding:62px 56px")}
{card(70, 700, 860, 280, f'<h3 style="font-size:46px">Lead form (part 1)</h3><p style="font:700 44px JB;margin-top:26px;color:{YEL}">shop.db</p><p style="font-size:34px;margin-top:14px;color:#dbe6f5">one file, set with SHOP_DB</p>', g(1, w="पहला", fx="pop"), "padding:44px 50px")}{arrow(955, 805, g(1, w="फ़ॉर्म", fx="pop"), 170)}{card(1150, 700, 700, 280, two("Mini CRM (part 2)", "opens the same file: new enquiries appear here", f"font-size:46px;color:{GRN}", 36), g(1, w="सीधे", fx="pop"), "padding:58px 50px")}</section>""")

# 17 ---- challenge
S.append(f"""<section class="scene" data-scene="challenge">{ch("YOUR TURN", "Ten open orders")}
<div style="position:absolute;left:70px;top:250px;width:1130px;height:760px;border-radius:14px;background:repeating-linear-gradient(#fdf8ea 0 66px,#cfdbe8 66px 69px);box-shadow:0 24px 60px #0006;color:#22304a;font:600 36px/69px Inter;padding:0 50px;box-sizing:border-box" {g(0, .1, fx="pop")}><div style="display:grid;grid-template-columns:70px 1fr 1fr 210px;font-weight:800;color:#0b7285" ><span></span><span>Order</span><span {g(0, w="क़दम", fx="pop")}>Next step</span><span {g(0, w="क़दम", fx="pop")}>Day</span></div>{"".join(f'<div style="display:grid;grid-template-columns:70px 1fr 1fr 210px"><b>{i + 1}</b><span style="letter-spacing:3px;color:#8fa0b5" {g(0, w="दस", d=round(i * .08, 2))}>· · · · · · · ·</span><span style="color:#1f8a4c" {g(0, w="क़दम", d=round(.3 + i * .08, 2))}>{s}</span><b style="color:#b3261e" {g(1, w="तारीख़", d=round(i * .06, 2))}>{"?" if i in (1, 3, 4, 7) else "✓"}</b></div>' for i, s in enumerate(("Call", "Send photos", "Ask", "Call", "Make a bill", "Ask", "Send photos", "Call", "Visit", "Ask")))}</div>
{card(1260, 250, 590, 300, two("Ask the owner first", "they are real people", f"font-size:46px;color:{YEL}", 38), g(0, w="पूछकर", fx="pop"), "padding:84px 50px")}{card(1260, 590, 590, 420, f'<div style="font:900 170px/1 Inter Display,Inter;color:{RED}">?</div><p style="font-size:40px;line-height:1.35;margin-top:20px">orders had no day.<br>Write the number below.</p>', g(1, w="कितने", fx="pop"), "padding:50px 56px")}</section>""")
S.append(f"""<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:280px;width:1660px;font-size:80px" {g(0, w="ग्राहक")}>“Before the talk ends,</div><div class="quote" style="left:130px;top:430px;width:1660px;color:#ffd43b;font-size:80px" {g(0, w="अगली तारीख़")}>fix the next day.”</div>
{card(130, 770, 1000, 150, '<p style="margin:0">Ideas for later</p><h3>One prompt, three AIs</h3>', g(1, .1, fx="pop"), "padding:22px 30px")}<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div><div style="position:absolute;left:760px;top:812px;font-size:52px;letter-spacing:14px" {g(1, w="प्रॉम्प्ट", fx="pop")}>🚕🚙🚗</div></section>""")

JS = "(function(){" + RAILJS + r"""
const cl=(x)=>Math.max(0,Math.min(1,x)),eo=(x)=>1-Math.pow(1-cl(x),3),io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},sm=(a,b,x)=>cl((x-a)/(b-a));
const back=(x)=>{x=cl(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const cam=(K,t)=>{let c=K[0][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];c={};for(const k in A)c[k]=A[k]+(B[k]-A[k])*u;}if(t>=K[K.length-1][0])c=K[K.length-1][1];return c;};
const place=(w,c,t)=>{const q=Math.sin(t*.7)*.5;w.style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+q*.3}deg) rotateY(${c.yaw+q}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;};
const cap=(e,list,at,t,on)=>{let i=0;at.forEach((x,k)=>{if(t>=x)i=k});e.querySelector('b').textContent='0'+(i+1);e.querySelector('span').textContent=list[i];const q=t-at[i];e.style.opacity=on*cl(q/.35);e.style.transform=`translateX(${(1-eo(q/.5))*-30}px)`;};
const V=(x,y,z,d,yaw,pitch)=>({x,y,z,d,yaw,pitch});
const path=(K,t)=>{let x=K[0][1];for(let i=0;i<K.length-1;i++){if(t>=K[i][0])x=K[i][1]+(K[i+1][1]-K[i][1])*io((t-K[i][0])/(K[i+1][0]-K[i][0]));}return x;};
const spd=(K,t)=>Math.min(1,Math.abs(path(K,t+.05)-path(K,t-.05))/12);
const pin=(e,x,y,z,on,off,t)=>{const v=back(sm(on,on+.4,t));e.style.transform=`translate3d(${x}px,${y}px,${z}px)`;e.style.opacity=sm(on,on+.15,t)*(1-sm(off,off+.25,t));e.firstElementChild.style.transform=`translate(-50%,0) scale(${.7+.3*v})`;};
// N, R = where Neha's and Ravi's trains are; A = the three coaches of Asha; go = the signal; night 0..1
function world(el,t,N,R,A,go,night){
 el.querySelector('.ngt').style.opacity=night;el.querySelectorAll('.cld').forEach((c,i)=>{c.style.left=((+c.dataset.x+t*(9+i*3))%2100)-150+'px';});
 [['.nht',N],['.rvt',R]].forEach(([s,K])=>{const e=el.querySelector(s),x=path(K,t);e.style.transform=`translate3d(${x}px,171px,-36px)`;roll(e,x);smoke(e,t,spd(K,t));});
 el.querySelectorAll('.ash').forEach((e,i)=>{const x=path(A[i],t);e.style.transform=`translate3d(${x}px,111px,-596px)`;roll(e,x);});
 const e=el.querySelector('.ase'),x=path(A[3],t);e.style.transform=`translate3d(${x}px,111px,-596px)`;roll(e,x);smoke(e,t,spd(A[3],t));lamp(el.querySelector('.sga'),go);}
const pop=(x,on,off,t)=>{const v=back(sm(on,on+.45,t));x.style.opacity=sm(on,on+.15,t)*(1-sm(off,off+.25,t));x.style.transform=`scale(${.7+.3*v})`;x.style.transformOrigin='100% 0';};
window.LIVE.lidle=function(el,t){smoke(el,t,0);el.querySelectorAll('.sgn').forEach(s=>lamp(s,0));};
window.LIVE.ljoin=function(el,t,s){const a=s.steps[0]+s.lens[0]*.72,u=io(sm(a,a+1.1,t)),z=s.steps[2]+s.lens[2]*.28,v=io(sm(z,z+1,t)),k=u*(1-v);el.querySelectorAll('.jc').forEach((e,i)=>{const x=890+(i-1)*(590-(590-368)*k);e.style.transform=`translateX(${x}px)`;roll(e,x);});};
window.LIVE.lhook=function(el,t,s){
 const st=s.steps,L=s.lens,q=(x)=>el.querySelector(x),a=st[0],b=st[1],c=st[2],E=1e3,D=a+L[0];
 const d=cl((t-a-.3)/(L[0]*.94)),n=Math.min(5,1+Math.floor(d*5)),nt=t<b?Math.pow(Math.max(0,-Math.cos(d*5*2*Math.PI)),1.2)*.92:0;
 const j=c+L[2]*.36,go=c+L[2]*.56,N=[[0,700],[go+.2,700],[go+4,2320]],R=[[0,-2600],[go,-2600],[c+L[2]+1,-900]];
 const A=[[[0,-790],[j-1,-790],[j+.5,-640]],[[0,-250],[j-1,-250],[j+.5,-250]],[[0,290],[j-1,290],[j+.5,140]],[[0,1300],[j-1,1300],[j+.5,530]]].map(k=>[...k,[go+.6,k[2][1]],[go+6,k[2][1]+1500]]);
 world(el,t,N,R,A,sm(go-.1,go+.1,t),nt);
 const dc=q('.dayc');dc.textContent='Day '+n;dc.style.opacity=sm(a+.2,a+.5,t)*(1-sm(b-.1,b+.2,t));
 pin(q('.fl0'),700,171,-30,a+L[0]*.5,b+.1,t);
 [0,1,2].forEach(i=>{pin(q('.fa'+i),path(A[i],t),150,-590,b+.7+i*.45,j-.6,t);});
 pop(q('.lst'),c+L[2]*.62,E,t);
 place(q('.w3'),cam([[0,V(1150,-60,-40,330,-14,-3)],[a+L[0]*.5,V(980,-70,-40,30,6,-2)],[b-.2,V(960,-60,-40,-40,9,-2)],[b+1.4,V(-250,-20,-560,120,-7,-2)],[c-.1,V(-240,-20,-560,20,6,-1)],[j+.7,V(-120,-20,-560,60,-4,-2)],[go,V(900,-80,-100,330,-9,-3)],[go+2,V(1500,-190,-200,640,-4,-4)],[s.dur+1,V(1560,-215,-200,900,3,-4)]],t),t);
 cap(q('.hcap'),['A forgotten order','One customer, three cards','One card, one story','Every order has a next step'],[.3,b+.1,j-.4,go],t,1-sm(c+L[2]*.74,c+L[2]*.78,t));
 el.querySelectorAll('.hchips .chip').forEach((x,i)=>{const at=c+L[2]*[.77,.83,.9][i],v=back(sm(at,at+.4,t));x.style.opacity=sm(at,at+.2,t);x.style.transform=`translateY(${(1-v)*40}px)`;});
};
window.LIVE.lcine=function(el,t,s){
 const st=s.steps,on=sm(.05,.7,t),q=(x)=>el.querySelector(x),a=st[1],b=st[2],c=st[3],d=st[4];el.style.opacity=on;
 const N=[[0,120],[a-.1,680],[c+.5,700],[d+.3,1500],[d+2.2,2350]],R=[[0,-2300],[a+.6,-1450],[b+.4,-1420],[b+1.4,-2300],[c+.3,-2300],[s.dur+2,-300]];
 const A=[[[0,-950],[b+.2,-950],[b+1.2,-640]],[[0,-250],[b+.2,-250],[b+1.2,-250]],[[0,450],[b+.2,450],[b+1.2,140]],[[0,1200],[b+.2,1200],[b+1.3,530]]].map(k=>[...k,[c+.2,k[2][1]],[c+4,k[2][1]+700]]);
 world(el,t,N,R,A,sm(c+.35,c+.5,t),0);
 pin(q('.fd0'),path(N,t)+60,171,-30,a+.1,b,t);pin(q('.fd1'),path(R,t)+200,171,-30,a+.6,b,t);
 place(q('.w3'),cam([[0,V(-300,-160,-200,820,14,-6)],[a-.2,V(-200,-130,-200,760,8,-4)],[a+1.2,V(-150,-110,-40,900,-4,-3)],[b-.1,V(-160,-90,-60,820,-6,-3)],[b+.6,V(-250,-20,-560,120,-10,-2)],[c-.2,V(-150,-20,-560,20,4,-1)],[c+.5,V(1150,-90,-40,60,16,-3)],[d-.1,V(1240,-90,-40,120,10,-3)],[d+1.3,V(2300,-60,-40,300,-12,-3)],[s.dur+.5,V(2360,-70,-40,240,-8,-2)]],t),t);
 cap(q('.capt'),['Morning on the railway','A next step on every train','Three coaches, one story','Green for the forgotten one','Last station: sold'],[.3,a,b,c,d+.2],t,on);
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
(HERE / "templates" / "pfa_mini_crm.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S))
