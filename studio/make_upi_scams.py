#!/usr/bin/env python3
"""Builds templates/pfa_upi_scams.html: 7 UPI scams and how to stop each. World: a QR code that grows into a city, and a ring of seven doors. Every code on screen points to @example, which is not a real UPI handle."""
import base64
import json
import re
import sys
from pathlib import Path

import cv2

HERE = Path(__file__).resolve().parent
src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, ch, g, typed, editor, icon = (NS[k] for k in ("CSS", "ch", "g", "typed", "editor", "icon"))
INTRO, V2CSS, LIVEJS, HOOK_CSS, grain = (NS[k] for k in ("INTRO", "V2CSS", "LIVEJS", "HOOK_CSS", "grain_dots"))
PROJ = HERE.parent / "projects/upi-shield"
sys.path.insert(0, str(PROJ))
from make_samples import CODES
from qr_check import explain
SPEC = json.loads((HERE / "specs/pfa_upi_scams.json").read_text(encoding="utf-8"))
SAY = {s["id"]: s["say"] for s in SPEC["scenes"]}
val = lambda x: x if isinstance(x, str) else next(iter(x.values()))


def cells(name):
    m = cv2.QRCodeEncoder.create().encode(CODES[name]); b = [i for i in range(m.shape[0]) if (m[i] == 0).any()]; m = m[b[0]:b[-1] + 1, b[0]:b[-1] + 1]
    return m.shape[0], "".join(f"M{x} {y}h{1}v1h-1z" for y in range(m.shape[0]) for x in range(m.shape[1]) if m[y, x] == 0)


QR = {k: cells(k) for k in CODES}
qr = lambda name, size, x=0, y=0, a="", pad=14, col="#101b30": f'<div style="position:absolute;left:{x}px;top:{y}px;width:{size}px;height:{size}px;background:#fff;border-radius:{size * .06:.0f}px;padding:{pad}px" {a}><svg viewBox="0 0 {QR[name][0]} {QR[name][0]}" style="width:100%;height:100%;display:block" shape-rendering="crispEdges"><path d="{QR[name][1]}" fill="{col}"/></svg></div>'
PICS = sorted((HERE / "assets/upi_shield").glob("*.jpg"))
XCSS = """<style>
.pf{position:absolute;background:#05080f;box-shadow:0 0 0 3px #46618f,0 30px 70px #000a}
.pf .sc{position:absolute;overflow:hidden;background:#eef2f8;color:#13213a;font-family:Inter}
.top5{position:absolute;left:0;right:0;top:0;height:54px;background:#22406f;color:#fff;font:700 21px/54px Inter;padding-left:20px}
.msg5{margin:0 16px 12px;border-radius:18px;padding:14px 16px;background:#fff;box-shadow:0 2px 6px #0002;font:600 20px/1.35 Inter;color:#1d2838}
.half{position:absolute;top:235px;width:890px;height:800px;border-radius:28px;background:#172a49;box-shadow:inset 0 0 0 2px #2c4570}
.half h2{position:absolute;left:34px;top:26px;font:800 40px 'Inter Display',Inter;letter-spacing:-.8px;display:flex;gap:20px;align-items:center}
.half h2 b{background:#ffd43b;color:#13213a;border-radius:14px;padding:4px 18px;font-weight:900}
.trk,.stp{position:absolute;left:400px;width:456px;border-radius:22px;padding:24px 28px;font:600 29px/1.38 Inter}
.trk{top:125px;height:285px;background:#3a2230;box-shadow:inset 0 0 0 3px #ef4444aa}.stp{top:435px;height:330px;background:#12301f;box-shadow:inset 0 0 0 3px #58c17c}
.trk small,.stp small{display:block;font:800 23px Inter;margin-bottom:10px}.trk small{color:#ff8f8f}.stp small{color:#7fe0a0}
.win img,.shotb{display:block;width:100%}
.panel5{position:absolute;border-radius:26px;background:linear-gradient(160deg,#16305af2,#0b1832);box-shadow:0 0 0 3px #4f8dff77,0 40px 90px #000a;font-family:Inter;text-align:center}
.lay{position:absolute;left:-330px;top:-330px;width:660px;height:660px}.lay svg{width:100%;height:100%;display:block}
.coin{position:absolute;left:-48px;top:-48px;width:96px;height:96px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3bd,#ffd43b 45%,#d79a00);box-shadow:0 0 0 5px #b87f00 inset,0 0 34px #ffd43b77;font:900 54px/96px Inter;text-align:center;color:#7a5200}
.door{position:absolute;left:-350px;top:-420px;width:700px;height:840px;border-radius:30px;background:#091426;box-shadow:0 0 0 6px #ef4444,0 0 70px #ef444455;overflow:hidden;font-family:Inter;text-align:center}
.door .in5{position:absolute;inset:0;padding-top:130px;background:radial-gradient(circle at 50% 40%,#5b1f2b,#1a0d18 75%)}.door .in5 em{font-style:normal;font-size:190px;display:block;line-height:1.2}.door .in5 b{display:block;font:900 58px/1.12 'Inter Display',Inter;letter-spacing:-1.5px;margin-top:30px;padding:0 30px}
.door .lf{position:absolute;top:0;bottom:0;width:50.2%;background:repeating-linear-gradient(0deg,#1b5e3c 0 116px,#174f33 116px 122px)}.door .lf.a{left:0;border-right:3px solid #0c2f1e}.door .lf.b{right:0;border-left:3px solid #0c2f1e}
.door .ok5{position:absolute;left:40px;right:40px;top:250px;opacity:0}.door .ok5 i{display:block;width:170px;height:170px;border-radius:50%;margin:0 auto;background:#58c17c;color:#0c2a17;font:900 110px/170px Inter;font-style:normal}.door .ok5 span{display:block;margin-top:34px;font:800 46px/1.2 Inter;color:#fff;text-shadow:0 3px 10px #0009}
.door u{position:absolute;left:28px;top:24px;text-decoration:none;font:900 44px Inter;background:#ffd43b;color:#13213a;border-radius:14px;padding:4px 20px;z-index:3}
</style>""" + "<style>" + "".join(f".i-{p.stem}{{content:url(data:image/jpeg;base64,{base64.b64encode(p.read_bytes()).decode()})}}" for p in PICS) + "</style>"
S = []
P = "padding:22px 30px"
card = lambda x, y, w, h, body, a, extra="": f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" {a}>{body}</div>'
tag = lambda x, y, t, a, cls="", size=27: f'<div class="tag {cls}" style="left:{x}px;top:{y}px;font-size:{size}px{"" if cls else ";background:#2c4268;color:#cfe0f5"}" {a}>{t}</div>'


