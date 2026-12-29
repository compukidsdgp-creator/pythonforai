#!/usr/bin/env python3
"""Builds templates/pfa_lead_form.html. World: a harbour at night. Boats are enquiries, the lighthouse is the instant reply, the tug is the AI that colours the sails, the shop on the pier sleeps.
Every number on the screen comes from projects/lead-desk/tests/real_run.json."""
import html
import json
import re
import sys
from pathlib import Path

from harbour import HARCSS, HARJS, HEAT, boat, lighthouse, pier, sea, shop, sky, tug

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

# 2 ---- the series
PARTS = ["Lead form", "Mini CRM", "WhatsApp bot", "Support desk", "Quotation", "GST invoice", "Low stock", "Payment reminders", "Delivery", "Sales tracker", "Repeat customers", "n8n", "When it fails", "Dashboard", "Put it online", "Sell it", "All together"]
S.append(f"""<section class="scene" data-scene="series">{prog()}{ch("FOR FREELANCERS", "One sample shop, step by step")}
<div style="position:absolute;left:70px;top:250px;width:1130px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px">{"".join(f'<div style="height:{96}px;border-radius:14px;padding:0 20px;display:flex;align-items:center;gap:14px;font:700 26px/1.15 Inter;{"grid-column:span 4;justify-content:center;font-size:36px;" if i == 16 else ""}{f"background:{YEL};color:#10253f" if i == 0 else "background:#192c4b;box-shadow:inset 0 0 0 2px #2c4570;color:#cfe0f5"}" {g(0, w="पहला", fx="pop") if i == 0 else g(0, w="एक-एक", fx="pop", d=round(.05 * i, 2))}><b style="font:800 24px JB;opacity:.7">{i + 1}</b>{t}</div>' for i, t in enumerate(PARTS))}</div>
{tag(70, 850, "The plan of this series. Part 1 today", g(0, w="पहला", fx="pop"), "", 36)}
{card(1240, 250, 610, 230, two("A question comes in", "a reply goes out at once", f"font-size:44px;color:{GRN}", 34), g(1, w="जवाब जाए", fx="pop"), "padding:62px 46px")}{card(1240, 510, 610, 230, two("Nothing gets lost", "every enquiry is in one table", f"font-size:44px;color:{YEL}", 34), g(1, w="खो न जाए", fx="pop"), "padding:62px 46px")}
<div style="position:absolute;left:1240px;top:770px;width:610px;height:250px;border-radius:20px;overflow:hidden;background:linear-gradient(#122a5c,#27508c)" {g(1, w="दुकानदार", fx="pop")}>{WATER.format(h=70)}<div style="position:absolute;left:180px;top:200px">{shop(.78)}</div>{live(450, 196, "lbob", boat(.52, "hot"))}</div></section>""")

# 3 ---- the way
stepc = lambda i, t, p, w, c: card(70 + i * 455, 300, 400, 330, f'<div style="width:86px;height:86px;border-radius:50%;background:{c};color:#10253f;font:900 50px/86px Inter;text-align:center">{i + 1}</div><h3 style="font-size:56px;margin-top:24px">{t}</h3><p style="font-size:31px;margin-top:10px;color:#dbe6f5">{p}</p>', g(0, w=w, fx="pop"), "padding:36px 40px")
S.append(f"""<section class="scene" data-scene="way">{prog()}{ch("THE WHOLE WAY", "Four steps, in this order")}
{stepc(0, "Save", "the enquiry is safe", "सेव", "#7ee7ff")}{stepc(1, "Reply", "a fixed text, at once", "जवाब", GRN)}{stepc(2, "Sort", "AI: hot, warm, cold", "छँटवाओ", YEL)}{stepc(3, "Remind", "a list each morning", "याद", "#ff9ec4")}
{"".join(f'<svg style="position:absolute;left:{471 + i * 455}px;top:435px" width="54" height="60" viewBox="0 0 54 60" {g(0, w=w, fx="pop")}><path d="M6 30H46M28 10L48 30L28 50" stroke="#ffd43b" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>' for i, w in enumerate(("जवाब", "छँटवाओ", "याद")))}
<div style="position:absolute;left:70px;top:690px;width:855px;height:16px;border-radius:8px;background:{GRN}" {g(1, w="क्रम", fx="pop")}></div><div style="position:absolute;left:70px;top:724px;font:700 34px Inter;color:{GRN}" {g(1, w="क्रम", fx="pop")}>The customer waits only for this part</div>
<div style="position:absolute;left:980px;top:690px;width:855px;height:16px;border-radius:8px;background:{YEL}" {g(1, w="क्रम", fx="pop", d=.4)}></div><div style="position:absolute;left:980px;top:724px;font:700 34px Inter;color:{YEL}" {g(1, w="क्रम", fx="pop", d=.4)}>In the background</div>
<div class="bub" style="left:70px;top:840px;font-size:48px;color:#b3261e" {g(1, w="आगे", fx="pop")}>AI before the reply?<small>Then the customer has to wait</small></div>{live(1590, 960, "ltug", tug(.8), g(1, w="आगे", fx="pop"))}</section>""")

