#!/usr/bin/env python3
"""The thumbnails with the owner's picture (plan/thumbnails.md):   python3 studio/owner_thumbs.py [video ...]
Needs studio/private/owner_line.png, his cut-out picture. It is not in the repository. Writes studio/assets/thumbs/<video>_thumb.jpg."""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

T = Path(__file__).resolve().parent / "assets/thumbs"
Y, G, R, C = ("#ffdc4d", "#ffc91f"), ("#5ee08d", "#3fca74"), ("#ff8a66", "#ff6f47"), ("#7ee7ff", "#4fd3f5")
card = lambda x, y, w, more, body: f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;{more}">{body}</div>'
real = lambda f, x, y, w, more="": f'<img class="real" src="real/{f}.jpg" style="left:{x}px;top:{y}px;width:{w}px;{more}">'
big = lambda x, y, t, s=70, c="#fff", more="": f'<div class="big" style="left:{x}px;top:{y}px;font-size:{s}px;color:{c};{more}">{t}</div>'
ORB = """<svg class="ring" width="220" height="220" viewBox="-130 -130 260 260"></svg><script>{const s=document.querySelector('.ring');let h='<circle r="84" fill="#0d2347" stroke="#58c9f5" stroke-width="8"/>';for(let i=0;i<48;i++){const a=i*Math.PI/24,r=100+24*Math.abs(Math.sin(i*1.7)*Math.cos(i*.6));h+=`<line x1="${94*Math.cos(a)}" y1="${94*Math.sin(a)}" x2="${r*Math.cos(a)}" y2="${r*Math.sin(a)}" stroke="#58c9f5" stroke-width="7" stroke-linecap="round"/>`}
h+='<rect x="-18" y="-52" width="36" height="66" rx="18" fill="#fff"/><path d="M-34 -6Q-34 32 0 32Q34 32 34 -6M0 32V52M-22 52H22" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"/>';s.innerHTML=h}</script>"""
O = ("#ffb35c", "#ff9a2e")
V2, INK, BLUE = ("#c79bff", "#b07cf7"), "#0a1020", "#2f6be0"
PHONE = "height:264px;border-radius:26px;border-color:#05080f;box-shadow:0 0 0 4px #fff"
tag = lambda x, y, t, bg="#ffd43b", c=None, s=46: f'<div class="tag" style="left:{x}px;top:{y}px;background:{bg};color:{c or ("#fff" if bg == BLUE else INK)};font-size:{s}px">{t}</div>'
# the topic in one or two lines, their sizes, the box, its size, rays, glow on the left, and a real picture of the result.
# Test for every new one: somebody who sees only the picture must be able to say what he gets in the video
V = {
    "pfa_jarvis": ("BUILD YOUR|JARVIS", "88|136", "WORKS OFFLINE", 82, Y, "#1d3f86", ORB + '<div class="say" style="left:290px;top:446px;background:#ffd43b">जार्विस, टाइम बताओ</div><div class="say" style="left:330px;top:546px;background:#e8f1ff">अभी 4 बजकर<br>7 मिनट हुए हैं</div>' + tag(64, 650, "in Python", BLUE, "#fff", 38)),
    "pfa_upi_scams": ("UPI SCAM|DETECTOR", "116|112", "FAKE REFUND!", 90, R, "#6b1f24", '<img class="qr" src="upi_refund.jpg"><div class="stamp">SCAM</div>' + big(330, 452, "Scan it? You PAY", 46) + big(328, 508, "₹4,999", 92, "#ff5b50") + tag(330, 626, "Build it in Python", BLUE, "#fff", 34)),
    "pfa_xlookup": ("XLOOKUP|vs VLOOKUP", "124|92", "WRONG PRICE!", 92, G, "#175241", card(56, 446, 262, "background:#c0392b;color:#fff;height:172px", "<small>VLOOKUP</small><b>₹215 ✗</b>") + card(342, 446, 262, "background:#1f8f56;color:#fff;height:172px", "<small>XLOOKUP</small><b>₹260 ✓</b>") + tag(64, 634, "Excel: which one to use?", "#fff", INK, 42)),
    "pfa_excel_auto": ("EXCEL REPORT|EVERY DAY", "92|118", "BY ITSELF", 108, O, "#1f3f8f", real("sheet", 50, 440, 620) + tag(300, 604, "⏰ 7:13 AM", "#ffd43b", None, 64) + tag(56, 640, "with Python", BLUE, "#fff", 36)),
    "pfa_excel_dash": ("EXCEL|DASHBOARD", "126|106", "WITH PYTHON", 92, G, "#1b5e3b", real("dash", 50, 440, 610)),
    "pfa_phone_app": ("MAKE AN APP|ON YOUR PHONE", "102|82", "NO LAPTOP", 108, C, "#14505f", real("app", 66, 432, 200, PHONE) + big(310, 470, "My expense app", 46) + big(308, 540, "25 lines", 76, "#ffd43b") + big(310, 628, "of code", 50)),
    "pfa_phone_python": ("SHARE YOUR|PYTHON APP", "96|104", "WITH ONE LINK", 86, V2, "#3a1d6e", '<div class="link">🔗 my-app.streamlit.app</div>' + real("pyapp", 66, 524, 150, "height:190px;border-radius:20px;border-color:#05080f;box-shadow:0 0 0 4px #fff") + big(250, 548, "Made on a phone", 46) + big(250, 614, "16 lines of code", 46, "#ffd43b")),
    "pfa_free_website": ("YOUR OWN|WEBSITE", "100|130", "FREE, ONLINE", 90, Y, "#4b2a86", '<div class="web"><div class="url"><i></i><i></i><i></i>yourname.github.io</div><img src="real/website.jpg"></div>' + big(480, 482, "HTML", 54) + big(480, 548, "+ Claude", 38, "#ffd43b")),
    "pfa_research_agent": ("BUILD AN|AI AGENT", "96|126", "FINDS THE SOURCE", 70, Y, "#1d3f86", '<div class="ask">You: Why do we yawn?</div><div class="ans"><mark>“…muscles are fully stretched…”</mark><br><b style="color:#1a7f45">✓ Source: Wikipedia</b></div>' + tag(64, 644, "in Python, free", BLUE, "#fff", 40)),
    "pfa_weather_alert": ("RAIN ALERT|ON YOUR PHONE", "104|78", "BEFORE IT RAINS", 76, C, "#173a7a", '<div class="say" style="left:60px;top:440px;background:#e8f1ff;font-family:Inter;font-size:42px;line-height:1.25">📩 Take an umbrella! ☔<br>Rain at 2 PM</div>' + tag(64, 612, "Build it in Python", BLUE, "#fff", 54)),
    "pfa_claude_cronjob": ("PYTHON CHECKS|YOUR WEBSITE", "88|98", "WHILE YOU SLEEP", 80, V2, "#3b2a7a", '<div class="say" style="left:60px;top:440px;background:#e8f1ff;font-family:Inter;font-size:46px;line-height:1.25">📩 New message:<br><span style="color:#c81e1e">your shop page is gone!</span></div>' + tag(64, 628, "Build it free in Python", BLUE, "#fff", 47)),
    "pfa_jarvis_control": ("JARVIS OPENS|MY FILES", "92|108", "BY VOICE", 84, C, "#1d3f86", '<div class="say" style="left:60px;top:440px;background:#ffd43b;font-size:46px">🎙️ मेरा रिज़्यूमे खोलो</div><div class="say" style="left:60px;top:534px;background:#e8f1ff;font-family:Inter;font-size:46px">📄 Resume.pdf opens ✓</div>' + tag(64, 636, "in Python, free", BLUE, "#fff", 46)),
    "pfa_lead_form": ("WHICH CUSTOMER|TO CALL FIRST?", "76|84", "FREE AI SORTS", 76, O, "#3a2a4d", '<div class="say" style="left:60px;top:424px;background:#ff6f47;color:#fff;font-family:Inter;font-size:42px">🔥 HOT: 8 lehengas</div><div class="say" style="left:60px;top:500px;background:#ffdc4d;font-family:Inter;font-size:42px">🙂 WARM: price?</div><div class="say" style="left:60px;top:576px;background:#bfe3ff;font-family:Inter;font-size:42px">❄️ COLD: job please</div>' + tag(64, 656, "Build it in Python", BLUE, "#fff", 38)),
    "pfa_mini_crm": ("NEVER FORGET|A CUSTOMER", "92|100", "YOUR OWN CRM", 80, V2, "#3b2a7a", '<div class="say" style="left:60px;top:432px;background:#fff;font-family:Inter;font-size:42px;line-height:1.42"><b>Call today:</b><br>☎️ Neha, 14,500<br>☎️ Meera, 40 T-shirts</div>' + tag(64, 644, "Python + SQLite, free", BLUE, "#fff", 42)),
    "pfa_whatsapp_bot": ("WHATSAPP BOT|FOR A SHOP", "92|104", "FREE AI + PYTHON", 72, G, "#14503a", '<div class="say" style="left:60px;top:440px;background:#2f6be0;color:#fff;font-family:Inter;font-size:44px">Sunday ko khula hai?</div><div class="say" style="left:110px;top:530px;background:#e8f1ff;font-family:Inter;font-size:44px">🤖 Yes, 10 am to 8 pm</div>' + tag(64, 636, "the official way", "#ffd43b", None, 46)),
    "pfa_person_alert": ("SOMEONE AT|YOUR DOOR?", "92|98", "AI SENDS A PHOTO", 72, G, "#175241", real("door", 66, 432, 212, PHONE) + big(312, 452, "📩 New photo:", 44) + big(312, 512, "Person at", 52, "#ffd43b") + big(312, 566, "the door", 52, "#ffd43b") + tag(306, 642, "Build it in Python", BLUE, "#fff", 40)),
    "pfa_phone_distraction": ("PHONE WHILE|STUDYING?", "92|110", "AI CATCHES IT", 92, R, "#6b1f24", real("yolo", 52, 440, 430) + big(500, 466, "📩", 50) + big(500, 528, "Put me", 38) + big(500, 572, "down!", 42, "#ffd43b") + tag(64, 646, "Build it in Python", BLUE, "#fff", 40)),
}
CSS = """*{box-sizing:border-box;margin:0}body{width:1280px;height:720px;overflow:hidden;background:#0a1020;font-family:Inter,sans-serif;color:#fff;position:relative}
.l,.y,.edge{position:absolute;inset:0}.y{clip-path:polygon(64% 0,100% 0,100% 100%,54% 100%)}.edge{background:#fff;clip-path:polygon(63.2% 0,64.2% 0,54.2% 100%,53.2% 100%)}
.me{position:absolute;right:-88px;bottom:-50px;height:640px;filter:drop-shadow(0 0 24px #0009)}
h1{position:absolute;left:44px;top:66px;height:196px;display:flex;flex-direction:column;justify-content:center;gap:2px;font-family:'Inter Display',Inter;font-weight:900;line-height:.94;letter-spacing:-.035em;text-shadow:0 8px 0 #000a;white-space:nowrap}
h2{position:absolute;left:44px;top:278px;height:128px;display:flex;align-items:center;background:#ffd43b;color:#0a1020;font-family:'Inter Display',Inter;font-weight:900;line-height:1;letter-spacing:-.03em;padding:0 28px 4px;border-radius:16px;transform:rotate(-2deg);box-shadow:0 14px 34px #000a;white-space:nowrap}
.ring{position:absolute;left:70px;top:440px}.hi{position:absolute;left:290px;top:490px;font:900 46px/1.3 'Noto Sans Devanagari';text-shadow:0 5px 0 #000a}
.brand{position:absolute;left:46px;top:22px;display:flex;align-items:center;gap:10px;font:800 24px Inter}.brand img{width:36px}.brand i{font-style:normal;color:#ffd43b;margin-left:-4px}
.big{position:absolute;font-family:'Inter Display',Inter;font-weight:900;line-height:1;letter-spacing:-.02em;white-space:nowrap;text-shadow:0 5px 0 #000a}
.card{position:absolute;height:226px;background:#fff;color:#13213a;border-radius:24px;box-shadow:0 20px 50px #000a;transform:rotate(-2deg);padding:22px 20px;text-align:center}.card small{display:block;font:800 36px Inter}.card b{display:block;font:900 58px/1.75 'Inter Display',Inter;letter-spacing:-.03em;white-space:nowrap}
.real{position:absolute;border:6px solid #fff;border-radius:16px;transform:rotate(-2deg);box-shadow:0 20px 50px #000c;object-fit:cover;object-position:top;max-height:266px}
.tag{position:absolute;background:#ffd43b;color:#0a1020;border-radius:14px;padding:8px 20px 10px;font:900 46px/1.1 'Inter Display',Inter;transform:rotate(-2deg);box-shadow:0 12px 30px #000b;white-space:nowrap}
.say{position:absolute;color:#0a1020;border-radius:24px;padding:12px 24px;font:800 40px/1.3 'Noto Sans Devanagari';white-space:nowrap;box-shadow:0 12px 30px #0009}
.stamp{position:absolute;left:44px;top:530px;color:#fff;background:#e0262a;border:5px solid #fff;border-radius:12px;padding:2px 18px;font:900 66px/1.1 'Inter Display',Inter;transform:rotate(-14deg);box-shadow:0 12px 30px #000b}
.link{position:absolute;left:56px;top:440px;background:#fff;color:#1f55c4;border-radius:99px;padding:12px 30px;font:800 40px/1.2 Inter;box-shadow:0 12px 30px #0009;white-space:nowrap}
.web{position:absolute;left:54px;top:438px;width:400px;height:264px;overflow:hidden;border:6px solid #fff;border-radius:18px;transform:rotate(-2deg);box-shadow:0 20px 50px #000c;background:#0f3a34}.web img{width:100%;display:block;margin-top:-6px}.url{position:relative;background:#e6ecf6;color:#13213a;height:46px;display:flex;align-items:center;gap:8px;padding:0 14px;font:800 26px Inter}.url i{width:13px;height:13px;border-radius:50%;background:#8fa3c0}
.ans{position:absolute;left:60px;top:526px;background:#e8f1ff;color:#13213a;border-radius:24px;padding:10px 24px 12px;font:700 31px/1.45 Inter;white-space:nowrap;box-shadow:0 12px 30px #0009}.ans mark{background:#ffd43b;padding:0 8px;border-radius:6px}
.lab{position:absolute;left:262px;top:500px;color:#0a1020;font:900 30px/1 Inter;transform:rotate(-2deg);z-index:2}
.ask{position:absolute;left:60px;top:438px;background:#ffd43b;color:#13213a;border-radius:24px;padding:12px 24px;font:800 38px/1.3 Inter;white-space:nowrap;box-shadow:0 16px 40px #000a}
.qr{position:absolute;left:66px;top:430px;width:204px;height:262px;object-fit:cover;border:6px solid #fff;border-radius:18px;transform:rotate(-5deg);box-shadow:0 20px 50px #000b}"""


def html(v):
    h1, s1, h2, s2, (a, b), glow, thing = V[v]
    lines = "".join(f'<span style="font-size:{z}px">{t}</span>' for t, z in zip(h1.split("|"), s1.split("|")))
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="l" style="background:radial-gradient(760px 560px at 30% 45%,{glow} 0%,transparent 72%),#0a1020"></div>
<div class="y" style="background:repeating-conic-gradient(from 0deg at 74% 56%,{a} 0 6deg,{b} 6deg 12deg)"></div><div class="edge"></div><div class="brand"><img src="../brand/logo_v2.png">Python for <i>AI</i></div>
<h1>{lines}</h1><h2 style="font-size:{s2}px">{h2}</h2>{thing}<img class="me" src="../../private/owner_line.png"></body></html>"""


with sync_playwright() as p:
    page = p.chromium.launch().new_page(viewport=dict(width=1280, height=720))
    for v in sys.argv[1:] or V:
        f = T / "_owner.html"
        f.write_text(html(v), encoding="utf-8")
        page.goto(f.as_uri())
        page.wait_for_timeout(500)
        page.screenshot(path=str(T / f"{v}_thumb.jpg"), type="jpeg", quality=90)
        f.unlink()