def phone(x, y, h, inner, a="", style=""):
    pad = round(h * .018); w = round(h * .5)
    return f'<div class="pf" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{h * .062:.0f}px;{style}" {a}><div class="sc" style="inset:{pad}px;border-radius:{h * .047:.0f}px">{inner}</div></div>'


def prog(on=None, done=()):
    names = ["1 Seven scams", "2 Python tool", "3 Money gone?"]
    return '<div class="prog">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


def half(x, n, title, screen, trick, stop, l, wt="", ws=""):
    """One scam: what the phone shows, the trick in red, the way out in green. l = its first line."""
    return f'<div class="half" style="left:{x}px" {g(l, fx="pop")}><h2><b>{n}</b>{title}</h2>{phone(34, 125, 640, screen, "", "width:330px")}<div class="trk" {g(l, w=wt or None, fx="pop")}><small>THE TRICK</small>{trick}</div><div class="stp" {g(l + 1, w=ws or None, fx="pop")}><small>STOP IT</small>{stop}</div></div>'


top = lambda t: f'<div class="top5">{t}</div>'
btn = lambda t, c="#1a73e8", a="": f'<div style="position:absolute;left:18px;right:18px;bottom:24px;height:60px;border-radius:999px;background:{c};color:#fff;text-align:center;font:800 23px/60px Inter" {a}>{t}</div>'

# 1 ---- cold open: the code grows into a city and the money flies out
n0, path0 = QR["refund"]
layer = lambda k: f'<div class="lay" data-k="{k}"><svg viewBox="0 0 {n0} {n0}"><path d="{path0}" fill="{"#eaf2ff" if k == 11 else f"hsl(217 60% {16 + k * 2.6:.0f}%)"}"/></svg></div>'
S.append(f'''<section class="scene" data-scene="hook">{XCSS}{V2CSS}{HOOK_CSS}
<div class="hk" data-live="uhook"><div class="st3"><div class="w3">
<div class="plate" style="position:absolute;left:-380px;top:-380px;width:760px;height:760px;border-radius:44px;background:#0c1a34;box-shadow:0 0 0 4px #4f8dff66,0 0 120px #2f6fff44"></div>
{"".join(layer(k) for k in range(12))}
<div class="beam" style="position:absolute;left:-400px;top:-6px;width:800px;height:12px;background:linear-gradient(90deg,transparent,#ff6b6b,transparent);box-shadow:0 0 50px 18px #ef444488;opacity:0"></div>
{"".join(f'<div class="coin">₹</div>' for _ in range(9))}
<div class="panel5 lab" style="left:-330px;top:-545px;width:660px;height:120px;font:800 44px/120px Inter;background:#1f8a57;box-shadow:0 0 0 4px #7fe0a0">Scan to get your refund</div>
<div class="panel5 truth" style="left:-480px;top:-170px;width:960px;height:340px;background:#5a1420f5;box-shadow:0 0 0 6px #ef4444,0 40px 110px #000c;padding-top:46px;opacity:0"><div style="font:700 34px Inter;color:#ffb4b4">🛡️ UPI Shield says</div><div style="font:900 92px/1.15 'Inter Display',Inter;letter-spacing:-3px;margin-top:12px">You will PAY</div><div style="font:900 92px/1.05 'Inter Display',Inter;letter-spacing:-3px;color:#ffd43b">Rs 4,999.00</div></div>
</div></div><div class="vig"></div><div class="hcap"><b>01</b><span></span></div>
<div class="hchips"><div class="chip"><span class="ic">7</span>UPI scams</div><div class="chip y"><span class="ic">1</span>rule that helps most</div><div class="chip"><span class="ic">{icon("python", 34, "ffffff")}</span>Free Python tool</div></div>
</div></section>''')
S.append(INTRO)

# 3 ---- plan
S.append(f'''<section class="scene" data-scene="plan">{prog()}{ch("WHY THIS MATTERS", "UPI fraud in eight months")}
{card(110, 250, 830, 330, '<p style="margin:0;font-size:29px">Cases reported</p><div style="font:900 150px/1.1 Inter Display,Inter;letter-spacing:-6px;color:#ff8f8f">19.45 lakh</div><p style="font-size:26px">April to November 2026</p>', g(0, w="उन्नीस लाख", fx="pop"), "padding:34px 40px")}
{card(980, 250, 830, 330, '<p style="margin:0;font-size:29px">Amount</p><div style="font:900 150px/1.1 Inter Display,Inter;letter-spacing:-6px;color:#ffd43b">₹1,701 cr</div><p style="font-size:26px">more than the whole year before</p>', g(0, w="सत्रह सौ", fx="pop"), "padding:34px 40px")}
<div class="lbl" style="left:115px;top:600px;font-size:23px" {g(0, w="लोकसभा")}>Source: RBI data given in the Lok Sabha, 21 December 2026</div>
{"".join(card(110 + i * 580, 670, 540, 190, f'<div style="display:flex;gap:26px;align-items:center"><span class="num" style="margin:0">{i + 1}</span><div><h3 style="font-size:38px">{t}</h3><p style="margin:6px 0 0;font-size:27px">{p}</p></div></div>', g(1, w=w, fx="pop"), "padding:44px 34px") for i, (t, p, w) in enumerate((("Seven scams", "and how to stop each", "सात स्कैम"), ("A Python tool", "reads a QR code first", "छोटा टूल"), ("Money gone?", "what to do first", "पैसे कट"))))}
{card(110, 895, 1120, 110, '<p style="margin:0;font-size:30px;color:#eef3fb">🛡️ Defence only. <span ' + g(2, w="स्क्रीन") + '>All names and codes on screen are <b style="color:#ffd43b">invented</b>.</span></p>', g(2, fx="pop"), "padding:34px 34px")}{card(1270, 895, 540, 110, '<p style="margin:0;font-size:30px;color:#eef3fb"><b style="color:#58c17c">₹0</b> &nbsp;code in the description</p>', g(2, w="फ़्री", fx="pop"), "padding:34px 34px")}</section>''')