# 4 ---- the form
S.append(f"""<section class="scene" data-scene="form">{prog(1)}{ch("STEP 1", "Few questions, one permission")}
<div class="ui" style="left:70px;top:250px;width:800px;height:770px;padding:34px 46px;box-sizing:border-box" {g(0, fx="pop")}><div style="font:800 44px Inter;margin-bottom:22px">Demo Kapda Ghar</div><label>Your name</label><div class="in"><span {g(0, w="नाम")}>Asha</span></div><label>Mobile number</label><div class="in"></div><label>Email (for an instant reply)</label><div class="in"><span {g(0, w="ईमेल")}>asha@example.com</span></div><label>What do you need?</label><div class="in" style="height:104px;white-space:normal;line-height:1.35;padding-top:10px"><span {g(0, w="क्या चाहिए")}>5 cotton kurta chahiye, 20 February ko shaadi hai</span></div>
<div style="display:flex;align-items:center;gap:16px;font:600 28px Inter"><i style="position:relative;width:38px;height:38px;border-radius:9px;box-shadow:inset 0 0 0 4px #0b7285"><b style="position:absolute;inset:0;border-radius:9px;background:#0b7285;color:#fff;font:900 30px/38px Inter;text-align:center" {g(1, w="इजाज़त", fx="pop")}>✓</b></i>You may contact me about this enquiry.</div><div style="margin-top:26px;width:170px;height:62px;border-radius:12px;background:#0b7285;color:#fff;font:800 30px/62px Inter;text-align:center">Send</div></div>
{card(920, 250, 930, 190, two("Mobile or email", "one of them is enough", "font-size:50px", 34), g(0, w="मोबाइल", fx="pop"), "padding:42px 48px")}{card(920, 465, 930, 170, two("Fewer questions, easier form", "ask for the rest later", f"font-size:44px;color:{YEL}", 33), g(0, w="जितने कम", fx="pop"), "padding:38px 48px")}
{card(920, 660, 930, 360, f'<h3 style="font-size:46px;color:{GRN}">Permission, saved with the date</h3><div style="margin-top:24px;border-radius:14px;background:#0c1a30;padding:26px 30px;font:600 30px/1.75 JB;color:#cfe0f5" {g(1, w="शब्द", fx="pop")}><span style="color:#8fb3df">given</span> 2026-12-29T23:00:04<br><span style="color:#8fb3df">words</span> "You may contact me<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;about this enquiry."</div>', g(1, w="इजाज़त", fx="pop"), "padding:36px 48px")}</section>""")

