#!/usr/bin/env python3
"""The thumbnails with the owner's picture (plan/thumbnails.md):   python3 studio/owner_thumbs.py [video ...]
Needs studio/private/owner_line.png, his cut-out picture. It is not in the repository. Writes studio/assets/thumbs/<video>_thumb.jpg."""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

T = Path(__file__).resolve().parent / "assets/thumbs"
Y, G, R, C = ("#ffdc4d", "#ffc91f"), ("#5ee08d", "#3fca74"), ("#ff8a66", "#ff6f47"), ("#7ee7ff", "#4fd3f5")
card = lambda x, y, w, more, body: f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;{more}">{body}</div>'
bars = lambda hs, h=150, c="#2f6be0": f'<div class="bars" style="height:{h}px">' + "".join(f'<i style="height:{x}%;background:{c if i < len(hs) - 1 else "#ffb300"}"></i>' for i, x in enumerate(hs)) + "</div>"
phone = lambda x, y, rot, body, w=150, h=262: f'<div class="ph" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)">{body}</div>'
big = lambda x, y, t, s=70, c="#fff", more="": f'<div class="big" style="left:{x}px;top:{y}px;font-size:{s}px;color:{c};{more}">{t}</div>'
NO = '<svg class="no" viewBox="-100 -100 200 200"><circle r="84" fill="none" stroke="#ff3b3b" stroke-width="20"/><path d="M-58 -58L58 58" stroke="#ff3b3b" stroke-width="20"/></svg>'
WIFI = """<svg class="ring" width="260" height="260" viewBox="-130 -130 260 260"></svg><script>{const s=document.querySelector('.ring');let h='<circle r="78" fill="#0d2347" stroke="#4ade80" stroke-width="8"/>';for(let i=0;i<48;i++){const a=i*Math.PI/24,r=100+22*Math.abs(Math.sin(i*1.7)*Math.cos(i*.6));h+=`<line x1="${92*Math.cos(a)}" y1="${92*Math.sin(a)}" x2="${r*Math.cos(a)}" y2="${r*Math.sin(a)}" stroke="#4ade80" stroke-width="7" stroke-linecap="round"/>`}
h+='<g fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round"><path d="M-50 -10Q0 -54 50 -10M-28 14Q0 -10 28 14"/><circle cy="36" r="5" fill="#fff"/></g><path d="M-48 50L48 -50" stroke="#ff3b3b" stroke-width="17" stroke-linecap="round"/>';s.innerHTML=h}</script>"""
ROBOT = '<svg style="position:absolute;left:60px;top:440px" width="250" height="240" viewBox="0 0 250 240"><path d="M125 10V40" stroke="#7ee7ff" stroke-width="10"/><circle cx="125" cy="12" r="12" fill="#ffd43b"/><rect x="20" y="40" width="210" height="160" rx="44" fill="#ef6a3a"/><rect x="48" y="72" width="154" height="84" rx="30" fill="#0d2347"/><rect x="78" y="92" width="26" height="44" rx="13" fill="#7ee7ff"/><rect x="146" y="92" width="26" height="44" rx="13" fill="#7ee7ff"/></svg>'
# main word, its size, the box, its size, rays, glow on the left, the one object
V = {
    "pfa_jarvis": ("JARVIS", 176, "NO INTERNET", 92, Y, "#1d3f86", WIFI + '<div class="hi">हिंदी में</div>'),
    "pfa_upi_scams": ("UPI SCAM", 138, "CAUGHT!", 120, R, "#6b1f24", '<img class="qr" src="upi_refund.jpg">' + big(300, 470, "You PAY", 50) + big(298, 530, "₹4,999", 68, "#ff5b50")),
    "pfa_xlookup": ("XLOOKUP", 142, "WRONG PRICE?", 84, G, "#175241", card(60, 455, 230, "background:#c0392b;color:#fff", '<small>VLOOKUP</small><b>₹215</b>') + card(320, 455, 200, "background:#1f8f56;color:#fff", '<small>XLOOKUP</small><b>₹260</b>')),
    "pfa_excel_auto": ("EXCEL", 190, "BY ITSELF", 108, G, "#1b5e3b", card(60, 440, 270, "padding:20px 24px 0", bars([73, 100, 50, 74, 51, 35, 77], 190)) + big(370, 452, "⏰", 90) + big(365, 570, "7:13", 76, "#ffd43b")),
    "pfa_excel_dash": ("EXCEL", 190, "DASHBOARD", 100, G, "#1b5e3b", card(60, 440, 440, "padding:18px 24px 0", '<div class="kpi"><b>₹8,23,70,600</b></div>' + bars([60, 84, 48, 100], 128))),
    "pfa_phone_app": ("APP", 210, "NO LAPTOP", 104, C, "#14505f", phone(80, 430, -7, '<em>✈️</em><b>My app</b>') + big(270, 470, "25 lines", 64, "#ffd43b") + big(270, 556, "of code", 54)),
    "pfa_phone_python": ("PYTHON", 166, "ON PHONE", 112, C, "#173a7a", phone(80, 430, -7, '<em>🐍</em><b>My app</b>') + big(270, 470, "16 lines", 64, "#ffd43b") + big(270, 556, "no laptop", 52)),
    "pfa_free_website": ("WEBSITE", 144, "₹0, FREE", 116, Y, "#4b2a86", card(60, 455, 440, "padding:0;overflow:hidden", '<div class="url"><i></i><i></i><i></i>your name, online</div><div class="pg"><b>Me</b><span></span><span></span></div>')),
    "pfa_research_agent": ("AI AGENT", 142, "16 LINES", 116, Y, "#1d3f86", ROBOT + big(325, 480, "Free", 84, "#ffd43b")),
    "pfa_phone_distraction": ("PHONE?", 168, "CAUGHT!", 124, R, "#6b1f24", phone(110, 430, -7, "") + NO + big(322, 476, "Put me", 56) + big(322, 545, "down!", 62, "#ffd43b")),
}
CSS = """*{box-sizing:border-box;margin:0}body{width:1280px;height:720px;overflow:hidden;background:#0a1020;font-family:Inter,sans-serif;color:#fff;position:relative}
.l,.y,.edge{position:absolute;inset:0}.y{clip-path:polygon(61% 0,100% 0,100% 100%,49% 100%)}.edge{background:#fff;clip-path:polygon(60.2% 0,61.2% 0,49.2% 100%,48.2% 100%)}
.me{position:absolute;right:-74px;bottom:-62px;height:742px;filter:drop-shadow(0 0 24px #0009)}
h1{position:absolute;left:44px;top:66px;height:190px;display:flex;align-items:center;font-family:'Inter Display',Inter;font-weight:900;line-height:1;letter-spacing:-.045em;text-shadow:0 8px 0 #000a;white-space:nowrap}
h2{position:absolute;left:44px;top:272px;height:136px;display:flex;align-items:center;background:#ffd43b;color:#0a1020;font-family:'Inter Display',Inter;font-weight:900;line-height:1;letter-spacing:-.03em;padding:0 28px 4px;border-radius:16px;transform:rotate(-2deg);box-shadow:0 14px 34px #000a;white-space:nowrap}
.ring{position:absolute;left:70px;top:440px}.hi{position:absolute;left:336px;top:512px;font:900 62px/1.1 'Noto Sans Devanagari';text-shadow:0 5px 0 #000a}
.brand{position:absolute;left:46px;top:22px;display:flex;align-items:center;gap:10px;font:800 24px Inter}.brand img{width:36px}.brand i{font-style:normal;color:#ffd43b;margin-left:-4px}
.big{position:absolute;font-family:'Inter Display',Inter;font-weight:900;line-height:1;letter-spacing:-.02em;white-space:nowrap;text-shadow:0 5px 0 #000a}
.card{position:absolute;height:226px;background:#fff;color:#13213a;border-radius:24px;box-shadow:0 20px 50px #000a;transform:rotate(-2deg);padding:30px 24px}.card small{display:block;font:800 34px Inter}.card b{display:block;font:900 64px/1.7 'Inter Display',Inter;letter-spacing:-.03em;white-space:nowrap}
.bars{display:flex;align-items:flex-end;gap:10px}.bars i{flex:1;border-radius:8px 8px 0 0}.kpi b{font-size:52px;line-height:1.2}
.ph{position:absolute;background:#f4f8ff;color:#13213a;border:10px solid #05080f;border-radius:30px;box-shadow:0 20px 50px #000b,0 0 0 4px #fff;text-align:center;padding-top:34px}.ph em{display:block;font:normal 78px/1.2 Inter}.ph b{font:800 30px Inter}
.qr{position:absolute;left:66px;top:430px;width:204px;height:262px;object-fit:cover;border:6px solid #fff;border-radius:18px;transform:rotate(-5deg);box-shadow:0 20px 50px #000b}
.no{position:absolute;left:50px;top:426px;width:270px}.url{background:#dfe6f2;height:54px;display:flex;align-items:center;gap:10px;padding:0 20px;font:700 26px Inter}.url i{width:16px;height:16px;border-radius:50%;background:#8fa3c0}.pg{padding:16px 26px;background:#4b2a86;color:#fff;height:172px}.pg b{font-size:54px;line-height:1.1}.pg span{display:block;height:16px;width:70%;background:#ffffff70;border-radius:8px;margin-top:14px}.pg span+span{width:50%}"""


def html(v):
    h1, s1, h2, s2, (a, b), glow, thing = V[v]
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="l" style="background:radial-gradient(760px 560px at 30% 45%,{glow} 0%,transparent 72%),#0a1020"></div>
<div class="y" style="background:repeating-conic-gradient(from 0deg at 74% 56%,{a} 0 6deg,{b} 6deg 12deg)"></div><div class="edge"></div><div class="brand"><img src="../brand/logo_v2.png">Python for <i>AI</i></div>
<h1 style="font-size:{s1}px">{h1}</h1><h2 style="font-size:{s2}px">{h2}</h2>{thing}<img class="me" src="../../private/owner_line.png"></body></html>"""


with sync_playwright() as p:
    page = p.chromium.launch().new_page(viewport=dict(width=1280, height=720))
    for v in sys.argv[1:] or V:
        f = T / "_owner.html"
        f.write_text(html(v), encoding="utf-8")
        page.goto(f.as_uri())
        page.wait_for_timeout(500)
        page.screenshot(path=str(T / f"{v}_thumb.jpg"), type="jpeg", quality=90)
        f.unlink()