# 4 ---- the one rule
S.append(f'''<section class="scene" data-scene="rule">{prog(1)}{ch("REMEMBER ONE THING", "The rule that helps most")}
<div class="card" style="left:110px;top:250px;width:1700px;height:280px;box-shadow:inset 0 0 0 5px #58c17c;padding:44px 50px" {g(0, w="पैसे लेने", fx="pop")}><p style="margin:0;font-size:32px">To <b style="color:#7fe0a0">receive</b> money:</p><div style="font:900 100px/1.25 'Inter Display',Inter;letter-spacing:-3px"><span {g(0, w="पिन")}>no PIN,</span> <span {g(0, w="क्यूआर")}>no QR scan</span></div></div>
<div class="lbl" style="left:115px;top:545px;font-size:24px" {g(0, w="रिज़र्व")}>Reserve Bank of India, BE(A)WARE booklet</div>
{card(110, 610, 830, 400, '<h3 style="font-size:40px"><span style="color:#ff8f8f">You enter the PIN for a payment</span></h3><p style="font-size:34px;margin-top:10px;color:#eef3fb">= money is going <b style="color:#ff8f8f">out</b></p>' + f'<div style="display:flex;gap:18px;margin-top:44px">{"".join(f"<span class=tag style=position:static;font-size:30px;background:#5a1420;color:#ffd0d0 {g(1, w=w, fx=chr(112) + chr(111) + chr(112))}>“{t}”</span>" for t, w in (("Refund", "रिफ़ंड"), ("Prize", "इनाम"), ("Cashback", "कैशबैक")))}</div><p style="font-size:27px;margin-top:26px" {g(1, w="कैशबैक")}>whatever the screen promises</p>', g(1, fx="pop"), "padding:38px 42px;box-shadow:inset 0 0 0 4px #ef4444aa")}
{card(980, 610, 830, 400, '<h3 style="font-size:40px;color:#ffd43b">Sometimes there is no PIN</h3><p style="font-size:31px;margin-top:14px;color:#eef3fb">UPI Lite: small amounts</p>' + f'<p style="font-size:31px;margin-top:8px;color:#eef3fb" {g(2, w="फ़िंगरप्रिंट")}>Fingerprint or face: some payments</p>' + f'<p style="font-size:38px;font-weight:800;margin-top:44px;color:#7fe0a0" {g(2, w="स्क्रीन")}>So read the screen before “Pay”</p>', g(2, w="यूपीआई लाइट", fx="pop"), "padding:38px 42px;box-shadow:inset 0 0 0 4px #ffd43b88")}</section>''')

# 5-8 ---- the seven scams
s1 = top("Buyer") + '<div style="padding-top:72px"><div class="msg5">Is the sofa still there? I will take it for ₹4,999.</div><div class="msg5">Scan this to receive the money 👇</div></div>' + qr("refund", 196, 49, 300)
s2 = top("Payment request") + '<div style="text-align:center;padding:92px 16px 0"><div style="font-size:64px">🏪</div><div style="font:800 24px Inter;margin-top:8px">Super Offer Store</div><div style="font:600 19px Inter;color:#5b6a80;margin-top:6px">asks you to pay</div><div style="font:900 56px Inter;margin-top:20px">₹1,999</div><div style="font:600 18px Inter;color:#5b6a80;margin-top:14px" ' + g(2, w="आज भी") + '>Note: cashback</div></div>' + f'<div style="position:absolute;left:18px;right:18px;bottom:96px;height:56px;border-radius:999px;border:3px solid #ef4444;color:#c22;text-align:center;font:800 23px/50px Inter" {g(3, w="कैंसल", fx="pulse")}>Decline</div>' + btn("Pay", "#9aa7bb")
s3 = '<div style="position:absolute;inset:0;background:#1f8a57;color:#fff;text-align:center;padding-top:110px"><div style="width:120px;height:120px;border-radius:50%;background:#fff;color:#1f8a57;margin:0 auto;font:900 80px/120px Inter">✓</div><div style="font:800 25px Inter;margin-top:26px">Payment successful</div><div style="font:900 54px Inter;margin-top:18px">₹2,500</div><div style="font:600 18px JB;margin-top:22px;opacity:.9">Ref 6365 9999 0000</div></div>' + f'<div style="position:absolute;left:10px;right:10px;top:430px;background:#ef4444;color:#fff;font:900 38px/70px Inter;text-align:center;transform:rotate(-8deg)" {g(0, w="पर आपके", fx="pop")}>FAKE</div>'
s4 = top("Messages") + '<div style="padding-top:72px"><div class="msg5" ' + g(2, w="बैंक जैसा", fx="pop") + '><b style="color:#5b6a80;font-size:17px">+91 98••• •••10</b><br>Your account is credited with ₹8,000.</div><div class="msg5" style="background:#ffe9b8">Sir, I sent ₹8,000 by mistake. Please return it fast, my mother is in hospital 🙏</div></div>' + f'<div style="position:absolute;left:16px;right:16px;bottom:34px;background:#13213a;color:#fff;border-radius:18px;padding:18px;font:700 21px/1.35 Inter;text-align:center" {g(3, w="अपना खाता", fx="pop")}>My bank app:<br><span style="color:#ff8f8f">no such money</span></div>'
s5 = '<div style="position:absolute;inset:0;background:#e9dcc4"></div><div style="position:absolute;left:0;right:0;top:34px;text-align:center;font:900 29px Inter;color:#7a3b12">Asha Tea Stall ☕</div>' + qr("shop_real", 236, 28, 110) + qr("shop_swapped", 236, 40, 128, g(0, w="चिपका", fx="pop"), col="#a3172b") + f'<div style="position:absolute;left:14px;right:14px;top:410px;background:#fff;border-radius:18px;padding:16px;font:600 20px/1.4 Inter;text-align:center" {g(1, w="नाम", fx="pop")}>Paying to<br><b style="font-size:27px;color:#c22">R. Quick Cash</b><br><span style="color:#5b6a80;font-size:17px">not Asha!</span></div>'
s6 = '<div style="position:absolute;inset:0;background:#16305a;color:#fff;text-align:center;padding-top:80px"><div style="font-size:84px">🎧</div><div style="font:800 26px Inter;margin-top:10px">“Bank Helpline”</div><div style="font:600 19px Inter;color:#b9cdf0;margin-top:6px">number from a search</div></div>' + f'<div style="position:absolute;left:14px;right:14px;top:310px;background:#fff;border-radius:18px;padding:18px;font:700 21px/1.4 Inter;text-align:center" {g(2, w="स्क्रीन", fx="pop")}>Share your screen with the caller?<div style="margin-top:14px;display:flex;gap:10px"><span style="flex:1;background:#e3e8f1;border-radius:999px;padding:10px">No</span><span style="flex:1;background:#ef4444;color:#fff;border-radius:999px;padding:10px">Allow</span></div></div>'
S.append(f'<section class="scene" data-scene="s12">{prog(1)}{ch("SCAMS 1 AND 2", "“You will get money”")}{half(60, 1, "Scan to receive", s1, "The buyer sends a code and says: scan it, and the money comes to you.", f'A scan sends money. It never brings money.<br><br><b {g(1, w="पैसे लेने हों")}>Give your UPI ID instead.</b>', 0, "ख़रीदार", "क्यूआर")}{half(970, 2, "A payment request", s2, f'Between two people, requests stopped in October 2025.<br><span {g(2, w="दुकानों वाली")}>From shops they are rare now, but can still come.</span>', "You did not order anything?<br><br><b>Decline the request.</b>", 2, "अक्टूबर", "जो चीज़")}</section>')
S.append(f'<section class="scene" data-scene="s34">{prog(1)}{ch("SCAMS 3 AND 4", "“The money is sent”")}{half(60, 3, "Fake screenshot", s3, "A green tick on the customer’s phone. Nothing in your account.", f'Look at <b>your</b> bank app, not at his screen.<br><br><b {g(1, w="पैसे दिखें")}>First the money, then the goods.</b>', 0, "नक़ली", "अपना बैंक")}{half(970, 4, "“Sent by mistake”", s4, "A call, a hurry, and a message that only looks like the bank.", f'Look in your account, not at the message.<br><br><span {g(3, w="पैसे सच में")}>Money really came? <b {g(3, w="अपने बैंक")}>Talk to your bank.</b> <span {g(3, w="ख़ुद मत")}>Do not send it back yourself.</span></span>', 2, "ग़लती", "अपना खाता")}</section>')
S.append(f'<section class="scene" data-scene="s56">{prog(1)}{ch("SCAMS 5 AND 6", "“It looks right”")}{half(60, 5, "A changed QR code", s5, "Somebody pastes his own code over the code of the shop.", f'Read the name before the PIN. Apps must show the name from the bank.<br><br><b {g(1, w="दुकानदार")}>Shops: check your code daily.</b>', 0, "चिपका", "स्क्रीन पर")}{half(970, 6, "Fake helpline", s6, "A number from the internet. He asks you to share your screen.", f'Take the number from your bank’s app or your card.<br><br><b {g(3, w="स्क्रीन शेयर")}>No screen sharing. <span {g(3, w="पिन या")}>No PIN, no OTP.</span></b>', 2, "इंटरनेट", "बैंक के ऐप")}</section>')
files = [("RTO-Challan.apk", "चालान"), ("KYC-Update.apk", "केवाईसी"), ("Wedding-Card.apk", "शादी")]
S.append(f'''<section class="scene" data-scene="s7">{prog(1)}{ch("SCAM 7", "“Just open this file”")}
{phone(120, 235, 800, top("Unknown number") + '<div style="padding-top:84px">' + "".join(f'<div class="msg5" style="display:flex;gap:16px;align-items:center;padding:20px 18px" {g(0, w=w, fx="pop")}><span style="font-size:48px">📄</span><div><b style="font-size:24px">{t.replace(".apk", f"<span style=color:#d11>.apk</span>")}</b><br><span style="color:#5b6a80;font-size:18px">Tap to open</span></div></div>' for t, w in files) + "</div>")}
<div class="big" style="left:620px;top:235px;font-size:230px;color:#ff8f8f" {g(0, w="डॉट ए-पी-के", fx="pop")}>.apk</div><div class="lbl" style="left:640px;top:510px;font-size:33px" {g(0, w="डॉट ए-पी-के")}>an app, not a photo and not a PDF</div>
{card(630, 610, 1180, 170, '<h3 style="font-size:44px;color:#ff8f8f">✗ Do not open it</h3><p style="font-size:30px;margin-top:8px">such an app can read your messages, OTPs too</p>', g(1, w="खोलिए", fx="pop"), "padding:32px 40px;box-shadow:inset 0 0 0 4px #ef4444aa")}
{card(630, 815, 1180, 170, '<h3 style="font-size:44px;color:#7fe0a0">✓ Only from your phone’s app store</h3><p style="font-size:30px;margin-top:8px">search for the app by its name yourself</p>', g(1, w="ऐप स्टोर", fx="pop"), "padding:32px 40px;box-shadow:inset 0 0 0 4px #58c17c")}</section>''')