# 5 ---- one form, many links
lnk = lambda i, s, ic, n, w, sc: f'<div style="position:absolute;left:70px;top:{250 + i * 160}px;width:1060px;height:140px;border-radius:20px;background:#192c4b;box-shadow:inset 0 0 0 2px #2c4570;display:flex;align-items:center;gap:30px;padding:0 36px;box-sizing:border-box" {g(sc, w=w, fx="pop")}><span style="font-size:60px">{ic}</span><span style="font:700 40px JB;color:#dbe6f5">…/<b style="color:{YEL}">?from={s}</b></span><span style="margin-left:auto;font:700 32px Inter;color:#9fb3cf">{n}</span></div>'
S.append(f"""<section class="scene" data-scene="link">{prog(1)}{ch("STEP 1", "One form, many links")}
{lnk(0, "instagram", "📷", "in the bio", "इंस्टाग्राम", 0)}{lnk(1, "whatsapp", "💬", "in a message", "वॉट्सऐप", 1)}{lnk(2, "shop", "🔳", "QR code at the counter", "क्यू-आर", 1)}
{card(1190, 250, 660, 460, f'<p style="margin:0;font:700 31px Inter;color:#9fb3cf">The table remembers</p>' + "".join(f'<div style="display:flex;justify-content:space-between;font:700 38px Inter;margin-top:30px"><span>{n}</span><span style="color:{YEL};font-family:JB">{t}</span></div>' for n, t in (("Asha", "instagram"), ("Kabir", "whatsapp"), ("Meera", "shop"))), g(1, w="रास्ता", fx="pop"), "padding:46px 48px")}
{editor(70, 760, 1060, 210, "form.py", [('source = st.query_params.get(<b class="s">"from"</b>, "website")'.replace('<b class="s">', "").replace("</b>", ""), g(0, w="लिंक"))], 33)}{card(1190, 760, 660, 210, two("Still one form", "one place to change", f"font-size:48px;color:{GRN}", 34), g(1, w="सिर्फ़ एक", fx="pop"), "padding:52px 48px")}</section>""")

# 6 ---- the reply
S.append(f"""<section class="scene" data-scene="reply">{prog(2, (1,))}{ch("STEP 2", "The instant reply")}
<div class="ui" style="left:70px;top:250px;width:980px;height:600px;padding:40px 52px;box-sizing:border-box" {g(0, fx="pop")}><div style="font:600 28px Inter;color:#51617a">To: asha@example.com</div><div style="font:800 38px Inter;margin:12px 0 26px;border-bottom:2px solid #dfe6ef;padding-bottom:22px">We have your enquiry - Demo Kapda Ghar</div><div style="font:500 32px/1.46 Inter">Namaste Asha,<br><br>thank you for writing to Demo Kapda Ghar. We have your enquiry. A person from the shop will contact you by the next working day.<br><br><span style="color:#6b7b93">This is an automatic reply. You did not write to us? Then please ignore this mail.</span></div></div>
{card(1090, 250, 760, 180, two("🤖 Not written by AI", "a fixed text", "font-size:46px", 34), g(0, w="नहीं लिखता", fx="pop"), "padding:38px 46px")}{card(1090, 455, 760, 180, two("✅ Approved once", "the owner has read it", f"font-size:46px;color:{GRN}", 34), g(0, w="मंज़ूर", fx="pop"), "padding:38px 46px")}
<div style="position:absolute;left:1090px;top:665px;width:760px;height:185px;border-radius:20px;background:#3a1c26;box-shadow:inset 0 0 0 3px {RED};padding:32px 46px;box-sizing:border-box" {g(1, w="वापस नहीं", fx="pop")}><div style="font:800 44px Inter;color:{RED}">❌ “You wrote: …”</div><p style="margin:12px 0 0;font:500 33px Inter;color:#f4dfe3">never send the message back</p></div>
{tag(70, 890, "Or a stranger sends spam in your name", g(1, w="स्पैम", fx="pop"), "", 42)}{tag(1090, 890, "At most 3 mails a day to one address", g(1, w="स्पैम", fx="pop", d=.6), "b", 34)}</section>""")