# 9 ---- inside a code
part = lambda t, c, w, l=1: f'<span style="position:relative;color:{c}" {g(l, w=w)}>{t}</span>'
code = [("reader = cv2.QRCodeDetectorAruco()", typed(2, n=35)), ("text, _, _ = reader.detectAndDecode(image)", typed(2, w="पढ़ता", n=43)), ("part = parse_qs(urlsplit(text).query)", typed(2, w="पार्स", n=38)), ('to, amount = part["pa"][0], part["am"][0]', typed(2, w="हिस्से", n=42))]
S.append(f'''<section class="scene" data-scene="inside">{prog(2, (1,))}{ch("PART 2 · PYTHON", "A QR code is only text")}
{qr("refund", 300, 60, 250, g(0, fx="pop"), 20)}<svg class="arr"><defs><marker id="ua1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#ffd43b"/></marker></defs><path d="M380 400H470" stroke="#ffd43b" stroke-width="7" fill="none" marker-end="url(#ua1)" stroke-dasharray="100" data-len="100" {g(0, w="टेक्स्ट", fx="draw")}/></svg>
<div class="win" style="left:490px;top:250px;width:1370px;height:300px" {g(0, w="टेक्स्ट", fx="pop")}><div class="bar"><i></i><i></i><i></i><span class="nm">the text inside</span></div><div style="padding:24px 32px;font:600 34px/1.62 JB;color:#dbe6f5">upi://pay?{part("pa=refund.desk@example", "#ff8f8f", "पी-ए")}&amp;pn=Refund%20Department<br>&amp;{part("am=4999", "#ffd43b", "ए-एम")}&amp;cu=INR&amp;{part("tn=Scan%20to%20receive%20your%20refund", "#7fd0ff", "टी-एन")}</div></div>
{"".join(card(x, 580, w, 130, f'<b style="font:800 34px JB;color:{c}">{k}</b><p style="margin-top:6px;font-size:27px;color:#eef3fb">{t}</p>', g(1, w=q, fx="pop"), "padding:22px 28px") for x, w, k, c, t, q in ((60, 560, "pa", "#ff8f8f", "who gets the money", "पी-ए"), (650, 460, "am", "#ffd43b", "the amount", "ए-एम"), (1140, 720, "tn", "#7fd0ff", "a message: anybody can write “refund”", "टी-एन")))}
{editor(60, 740, 1050, 300, "qr_check.py (simplified)", code)}
<div class="card" style="left:1140px;top:740px;width:720px;height:300px;padding:28px 34px" {g(3, fx="pop")}><p style="margin:0;font-size:27px">216 test pictures<span {g(3, w="टेढ़ी")}>: turned, blurred, dark</span></p><div style="display:grid;grid-template-columns:1fr 1fr;margin-top:16px"><div {g(3, w="पहला", fx="pop")}><b style="font:900 104px/1 Inter Display,Inter;color:#ff8f8f">206</b><p style="font-size:25px;margin-top:8px">first way</p></div><div {g(3, w="नए", fx="pop")}><b style="font:900 104px/1 Inter Display,Inter;color:#58c17c">216</b><p style="font-size:25px;margin-top:8px">newer reader, 3 sizes</p></div></div></div></section>''')