# 7 ---- the order
lane = lambda y, t, c, b: f'<div style="position:absolute;left:70px;top:{y}px;width:1780px;height:170px;border-radius:20px;background:#142440;box-shadow:inset 0 0 0 2px #2c4570"></div><div style="position:absolute;left:110px;top:{y + 24}px;font:800 40px Inter;white-space:nowrap;color:{c}">{t}</div><div style="position:absolute;left:110px;top:{y + 88}px;width:1420px;height:50px;border-radius:25px;background:#0c1a30"></div>{b}'
S.append(f"""<section class="scene" data-scene="order">{prog(2, (1,))}{ch("TEST THE ORDER", "From the click to the mail")}
<div data-live="lrace"><div {g(0, .1, fx="pop")}>{lane(250, "AI first", RED, f'<div class="r1" style="position:absolute;left:110px;top:338px;width:0;height:50px;border-radius:25px;background:{RED}"></div><div class="t1" style="position:absolute;left:1560px;white-space:nowrap;top:290px;font:900 84px JB;color:{RED}">0.0 s</div>')}</div>
<div {g(1, .1, fx="pop")}>{lane(445, "Reply first", GRN, f'<div class="r2" style="position:absolute;left:110px;top:533px;width:0;height:50px;border-radius:25px;background:{GRN}"></div><div class="t2" style="position:absolute;left:1560px;white-space:nowrap;top:485px;font:900 84px JB;color:{GRN}">0.0 s</div>')}</div></div>
{editor(70, 650, 980, 330, "leads.py", [("enquiry = save(...)", g(1, w="क्रम")), ("answer(enquiry)        # the mail is out", g(1, w="जवाब")), ("sort_later()           # AI, in a thread", g(1, w="बैकग्राउंड"))], 36)}
{card(1090, 650, 760, 330, f'<h3 style="font-size:48px">AI switched off?</h3><p style="font-size:38px;line-height:1.6;margin-top:22px"><span {g(2, w="जवाब जाता", fx="pop")}>✅ the reply still goes out</span><br><span {g(2, w="सेव", fx="pop")}>✅ the enquiry is saved</span></p>', g(2, w="काम न करे", fx="pop"), "padding:52px 48px")}</section>""")

# 8 ---- sorting
sailc = lambda i, h, t, q, w: f'<div style="position:absolute;left:{70 + i * 400}px;top:250px;width:370px;height:560px;border-radius:20px;overflow:hidden;background:linear-gradient(#122a5c,#27508c)" {g(0, w=w, fx="pop")}><div style="position:absolute;left:0;right:0;top:24px;text-align:center;font:900 50px Inter;color:{HEAT[h]}">{t}</div>{WATER.format(h=190)}{live(185, 396, "lbob", boat(.86, h))}<div style="position:absolute;left:18px;right:18px;bottom:20px;text-align:center;font:600 28px/1.25 Inter;color:#fff">{q}</div></div>'
S.append(f"""<section class="scene" data-scene="sort">{prog(3, (1, 2))}{ch("STEP 3", "Which boat first?")}
{sailc(0, "hot", "HOT", "“5 kurta, 20 February”<br>a date, a number", "हॉट")}{sailc(1, "warm", "WARM", "“price kya hai?”<br>a question", "वॉर्म")}{sailc(2, "cold", "COLD", "“job chahiye”<br>not buying", "कोल्ड")}
{live(1560, 440, "ltug", tug(1.0), g(0, .1, fx="pop"))}{tag(70, 935, "Model: " + D["model"], g(1, w="फ़्री मॉडल", fx="pop"), "", 34)}
{card(1290, 560, 560, 215, f'<div style="display:flex;align-items:center;gap:28px"><div style="font:900 96px/1 Inter Display,Inter;letter-spacing:-4px;white-space:nowrap;color:{YEL}">{RIGHT} / 30</div><p style="margin:0;font-size:33px;line-height:1.3;color:#eef3fb">sorted<br>right</p></div>', g(1, w="पच्चीस", fx="pop"), "padding:58px 44px")}{card(1290, 800, 560, 215, f'<div style="display:flex;align-items:center;gap:28px"><div style="font:900 96px/1 Inter Display,Inter;letter-spacing:-4px;white-space:nowrap;color:{GRN}">{HOTS} / 10</div><p style="margin:0;font-size:33px;line-height:1.3;color:#eef3fb">buyers<br>found</p></div>', g(1, w="दसों", fx="pop"), "padding:58px 44px")}
{tag(70, 850, "30 invented enquiries, Hindi and English mixed", g(1, w="तीस", fx="pop"), "b", 36)}</section>""")

# 9 ---- wrong
cap_ = {"hot": "Hot", "warm": "Warm", "cold": "Cold"}
row5 = lambda i, x: f'<div style="display:grid;grid-template-columns:1fr 130px 130px;gap:14px;height:92px;align-items:center;border-top:2px solid #2c4570;font:600 29px/1.2 Inter" {g(0, w="पाँच", fx="pop", d=round(.15 * i, 2))}><span>{html.escape(x["text"])}</span><b style="color:{HEAT[x["ai"]]}">{cap_[x["ai"]]}</b><b style="color:{HEAT[x["ours"]]}">{cap_[x["ours"]]}</b></div>'
S.append(f"""<section class="scene" data-scene="wrong">{prog(3, (1, 2))}{ch("NOT PERFECT", "Five that we see differently")}
{card(70, 250, 960, 580, '<div style="display:grid;grid-template-columns:1fr 130px 130px;gap:14px;height:54px;font:700 28px Inter;color:#9fb3cf"><span>Enquiry</span><span>AI</span><span>We say</span></div>' + "".join(row5(i, x) for i, x in enumerate(BAD)), g(0, .1, fx="pop"), "padding:26px 40px")}
<div class="ui" style="left:1070px;top:250px;width:780px;height:420px;padding:40px 46px;box-sizing:border-box" {g(0, w="लहँगे", fx="pop")}><div style="font:700 42px Inter">Lehenga ki range batao</div><div style="font:500 30px Inter;color:#6b7b93;margin-top:14px">From Instagram · AI: {BAD[0]["why"]}</div><div style="display:flex;gap:16px;margin-top:44px">{"".join(f'<span style="position:relative;flex:1;height:92px;border-radius:14px;background:#eef2f7;font:800 36px/92px Inter;text-align:center;color:#51617a">{t}{b}</span>' for t, b in (("Hot", ""), ("Warm", f'<b style="position:absolute;inset:0;border-radius:14px;background:{HEAT["warm"]};color:#fff" {g(1, w="क्लिक", fx="pop")}>Warm</b>'), ("Cold", f'<b style="position:absolute;inset:0;border-radius:14px;background:{HEAT["cold"]};color:#fff" {g(0, w="कोल्ड", fx="pop", until=1)}>Cold</b>')))}</div><div style="font:600 32px Inter;color:#1f8a4c;margin-top:40px" {g(1, w="क्लिक", fx="pop")}>✓ your choice</div></div>
{card(1070, 700, 780, 130, '<h3 style="font-size:40px;white-space:nowrap">👤 A person wins over the AI. Always.</h3>', g(1, w="इंसान", fx="pop"), "padding:42px 40px")}{tag(70, 870, "The shopkeeper knows the customers", g(0, w="दुकानदार", fx="pop"), "", 40)}</section>""")
assert BAD[0]["text"].startswith("Lehenga")

# 10 ---- the double click
S.append(f"""<section class="scene" data-scene="double">{prog(1)}{ch("A SMALL TRAP", "The customer clicks twice")}
<div style="position:absolute;left:200px;top:330px;width:420px;height:150px;border-radius:24px;background:#0b7285;color:#fff;font:900 70px/150px Inter;text-align:center;box-shadow:0 14px 0 #064a57">Send</div><div style="position:absolute;left:500px;top:420px;font-size:110px" {g(0, w="बटन", fx="pop")}>👆</div><div style="position:absolute;left:610px;top:400px;font-size:110px" {g(0, w="दो बार", fx="pop")}>👆</div>
{card(900, 290, 440, 250, two("2 enquiries?", "2 mails?", f"font-size:52px;color:{RED}", 40), g(0, w="दो पूछताछ", fx="pop"), "padding:64px 46px")}
{editor(70, 600, 1130, 290, "leads.py", [("same person + same words + same day", g(1, w="वही आदमी")), ("        = one key", g(1, w="एक ही पूछताछ")), ("once TEXT NOT NULL UNIQUE", g(1, w="डेटाबेस"))], 38)}
{card(1260, 600, 590, 290, f'<div style="display:flex;gap:50px"><div><div style="font:900 120px/1 Inter Display,Inter;color:{GRN}">1</div><p style="font-size:34px;margin-top:14px">enquiry</p></div><div><div style="font:900 120px/1 Inter Display,Inter;color:{GRN}">1</div><p style="font-size:34px;margin-top:14px">mail</p></div></div>', g(1, w="दो क्लिक", fx="pop"), "padding:56px 60px")}{tag(70, 930, "Tested with a real double click", g(1, w="टेस्ट", fx="pop"), "b", 38)}</section>""")