# 10 ---- mistake
ok, bad = explain(CODES["shop_real"], "asha.tea@example"), explain(CODES["shop_swapped"], "asha.tea@example")
side = lambda x, name, uid, col, w: f'<div class="card" style="left:{x}px;top:250px;width:870px;height:470px" {g(1, w=w, fx="pop")}>{qr(name, 330, 34, 34, "", 18)}<div style="position:absolute;left:400px;top:54px;right:20px"><p style="margin:0;font-size:25px">Name in the code</p><b style="font:800 42px Inter">Asha Tea Stall</b><p style="margin:44px 0 0;font-size:25px">UPI ID</p><b style="font:700 31px JB;color:{col}" {g(1, w="आईडी अलग")}>{uid}</b></div></div>'
S.append(f'''<section class="scene" data-scene="mistake">{prog(2, (1,))}{ch("COMMON MISTAKE", "Trusting the name in the code")}
{side(60, "shop_real", "asha.tea@<br>example", "#58c17c", None)}{side(990, "shop_swapped", "quick.cash77@<br>example", "#ff8f8f", "दोनों में")}
{tag(1420, 640, "somebody else’s", g(1, w="किसी और", fx="pop"), "r", 29)}{tag(490, 640, "the real owner", g(1, w="किसी और", fx="pop"), "g", 29)}
{editor(60, 750, 870, 155, "qr_check.py", [("mine = upi[\"to\"] == my_id", typed(2, w="असली आईडी", n=27))])}
{card(60, 930, 870, 100, '<p style="margin:0;font-size:29px;color:#eef3fb">✍️ Anyone can write any name in a code</p>', g(2, w="कोई भी", fx="pop"), "padding:30px 34px")}
<div class="card" style="left:990px;top:750px;width:870px;height:280px;padding:30px 36px;box-shadow:inset 0 0 0 5px #ef4444;background:#4a1722" {g(2, w="साफ़", fx="pop")}><p style="margin:0;font-size:27px;color:#ffd0d0">🛡️ UPI Shield</p><div style="font:900 52px/1.2 'Inter Display',Inter;letter-spacing:-1.5px;margin-top:12px">{bad[1].replace(". ", ".<br>")}</div></div></section>''')

# 11 ---- money
S.append(f'''<section class="scene" data-scene="money">{prog(2, (1,))}{ch("FOR SHOPKEEPERS", "Did the money really come?")}
{card(60, 250, 760, 180, '<p style="margin:0;font-size:27px">UPI reference number on the screenshot</p><b style="font:800 58px JB;color:#ffd43b">6365 9999 0000</b>', g(0, w="रेफ़रेंस", fx="pop"), "padding:30px 36px")}{tag(640, 265, "12 digits", g(0, w="बारह", fx="pop"), "", 27)}
<div class="win" style="left:60px;top:460px;width:1010px;height:400px;background:#f7f9fc;color:#1d2838" {g(1, w="बैंक", fx="pop")}><div class="bar"><i></i><i></i><i></i><span class="nm">statement.csv (invented): columns Date, Details, Credit</span></div><div style="padding:14px 26px;font:600 24px/2.05 JB;white-space:pre"><b style="color:#5b6a80">Date        Details                      Credit</b>
2027-02-05  UPI/IN/636512340011/RAVI K      120
2027-02-05  UPI/IN/636512340078/MEENA S   2,500
2027-02-06  UPI/IN/636612340155/IMRAN A      50</div></div>
{card(1110, 250, 750, 200, '<p style="margin:0;font-size:27px">Number not found</p><b style="font:900 43px/1.25 Inter Display,Inter;color:#ff8f8f">The money has NOT come.<br>Do not give the goods yet</b>', g(1, w="लाल", fx="pop"), "padding:26px 34px;box-shadow:inset 0 0 0 4px #ef4444")}
{card(1110, 480, 750, 180, '<p style="margin:0;font-size:27px">Screenshot says ₹5,000</p><b style="font:900 43px/1.3 Inter Display,Inter;color:#ffd43b">Only Rs 50.00 came</b>', g(1, w="कम आई", fx="pop"), "padding:32px 34px;box-shadow:inset 0 0 0 4px #ffd43b99")}
{card(1110, 690, 750, 170, '<p style="margin:0;font-size:27px">Found, same amount</p><b style="font:900 43px/1.3 Inter Display,Inter;color:#58c17c">Rs 2,500.00 came</b>', g(1, w="पकड़", fx="pop"), "padding:28px 34px;box-shadow:inset 0 0 0 4px #58c17c")}
{card(60, 890, 1800, 120, '<p style="margin:0;font-size:33px;color:#eef3fb">📱 Payment just now? <b style="color:#ffd43b">Look in your bank app.</b> <span style="color:#9fb3cf" ' + g(2, w="स्टेटमेंट") + '>A statement can be a little old.</span></p>', g(2, fx="pop"), "padding:36px 36px")}</section>''')