# 11 ---- board and morning list
from collections import Counter  # noqa: E402
sys.path.insert(0, str(PRO))
import practice  # noqa: E402
src_ = Counter(s for _, s, _ in practice.LEADS); hot_ = Counter(s for (_, s, _), x in zip(practice.LEADS, X) if x["ai"] == "hot")
NAME = {"instagram": "Instagram", "website": "Website", "whatsapp": "WhatsApp", "google": "Google", "shop": "QR in the shop"}
brow = lambda i, h, t, n: f'<div style="display:flex;align-items:center;gap:20px;height:88px;border-top:2px solid #dfe6ef;font:600 31px Inter;white-space:nowrap" {g(0, w={"new": "नई", "hot": "हॉट", "warm": "वॉर्म", "cold": "कोल्ड"}[h], fx="pop")}><span style="flex:none;width:120px;height:52px;border-radius:26px;background:{"#c9d3e0" if h == "new" else HEAT[h]};color:{"#1b2a41" if h == "new" else "#fff"};font:800 27px/52px Inter;text-align:center">{h.title()}</span>{t}<span style="margin-left:auto;color:#6b7b93;font-size:27px">{n}</span></div>'
S.append(f"""<section class="scene" data-scene="board">{prog(4, (1, 2, 3))}{ch("STEP 4", "The board and the morning list")}
<div class="ui" style="left:70px;top:250px;width:980px;height:470px;padding:30px 40px;box-sizing:border-box" {g(0, fx="pop")}><div style="font:800 38px Inter;margin-bottom:18px">Lead desk · Demo Kapda Ghar</div>{brow(0, "new", "hi", "Joseph")}{brow(1, "hot", "5 cotton kurta chahiye, 20 February …", "Asha")}{brow(2, "warm", "cotton saree ka price kya hai?", "Asha")}{brow(3, "cold", "Mujhe job chahiye sales ka …", "Asha")}</div>
<div class="ui" style="left:1090px;top:250px;width:760px;height:470px;padding:30px 40px;box-sizing:border-box" {g(0, w="दाईं", fx="pop")}><div style="font:800 34px Inter;margin-bottom:20px">Where do they come from?</div>{"".join(f'<div style="display:flex;align-items:center;gap:16px;height:61px;font:600 27px Inter"><span style="width:190px">{NAME[s]}</span><span style="height:38px;width:{hot_[s] * 38}px;background:{HEAT["hot"]};border-radius:6px 0 0 6px"></span><span style="height:38px;width:{(n - hot_[s]) * 38}px;background:#b9c7da;margin-left:-16px;border-radius:0 6px 6px 0"></span><b>{n}</b></div>' for s, n in src_.most_common())}<div style="font:600 25px Inter;color:#51617a;margin-top:10px">{dot("hot", 20)}hot &nbsp; <i style="display:inline-block;width:20px;height:20px;border-radius:50%;background:#b9c7da;vertical-align:-3px;margin-right:12px"></i>others</div></div>
<div style="position:absolute;left:70px;top:750px;width:700px;height:270px;border-radius:20px;background:#fff2d6;color:#33230f;padding:34px 44px;box-sizing:border-box" {g(1, w="सुबह", fx="pop")}><div style="font:800 40px Inter">☀️ Follow-ups today</div><div style="font:600 32px/1.6 Inter;margin-top:14px" {g(1, w="मालिक", fx="pop")}>One mail, only to the owner.<br>The computer's scheduler runs it.</div></div>
{"".join(f'<div style="position:absolute;left:{810 + i * 353}px;top:750px;width:334px;height:270px;border-radius:20px;background:{HEAT[h]};color:#fff;padding:44px 36px;box-sizing:border-box" {g(1, w=w, fx="pop")}><div style="font:900 52px Inter">{h.title()}</div><div style="font:800 44px/1.2 Inter;margin-top:26px">{t}</div></div>' for i, (h, t, w) in enumerate((("hot", "today", "हॉट"), ("warm", "in 2 days", "वॉर्म"), ("cold", "in 7 days", "कोल्ड"))))}</section>""")

# 12 ---- safe
S.append(f"""<section class="scene" data-scene="safe">{prog(None, (1, 2, 3, 4))}{ch("BEFORE A REAL SHOP", "Three things first")}
{card(70, 250, 565, 660, f'<div style="font-size:120px;line-height:1">🖥️</div><h3 style="font-size:48px;margin-top:34px">The board stays on your computer</h3><p style="font-size:34px;line-height:1.45;margin-top:22px;color:#dbe6f5">It shows customer data and has no login yet.</p>', g(0, w="डेटा", fx="pop"), "padding:52px 46px")}
{card(677, 250, 565, 660, f'<div style="font-size:120px;line-height:1">🔑</div><h3 style="font-size:48px;margin-top:34px">Password in its own file</h3><p style="font-size:34px;line-height:1.45;margin-top:22px;color:#dbe6f5" {g(1, w="गिटहब", fx="pop")}>{mono("secrets.toml")} never goes to GitHub. Gmail needs an app password.</p>', g(1, .1, fx="pop"), "padding:52px 46px")}
<div style="position:absolute;left:1284px;top:250px;width:566px;height:660px;border-radius:20px;background:#3a1c26;box-shadow:inset 0 0 0 3px {RED};padding:52px 46px;box-sizing:border-box" {g(2, .1, fx="pop")}><div style="font-size:120px;line-height:1">☁️</div><h3 style="font-size:48px;line-height:1.15;margin:34px 0 0;color:{RED}">Customers outside? Real hosting</h3><p style="font:500 34px/1.45 Inter;margin:22px 0 0;color:#f4dfe3" {g(2, w="मिट", fx="pop")}>Files must stay. On Streamlit's free cloud, {mono("shop.db")} can be deleted at any time.</p></div>
{tag(70, 945, "For now: on the shop's computer, in its own Wi-Fi", g(2, w="वाई-फ़ाई", fx="pop"), "b", 38)}</section>""")

# 13 ---- cinematic
S.append(f"""<section class="scene" data-scene="demo">{V2CSS}{prog(None, (1, 2, 3, 4))}{ch("ONE NIGHT", "At the harbour")}
<div class="cine" data-live="lcine" style="background:#0c2348">{sky()}<div class="st3"><div class="w3">{WORLD.replace("lg\"", "lgd\"").replace("#lg)", "#lgd)").replace("bg1", "bgd")}</div></div><div class="capt" style="z-index:32"><b>01</b><span></span></div></div></section>""")

# 14 ---- the client
qs = lambda i, t, p, w: card(70, 250 + i * 200, 1060, 178, f'<div style="display:flex;gap:34px;align-items:center"><span style="flex:none;width:92px;height:92px;border-radius:50%;background:{YEL};color:#10253f;font:900 52px/92px Inter;text-align:center">{i + 1}</span><div><h3 style="font-size:46px">{t}</h3><p style="font-size:32px;margin-top:8px;color:#dbe6f5">{p}</p></div></div>', g(0, w=w, fx="pop"), "padding:42px 44px")
S.append(f"""<section class="scene" data-scene="client">{prog(None, (1, 2, 3, 4))}{ch("FOR FREELANCERS", "Ask the shop three questions")}
{qs(0, "Where do enquiries come from?", "each place gets its own link", "कहाँ-कहाँ")}{qs(1, "Who answers today, and when?", "the text of your instant reply", "कौन")}{qs(2, "How many get lost in a week?", "count before and after", "कितनी")}
<div style="position:absolute;left:1180px;top:250px;width:670px;height:578px;border-radius:14px;background:repeating-linear-gradient(#fdf8ea 0 70px,#d9e4f2 70px 73px);color:#33230f;box-shadow:0 30px 70px #0008;padding:26px 48px 0;box-sizing:border-box;font:700 38px/73px Inter" {g(1, w="लिख", fx="pop")}>Demo Kapda Ghar<br><span style="font-weight:600">Links: Instagram, shop</span><br><span style="font-weight:600">Reply: text of the owner</span><br><span style="font-weight:600">Lost last week: ?</span><br><span style="font-weight:600;color:#1f8a4c" {g(1, w="फ़र्क़", fx="pop")}>Lost after 2 weeks: ?</span></div>
{tag(70, 880, "This is your list of work", g(1, w="लिस्ट", fx="pop"), "", 44)}</section>""")