# 12 ---- run
scr = lambda x, y, w, n, a, h: f'<div class="win" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {a}><div class="bar"><i></i><i></i><i></i><span class="nm">localhost:8501</span></div><img class="i-{n}"></div>'
S.append(f'''<section class="scene" data-scene="run">{prog(2, (1,))}{ch("RUN IT", "UPI Shield on your laptop")}
<div class="win term" style="left:60px;top:250px;width:700px;height:170px"><div class="bar"><i></i><i></i><i></i><span class="nm">Terminal</span></div><div class="body" style="font-size:30px"><span class="cl" {typed(0, w="स्ट्रीमलिट", n=24)}><span class="ps">$</span> streamlit run app.py</span></div></div>
{scr(800, 235, 1060, "empty", g(0, w="ब्राउज़र", until=1, fx="pop"), 660)}{scr(800, 235, 800, "refund", g(1, fx="pop"), 800)}<div style="position:absolute;left:812px;top:851px;width:776px;height:76px;border:6px solid #ffd43b;border-radius:16px" {g(1, w="जवाब", fx="pop")}></div>
{card(60, 450, 700, 150, '<h3 style="font-size:34px">Three tabs</h3><p style="font-size:27px;margin-top:4px">a code, your own code, a payment</p>', g(0, w="तीन टैब", fx="pop"), P)}
{card(60, 630, 700, 150, '<h3 style="font-size:34px;color:#7fe0a0">🔒 Nothing leaves your laptop</h3><p style="font-size:27px;margin-top:4px" ' + g(1, w="फ़ोटो कहीं") + '>no upload, no account, no API key</p>', g(1, w="लैपटॉप", fx="pop"), P)}
{card(60, 810, 700, 225, '<h3 style="font-size:34px;color:#ffd43b">What it cannot do</h3><p style="font-size:28px;margin-top:8px;color:#eef3fb"><span ' + g(2, w="ईमानदार") + '>It cannot tell you if a person is honest.</span> <span ' + g(2, w="वो सिर्फ़") + '>It only tells you what a code will do.</span></p>', g(2, fx="pop"), "padding:28px 30px;box-shadow:inset 0 0 0 4px #ffd43b88")}</section>''')

# 13 ---- money gone
S.append(f'''<section class="scene" data-scene="lost">{prog(3, (1, 2))}{ch("PART 3", "If the money is gone")}
<div class="card" style="left:60px;top:250px;width:780px;height:520px;text-align:center;background:#7a1626;box-shadow:inset 0 0 0 5px #ef4444;padding-top:44px" {g(0, w="तुरंत", fx="pop")}><p style="margin:0;font-size:36px;color:#ffd0d0">📞 Call at once</p><div style="font:900 270px/1.15 'Inter Display',Inter;letter-spacing:-12px" {g(0, w="एक नौ", fx="pop")}>1930</div><p style="font-size:29px;color:#ffd0d0" {g(0, w="सरकार")}>the government’s cyber helpline</p></div>
{card(880, 250, 980, 150, '<div style="display:flex;gap:26px;align-items:center"><span style="font-size:64px">🏦</span><div><h3 style="font-size:38px">Tell your bank</h3><p style="font-size:27px;margin-top:4px">with the number from its app or your card</p></div></div>', g(1, w="बैंक", fx="pop"), "padding:28px 34px")}
{card(880, 435, 980, 150, '<div style="display:flex;gap:26px;align-items:center"><span style="font-size:64px">🌐</span><div><h3 style="font:800 40px JB;color:#ffd43b">cybercrime.gov.in</h3><p style="font-size:27px;margin-top:4px">write the complaint, keep its number</p></div></div>', g(1, w="साइबर", fx="pop"), "padding:28px 34px")}
{card(880, 620, 980, 150, '<div style="display:flex;gap:26px;align-items:center"><span style="font-size:64px">🗂️</span><div><h3 style="font-size:38px">Keep the proof</h3><p style="font-size:27px;margin-top:4px">reference number, time, screenshots</p></div></div>', g(1, w="रेफ़रेंस", fx="pop"), "padding:28px 34px")}
{card(60, 810, 1040, 200, '<h3 style="font-size:36px">🔎 Suspect Search, on the same website</h3><p style="font-size:29px;margin-top:10px;color:#eef3fb">check a phone number before you trust it</p>', g(2, w="सस्पेक्ट", fx="pop"), "padding:40px 38px")}
{card(1140, 810, 720, 200, '<h3 style="font-size:36px;color:#ffd43b">Not in the list?</h3><p style="font-size:29px;margin-top:10px;color:#eef3fb">That does not mean it is safe</p>', g(2, w="न मिले", fx="pop"), "padding:40px 38px;box-shadow:inset 0 0 0 4px #ffd43b88")}</section>''')

# 14 ---- cinematic: seven doors around us
D = [("🔳", "Scan to receive", "A scan sends money"), ("🏪", "Payment request", "Decline it"), ("🖼️", "Fake screenshot", "Look in your account"), ("🙏", "“Sent by mistake”", "Talk to your bank"), ("☕", "Changed QR code", "Read the name"), ("🎧", "Fake helpline", "Only the bank’s number"), ("📄", "App file (.apk)", "Never open it")]
door = lambda i, e, t, s: f'<div class="door" data-i="{i}"><u>{i + 1}</u><div class="in5"><em>{e}</em><b>{t}</b></div><div class="lf a"></div><div class="lf b"></div><div class="ok5"><i>✓</i><span>{s}</span></div></div>'
S.append(f'''<section class="scene" data-scene="demo">{V2CSS}{prog(None, (1, 2, 3))}{ch("REMEMBER ALL SEVEN", "Seven doors")}
<div class="cine" data-live="ucine"><div class="st3"><div class="w3">
<div style="position:absolute;left:-2400px;top:-2400px;width:4800px;height:4800px;border-radius:50%;transform:translate3d(0,470px,0) rotateX(90deg);background:repeating-radial-gradient(circle,#3d7dff2b 0 4px,transparent 4px 170px)"></div>
{"".join(door(i, *x) for i, x in enumerate(D))}
<div class="panel5 key5" style="left:-300px;top:-300px;width:600px;height:600px;border-radius:50%;background:radial-gradient(circle,#1f8a57,#0c2f1e);box-shadow:0 0 0 10px #58c17c,0 0 160px #58c17c88;padding-top:120px;opacity:0"><div style="font-size:150px;line-height:1.1">🔑</div><div style="font:900 74px/1.1 'Inter Display',Inter;letter-spacing:-2px;margin-top:16px">Stop.<br>Then read.</div></div>
</div></div><div class="vig"></div>
<svg class="grain" width="2020" height="1180"><defs><pattern id="gr7" width="512" height="512" patternUnits="userSpaceOnUse">{grain}</pattern></defs><rect class="grr" width="2020" height="1180" fill="url(#gr7)"/></svg>
<div class="bars"><i class="bt" style="top:0"></i><i class="bb" style="bottom:0"></i></div><div class="capt"><b>01</b><span></span></div></div></section>''')