# 15 ---- repo
S.append(f"""<section class="scene" data-scene="repo">{prog(None, (1, 2, 3, 4))}{ch("THE CODE", "Free on GitHub")}
<div class="gh" style="left:70px;top:250px;width:1060px;height:440px" {g(0, fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} projects / <b>lead-desk</b></div>{"".join(f'<div class="row" style="font-size:28px;padding:17px 28px" {g(0, w=w) if w else ""}><span>📄 {a}</span><span>{b}</span></div>' for a, b, w in (("form.py", "for the customer", None), ("board.py", "for the owner", None), ("leads.py", "save, reply, sort, remind", "कोड"), ("practice.py", "30 invented enquiries", "तीस"), ("tests/", "every rule, and our real run", "टेस्ट")))}</div>
{card(1170, 250, 680, 440, f'<h3 style="font-size:44px">No email account?</h3><p style="font-size:36px;line-height:1.5;margin-top:22px;color:#eef3fb">Every mail is written into the folder {mono("outbox")}. Nothing is sent.</p>', g(1, w="बिना", fx="pop"), "padding:60px 48px")}
{term(70, 725, 1780, 290, "Terminal", [tl(PS + "pip install -r requirements.txt", typed(1, w="चलाकर", n=30)), tl(PS + "python practice.py", typed(1, w="देख", n=20)), tl(PS + "streamlit run board.py --server.port 8502 --server.address localhost", typed(1, w="तब", n=60))], g(1, .1, fx="pop"), 38)}</section>""")

# 16 + 17 ---- challenge, outro
S.append(f"""<section class="scene" data-scene="challenge">{prog(None, (1, 2, 3, 4))}{ch("YOUR TURN", "Make it for your shop")}
{card(70, 250, 1140, 330, f'<p style="margin:0;font:800 34px Inter;color:#9fb3cf">1</p><h3 style="font-size:54px;margin-top:10px">Change one question</h3><p style="font-size:42px;margin-top:22px;color:#eef3fb" {g(0, w="मैसेज", fx="pop")}>and the text of the reply</p>', g(0, w="सवाल", fx="pop"), "padding:44px 54px")}
{card(70, 620, 1140, 330, f'<p style="margin:0;font:800 34px Inter;color:#9fb3cf">2</p><h3 style="font-size:54px;margin-top:10px">Write 10 enquiries of your own</h3><p style="font-size:42px;margin-top:22px;color:#eef3fb" {g(1, w="कमेंट", fx="pop")}>💬 How many did the AI sort right?</p>', g(1, w="दस", fx="pop"), "padding:44px 54px")}
<div style="position:absolute;left:1260px;top:250px;width:590px;height:700px;border-radius:20px;overflow:hidden;background:linear-gradient(#122a5c,#27508c)">{WATER.format(h=200)}{live(250, 520, "lbob", boat(1.0, "warm"))}{live(420, 640, "ltug", tug(.7))}</div></section>""")
S.append(f"""<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:280px;width:1660px;font-size:80px" {g(0, w="पहले जवाब")}>“Answer the customer first.</div><div class="quote" style="left:130px;top:430px;width:1660px;color:#ffd43b;font-size:80px" {g(0, w="बाद में")}>Think later.”</div>
{card(130, 770, 1000, 150, '<p style="margin:0">Ideas for later</p><h3>A customer diary for the same shop</h3>', g(1, .1, fx="pop"), "padding:22px 30px")}<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div></section>""")

JS = "(function(){" + HARJS + r"""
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