# 15 ---- repo
S.append(f'''<section class="scene" data-scene="repo">{prog(None, (1, 2, 3))}{ch("THE CODE", "Free on GitHub")}
<div class="win term" style="left:70px;top:260px;width:960px;height:330px"><div class="bar"><i></i><i></i><i></i><span class="nm">Terminal</span></div><div class="body" style="font-size:29px;line-height:1.75"><span class="cl" {typed(0, w="क्लोन", n=32)}><span class="ps">$</span> git clone &lt;link below the video&gt;</span><span class="cl" {typed(0, w="रिक्वायरमेंट्स", n=34)}><span class="ps">$</span> pip install -r requirements.txt</span><span class="cl" {typed(0, w="चला", n=24)}><span class="ps">$</span> streamlit run app.py</span></div></div>
<div class="gh" style="left:1070px;top:260px;width:780px;height:330px" {g(0, w="गिटहब", fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} projects / <b>upi-shield</b></div>{"".join(f'<div class="row" style="font-size:25px;padding:16px 24px"><span>📄 {a}</span><span>{b}</span></div>' for a, b in (("qr_check.py", "reads the code"), ("money_check.py", "finds the payment"), ("app.py", "the three tabs"), ("make_samples.py", "practice codes")))}</div>
{editor(70, 630, 960, 200, ".gitignore", [("# never put a real statement on GitHub", typed(1, w="स्टेटमेंट", n=38)), ("my_*", typed(1, w="गिट-इग्नोर", n=6))])}
{card(1070, 630, 780, 200, '<h3 style="font-size:38px;color:#ff8f8f">✗ Your real statement or QR</h3><p style="font-size:29px;margin-top:12px;color:#eef3fb">name the files my_… and Git skips them</p>', g(1, w="कभी मत", fx="pop"), "padding:44px 36px;box-shadow:inset 0 0 0 4px #ef4444aa")}
<div class="gh" style="left:70px;top:870px;width:1780px;height:140px" {g(2, fx="pop")}><div class="hd">{icon("githubactions", 30)} Actions</div><div class="row" style="font-family:Inter;font-size:30px;padding:20px 26px" {g(2, w="विंडोज़")}><span><span style="color:#3fb950">✓</span> 29 tests passed</span><span style="font-size:27px">Windows and Linux</span></div></div></section>''')

# 16 + 17 ---- challenge, outro
S.append(f'''<section class="scene" data-scene="challenge">{prog(None, (1, 2, 3))}{ch("YOUR TURN", "The challenge")}
{card(130, 280, 800, 330, '<span class="num">1</span><h3 style="font-size:40px">The answer in Hindi</h3><p style="font-size:34px;margin-top:22px;color:#ff8f8f" class="hin">“आप ₹4,999 देंगे।”</p>', g(0, w="हिंदी", fx="pop"), "padding:36px 40px;font-family:Inter,'Noto Sans Devanagari'")}
{card(990, 280, 800, 330, '<span class="num">2</span><h3 style="font-size:40px">Let the tool speak</h3><p style="font-size:34px;margin-top:22px">🔊 easy for grandparents</p>', g(0, w="बोलकर", fx="pop"), "padding:36px 40px")}
{card(130, 660, 1660, 160, '<h3 style="font-size:42px">👨‍👩‍👧‍👦 Send this video to your family group</h3><p style="font-size:29px;margin-top:8px">one person stopped in time is enough</p>', g(1, w="परिवार", fx="pop"), "padding:30px 40px;box-shadow:inset 0 0 0 4px #58c17c")}
<div class="card" style="left:130px;top:860px;width:1660px;padding:26px 40px" {g(1, w="गिटहब", fx="pop")}><p style="margin:0;font:600 26px Inter;color:#9fb3cf">💬 Comment</p><h3 style="font:600 32px JB;margin-top:10px">My version → github.com/&lt;you&gt;/upi-shield</h3></div></section>''')
S.append(f'''<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:290px;width:1660px;font-size:70px" {g(0)}>“A cheat is always <span {g(0, w="जल्दी")}>in a hurry.</span></div><div class="quote" style="left:130px;top:440px;width:1660px;color:#ffd43b;font-size:70px" {g(0, w="एक मिनट")}>Wait one minute, <span {g(0, w="किसी अपने")}>and ask someone you trust.”</span></div>
{card(130, 770, 1000, 150, '<p style="margin:0">Ideas for later</p><h3>“Digital arrest”: 5 signs</h3>', g(1, w="डिजिटल", fx="pop"), "padding:22px 30px")}<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div></section>''')

JS = """
(function(){
const cl=(x)=>Math.max(0,Math.min(1,x)),eo=(x)=>1-Math.pow(1-cl(x),3),io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},sm=(a,b,x)=>cl((x-a)/(b-a));
const back=(x)=>{x=cl(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const cam=(K,t)=>{let c=K[0][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];c={};for(const k in A)c[k]=A[k]+(B[k]-A[k])*u;}if(t>=K[K.length-1][0])c=K[K.length-1][1];return c;};
const place=(w,c,t)=>{const q=Math.sin(t*.8)*.7;w.style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+q*.3}deg) rotateY(${c.yaw+q}deg) rotateZ(${c.roll||0}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;};
const cap=(e,list,at,t,on)=>{let i=0;at.forEach((x,k)=>{if(t>=x)i=k});e.querySelector('b').textContent='0'+(i+1);e.querySelector('span').textContent=list[i];const q=t-at[i];e.style.opacity=on*cl(q/.35);e.style.transform=`translateX(${(1-eo(q/.5))*-30}px)`;};
const V=(d,yaw,pitch,roll,x,y,z)=>({x:x||0,y:y||0,z:z||0,d,yaw,pitch,roll:roll||0});
window.LIVE.uhook=function(el,t,s){
 const st=s.steps,L=s.lens,q=(x)=>el.querySelector(x),m=st[0]+L[0]*.5,r=st[1]+L[1]*.42,b=st[2]-.3;
 // straight down on the code, then low between its towers while the coins leave, up again for the truth
 place(q('.w3'),cam([[0,V(-520,0,0,34,-60,40)],[1.9,V(120,0,0,0,0,-70)],[m,V(60,-10,4,0,0,-60)],[m+1.5,V(-250,-38,46,8,0,60)],[st[1],V(-330,-20,56,3,30,40)],[r-.4,V(-60,24,34,-4,0,0)],[r+.9,V(120,0,0,0,0,-40)],[b,V(60,5,-2,0,0,-30)],[b+1.4,V(230,-16,8,0,0,45)],[s.dur+1,V(320,-9,6,0,0,55)]],t),t);
 const up=io(sm(m-.2,m+1.5,t))*(1-.55*io(sm(r-.6,r+.5,t))),red=sm(r-.2,r+.4,t);
 el.querySelectorAll('.lay').forEach((e,k)=>{e.style.transform=`translateZ(${6+k*17*up}px)`;e.style.filter=red>0?`hue-rotate(${-215*red*(k<11?1:0)}deg) saturate(${1+.6*red})`:'none';if(k===11)e.querySelector('path').setAttribute('fill',red>.5?'#ffb4b4':'#eaf2ff');});
 el.querySelectorAll('.coin').forEach((c,i)=>{const a=m+.7+i*.42,u=sm(a,a+2.1,t),x=-430+860*u,z=250+Math.sin(Math.PI*u)*170;c.style.opacity=u>0&&u<1?Math.min(1,u*8,(1-u)*6):0;c.style.transform=`translate3d(${x}px,${-150+((i*137)%300)}px,${z}px) rotateY(${t*260+i*50}deg)`;});
 const lb=q('.lab');lb.style.opacity=sm(1.1,1.5,t)*(1-sm(m+.1,m+.5,t));lb.style.transform='translateZ(30px)';
 const bm=q('.beam');bm.style.opacity=t>r-1.5&&t<r?1:0;bm.style.transform=`translate3d(0,${-360+720*sm(r-1.5,r,t)}px,240px)`;
 const tr=q('.truth'),tu=back(sm(r+.25,r+.85,t));tr.style.opacity=sm(r+.25,r+.45,t);tr.style.transform=`translate3d(0,${-20*0}px,${250}px) scale(${.6+.4*tu})`;
 q('.st3').style.filter=`blur(${(3*Math.max(0,1-Math.abs(t-m-.7)/.5)).toFixed(2)}px)`;
 cap(q('.hcap'),['The code says: refund','Your money leaves','Python reads the code first','Seven scams, one rule'],[.3,m+.5,st[1]+.2,b+.4],t,1-sm(st[2]+L[2]*.08,st[2]+L[2]*.14,t));
 el.querySelectorAll('.hchips .chip').forEach((c,i)=>{const at=st[2]+L[2]*[.17,.6,.86][i],q=back(sm(at,at+.4,t));c.style.opacity=sm(at,at+.2,t);c.style.transform=`translateY(${(1-q)*40}px)`;});
};
window.LIVE.ucine=function(el,t,s){
 const st=s.steps,L=s.lens,on=sm(.05,.8,t),R=1330,A=360/7;el.style.opacity=on;
 el.querySelectorAll('.bars i').forEach(b=>b.style.height=100*io(sm(.2,1.2,t))+'px');
 // we stand in the middle and turn from door to door; at the end we rise and see the whole ring
 const T=[st[1]+L[1]*.08,st[1]+L[1]*.6,st[2]+L[2]*.06,st[2]+L[2]*.5,st[3]+L[3]*.02,st[3]+L[3]*.32,st[3]+L[3]*.72],K=[[0,{x:0,y:-60,z:0,d:-700,yaw:-A*1.5,pitch:-16,roll:0}],[T[0]-.5,{x:0,y:0,z:0,d:-960,yaw:-A*.12,pitch:-1,roll:0}]];
 T.forEach((x,i)=>{K.push([x+.15,{x:0,y:0,z:0,d:-1040,yaw:A*i,pitch:0,roll:0}]);if(i<6)K.push([Math.max(x+.2,T[i+1]-.55),{x:0,y:0,z:0,d:-1070,yaw:A*i+2,pitch:0,roll:0}]);});
 K.push([st[4]-.3,{x:0,y:0,z:0,d:-1060,yaw:A*6+3,pitch:0,roll:0}]);K.push([st[4]+1.7,{x:0,y:-40,z:0,d:1750,yaw:A*7+150,pitch:-27,roll:0}]);K.push([st[4]+L[4]+.7,{x:0,y:-40,z:0,d:1600,yaw:A*7+185,pitch:-23,roll:0}]);
 const c=cam(K,t);place(el.querySelector('.w3'),c,t);
 el.querySelectorAll('.door').forEach((d,i)=>{d.style.transform=`rotateY(${-A*i}deg) translateZ(${-R}px)`;const u=eo(sm(T[i]+.55,T[i]+1.05,t)),k=sm(T[i]+.95,T[i]+1.3,t);
  d.querySelector('.a').style.transform=`translateX(${-101*(1-u)}%)`;d.querySelector('.b').style.transform=`translateX(${101*(1-u)}%)`;d.querySelector('.ok5').style.opacity=k;d.querySelector('.ok5').style.transform=`scale(${.7+.3*back(k)})`;
  const f=Math.cos((c.yaw-A*i)*Math.PI/180)>.05||t<st[4]+.2;d.querySelector('.ok5').style.visibility=d.querySelector('u').style.visibility=f?'visible':'hidden';
  d.style.boxShadow=u>.5?'0 0 0 6px #58c17c,0 0 70px #58c17c66':'0 0 0 6px #ef4444,0 0 70px #ef444455';});
 const key=el.querySelector('.key5'),ku=back(sm(st[4]+L[4]*.45,st[4]+L[4]*.45+.6,t));key.style.opacity=sm(st[4]+L[4]*.45,st[4]+L[4]*.45+.25,t);key.style.transform=`rotateY(${-c.yaw}deg) scale(${.6+.5*ku})`;
 cap(el.querySelector('.capt'),['Seven scams are seven doors','A scan sends money. Decline requests','Your account, not a screenshot','Read the name. Real helpline. No app files','All closed, with one key'],[.3,st[1],st[2],st[3],st[4]],t,on);
 const f=Math.floor(t*25);el.querySelector('.grr').setAttribute('transform',`translate(${-(f*137)%512} ${-(f*91)%512})`);
};})();
"""

for part_ in S:                                                            # every cue word must really be spoken in its line
    k = re.search(r'data-scene="(\w+)"', part_)[1]
    for t in re.findall(r"<[^>]*data-s=[^>]*>", part_):
        s, w = re.search(r'data-s="(\d+)"', t)[1], re.search(r'data-w="([^"]+)"', t)
        if k != "intro" and (int(s) >= len(SAY[k]) or (w and w[1] not in val(SAY[k][int(s)]))): raise SystemExit(f"{k} line {s}: '{w and w[1]}' is not spoken")
page = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}.ed .body,.term .body,.json,.card h3{{font-variant-ligatures:none;font-feature-settings:"calt" 0,"liga" 0}}</style></head><body><div class="bgfx"></div>
<div class="brand"><img src="../../assets/brand/logo_v2.png" style="height:56px">Python for <i>AI</i></div>
{"".join(S)}<script>{LIVEJS}{JS}</script></body></html>'''
(HERE / "templates" / "pfa_upi_scams.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S))
