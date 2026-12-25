#!/usr/bin/env python3
"""Builds templates/pfa_person_alert.html — the scenes for the Python for AI sample video.
Scenes follow the long-video engine: [data-scene] per scene, items with data-s=<line> (+data-d / data-w) appear in time."""
import base64
import html
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
F = {w: base64.b64encode((HERE / "fonts" / f"jetbrains-mono-latin-{w}-normal.woff2").read_bytes()).decode() for w in (400, 500, 700)}
FONTS = "".join(f"@font-face{{font-family:JB;font-weight:{w};src:url(data:font/woff2;base64,{b}) format('woff2')}}" for w, b in F.items())

CSS = FONTS + """
*{box-sizing:border-box;margin:0;padding:0}
body{font-variant-ligatures:none;width:1920px;height:1080px;overflow:hidden;background:#13213a;font-family:Inter,sans-serif;color:#eef3fb}
.bgfx{position:absolute;inset:0;background:radial-gradient(1200px 700px at 85% 0%,#1f3a66 0%,transparent 60%),radial-gradient(900px 600px at 0% 100%,#1a2f52 0%,transparent 60%)}
.bgfx:after{content:"";position:absolute;inset:0;background-image:radial-gradient(#ffffff10 1.2px,transparent 1.3px);background-size:36px 36px}
.brand{position:absolute;left:56px;top:34px;display:flex;align-items:center;gap:14px;font:700 28px Inter;letter-spacing:-.3px;z-index:9}
.mark{width:46px;height:46px;border-radius:12px;background:linear-gradient(135deg,#3776ab 0 50%,#ffd43b 50% 100%);display:flex;align-items:center;justify-content:center;font:700 19px JB;color:#13213a}
.mark b{background:#13213a;color:#ffd43b;border-radius:7px;padding:3px 5px}
.brand i{font-style:normal;color:#ffd43b}
.scene{position:absolute;inset:0;display:none}
.prog{position:absolute;right:56px;top:38px;display:flex;gap:10px}
.prog span{font:600 19px Inter;color:#8fa3c0;border:2px solid #2c4268;border-radius:999px;padding:7px 16px;background:#16263f}
.prog span.on{color:#13213a;background:#ffd43b;border-color:#ffd43b}
.prog span.done{color:#cfe0f5;border-color:#3776ab}
.ch{position:absolute;left:56px;top:120px;font:800 54px 'Inter Display',Inter;letter-spacing:-1.2px}
.ch small{display:block;font:600 22px Inter;color:#ffd43b;letter-spacing:.2px;margin-bottom:6px}
.sub{color:#9fb3cf}
/* phone */
.phone{position:absolute;width:420px;height:860px;border-radius:62px;background:#0b1424;padding:16px;box-shadow:0 40px 80px #00000066,inset 0 0 0 3px #2b3d5c}
.phone .scr{position:relative;width:100%;height:100%;border-radius:48px;overflow:hidden;background:#0f2038}
.phone .notch{position:absolute;left:50%;top:14px;width:120px;height:32px;margin-left:-60px;border-radius:20px;background:#0b1424;z-index:5}
.lock{position:absolute;inset:0;background:linear-gradient(170deg,#294b7a,#162a48 60%,#101d33)}
.lock .tm{position:absolute;top:90px;width:100%;text-align:center;font:300 104px Inter;letter-spacing:-3px}
.lock .dt{position:absolute;top:70px;width:100%;text-align:center;font:500 22px Inter;color:#c8d6ea}
.notif{position:absolute;left:14px;right:14px;top:270px;background:#f4f7fbee;color:#152238;border-radius:26px;padding:16px 16px 16px;box-shadow:0 10px 30px #0006}
.notif .hd{display:flex;align-items:center;gap:10px;font:600 17px Inter;color:#4d5b72}
.tg{width:30px;height:30px;border-radius:50%;background:#2aabee;display:flex;align-items:center;justify-content:center}
.tg svg{width:18px;height:18px}
.notif .t{font:700 21px Inter;margin-top:8px}
.notif .b{font:500 19px Inter;margin-top:2px;color:#26354d}
.notif .ph{margin-top:10px;border-radius:14px;overflow:hidden;height:200px}
.notif .ph svg{width:100%;height:100%;display:block}
.notif.small{top:auto;padding:12px 14px}
/* windows */
.win{position:absolute;border-radius:18px;background:#0d1a2e;box-shadow:0 30px 70px #00000070,inset 0 0 0 2px #243a5e;overflow:hidden}
.win .bar{height:52px;background:#182a47;display:flex;align-items:center;padding:0 20px;gap:9px;font:600 19px Inter;color:#9fb3cf}
.win .bar i{width:14px;height:14px;border-radius:50%;background:#3a5078;display:inline-block}
.win .bar i:nth-child(1){background:#ef6a5b}.win .bar i:nth-child(2){background:#f2c14e}.win .bar i:nth-child(3){background:#58c17c}
.win .bar .nm{margin-left:14px;color:#dbe6f5}
.term .body{padding:26px 30px;font:500 29px/1.55 JB;color:#dbe6f5;white-space:pre}
.ps{color:#58c17c}.mut{color:#7f93b2}.ok{color:#58c17c}.yel{color:#ffd43b}.red{color:#ff6b6b}
/* editor */
.ed .body{font-variant-ligatures:none;display:flex;padding:22px 0;font:500 27px/1.62 JB;white-space:pre}
.ed .ln{width:70px;text-align:right;padding-right:22px;color:#4f6588}
.ed .code{flex:1;position:relative}
.cl{display:block;height:1.62em;clip-path:inset(0 calc((1 - var(--p,1))*100%) 0 0)}
.kw{color:#c792ea}.fn{color:#82aaff}.st{color:#c3e88d}.nu{color:#f78c6c}.cm{color:#6a7f9f;font-style:italic}.bi{color:#ffcb6b}.op{color:#89ddff}
.mk{position:absolute;border-radius:8px;background:#ffd43b30;box-shadow:0 0 0 3px #ffd43b;height:1.5em}
/* cards & chips */
.card{position:absolute;background:#192c4b;border-radius:22px;box-shadow:inset 0 0 0 2px #2c4570;padding:26px 30px}
.card h3{font:800 32px 'Inter Display',Inter;letter-spacing:-.5px}
.card p{font:500 24px/1.4 Inter;color:#b7c7de;margin-top:8px}
.card .k{font:700 22px JB;color:#ffd43b}
.chip{position:absolute;display:flex;align-items:center;gap:14px;background:#192c4b;border-radius:999px;padding:14px 28px 14px 16px;box-shadow:inset 0 0 0 2px #2c4570;font:700 30px Inter}
.chip .ic{width:52px;height:52px;border-radius:50%;background:#3776ab;display:flex;align-items:center;justify-content:center;font-size:28px}
.chip.y .ic{background:#ffd43b;color:#13213a}
.num{display:inline-flex;width:54px;height:54px;border-radius:16px;background:#ffd43b;color:#13213a;font:800 30px Inter;align-items:center;justify-content:center;margin-bottom:14px}
.big{position:absolute;font:900 210px/1 'Inter Display',Inter;letter-spacing:-8px;color:#ffd43b}
.lbl{position:absolute;font:600 24px Inter;color:#9fb3cf}
.hl{position:absolute;font:800 64px/1.06 'Inter Display',Inter;letter-spacing:-1.8px}
.hl em{font-style:normal;color:#ffd43b}
.bx{position:absolute;border-radius:20px;background:#192c4b;box-shadow:inset 0 0 0 2px #35507e;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font:800 30px Inter;padding:10px}
.bx small{font:500 21px Inter;color:#9fb3cf;margin-top:6px}
.bx .e{font-size:46px;margin-bottom:6px}
.bx.y{background:#ffd43b;color:#13213a;box-shadow:none}.bx.y small{color:#4b4320}
.bx.r{box-shadow:inset 0 0 0 3px #ef4444}
svg.arr{position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible;pointer-events:none}
.tag{position:absolute;font:700 22px Inter;color:#13213a;background:#ffd43b;border-radius:10px;padding:6px 14px}
.tag.r{background:#ef4444;color:#fff}.tag.g{background:#58c17c;color:#0c2a17}.tag.b{background:#3776ab;color:#fff}
/* chat */
.chat{position:absolute;inset:0;background:#0e1d33;display:flex;flex-direction:column}
.chat .top{height:118px;background:#172b49;display:flex;align-items:flex-end;padding:0 20px 14px;gap:12px;font:700 22px Inter}
.av{width:48px;height:48px;border-radius:50%;background:#2aabee;display:flex;align-items:center;justify-content:center;font:800 20px Inter;color:#fff}
.chat .top small{display:block;font:500 15px Inter;color:#8fa3c0}
.msgs{position:absolute;top:130px;left:14px;right:14px;display:flex;flex-direction:column;gap:12px}
.m{max-width:86%;padding:12px 16px;border-radius:18px;font:500 19px/1.35 Inter;background:#1c3354}
.m.me{align-self:flex-end;background:#2b6cb0;color:#fff;font-family:JB;font-weight:500}
.m .tk{font:600 17px JB;color:#ffd43b;word-break:break-all}
/* app screens */
.app{position:absolute;inset:0;background:#f3f5f8;color:#1b2536}
.app .top{height:118px;background:#2e7d32;color:#fff;display:flex;align-items:flex-end;padding:0 22px 16px;font:700 24px Inter}
.app .row{margin:16px 18px;background:#fff;border-radius:14px;padding:16px 18px;font:500 19px Inter;color:#3a475c;box-shadow:0 1px 3px #0002}
.app .btn{position:absolute;left:18px;right:18px;bottom:40px;height:72px;border-radius:16px;background:#2e7d32;color:#fff;font:800 26px Inter;display:flex;align-items:center;justify-content:center}
.cam{position:absolute;inset:0;background:#000}
.cam svg{width:100%;height:100%}
.camurl{position:absolute;left:14px;right:14px;top:66px;background:#000a;border-radius:12px;padding:10px 12px;font:600 19px JB;color:#ffd43b;text-align:center}
/* browser */
.br .addr{height:56px;background:#20365a;display:flex;align-items:center;padding:0 20px;font:500 21px JB;color:#cfe0f5}
.br .addr span{background:#13213a;border-radius:10px;padding:6px 16px;flex:1}
.json{padding:24px 30px;font:500 25px/1.6 JB;white-space:pre;color:#cfe0f5}
/* streamlit-like */
.stapp{background:#fff;color:#262730;font-family:Inter}
.stapp .in{padding:26px 44px}
.stapp h1{font:800 42px Inter;letter-spacing:-.8px}
.stlab{font:500 19px Inter;color:#4b4f5c;margin-top:16px}
.stbox{margin-top:6px;height:48px;border-radius:9px;background:#f0f2f6;display:flex;align-items:center;padding:0 14px;font:500 20px JB;color:#262730}
.sld{position:relative;margin-top:16px;height:6px;border-radius:3px;background:#e1e4ea}
.sld b{position:absolute;left:0;top:0;height:6px;border-radius:3px;background:#ff4b4b}
.sld i{position:absolute;top:-9px;width:24px;height:24px;margin-left:-12px;border-radius:50%;background:#ff4b4b}
.sld em{position:absolute;top:-38px;margin-left:-20px;font:700 18px Inter;color:#ff4b4b;font-style:normal}
.tgl{display:flex;align-items:center;gap:14px;margin-top:20px;font:500 21px Inter}
.tgl .sw{width:56px;height:30px;border-radius:15px;background:#c9ccd3;position:relative}
.tgl .sw:after{content:"";position:absolute;left:3px;top:3px;width:24px;height:24px;border-radius:50%;background:#fff}
.tgl .sw.on{background:#ff4b4b}.tgl .sw.on:after{left:29px}
.view{margin-top:18px;border-radius:10px;overflow:hidden;height:300px;background:#dde3ea}
.view svg{width:100%;height:100%;display:block}
.logl{margin-top:14px;font:500 19px JB;color:#262730;background:#f0f2f6;border-radius:8px;padding:10px 14px}
.x{position:absolute;font:800 30px Inter;display:flex;align-items:center;gap:14px}
.x .c{width:56px;height:56px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:32px}
.x.g .c{background:#58c17c;color:#0c2a17}.x.r .c{background:#ef4444;color:#fff}
.quote{position:absolute;font:700 50px/1.25 'Inter Display',Inter;letter-spacing:-1px}
.sbtn{position:absolute;background:#ef4444;color:#fff;font:800 34px Inter;border-radius:16px;padding:22px 40px}
"""

TG = '<svg viewBox="0 0 24 24"><path fill="#fff" d="M2.5 11.3 20.6 4.4c.8-.3 1.6.2 1.3 1.5l-3.1 14.5c-.2 1-.8 1.3-1.7.8l-4.6-3.4-2.2 2.1c-.3.3-.5.5-1 .5l.3-4.8 8.6-7.8c.4-.3-.1-.5-.6-.2L6.9 14.3 2.3 12.9c-1-.3-1-1 .2-1.6z"/></svg>'


def room(person=True, box=True, score="0.87", pid=""):
    """A simple illustrated room (no real people) with an optional person and detection box. pid: attributes for the person group."""
    p = (f'<g {pid}><circle cx="372" cy="140" r="32" fill="#2f3b4f"/><path d="M322 196q50-28 100 0l14 120h-20l-6 84h-26l-6-70-6 70h-26l-6-84h-20z" fill="#2f3b4f"/></g>' if person else "")
    b = (f'<g {pid}><rect x="306" y="96" width="136" height="308" rx="4" fill="none" stroke="#ef4444" stroke-width="6"/>'
         f'<rect x="306" y="66" width="148" height="32" fill="#ef4444"/><text x="314" y="90" font-family="JB" font-weight="700" font-size="21" fill="#fff">person {score}</text></g>' if box else "")
    return ('<svg viewBox="0 0 640 400" preserveAspectRatio="xMidYMid slice"><rect width="640" height="400" fill="#c9d3df"/>'
            '<rect y="300" width="640" height="100" fill="#8e9db0"/><rect x="40" y="60" width="170" height="130" rx="6" fill="#eaf3ff" stroke="#6f7f95" stroke-width="8"/>'
            '<line x1="125" y1="60" x2="125" y2="190" stroke="#6f7f95" stroke-width="6"/><rect x="470" y="110" width="120" height="230" rx="4" fill="#7b5e46"/>'
            '<circle cx="572" cy="230" r="6" fill="#e2c38f"/><rect x="230" y="250" width="70" height="60" rx="8" fill="#5c6b80"/><path d="M265 250q-30-60 0-90q30 30 0 90" fill="#4c8f5a"/>'
            f'{p}{b}</svg>')


def prog(on=None, done=()):
    names = ["1 Telegram bot", "2 Phone camera", "3 Detect + alert", "4 Dashboard", "5 GitHub"]
    return '<div class="prog">' + "".join(
        f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


def ch(kicker, title):
    return f'<div class="ch"><small>{kicker}</small>{title}</div>'


# --- tiny Python highlighter for on-screen code ---
KW = r"\b(from|import|def|return|class|if|else|while|and|not|or|try|except|for|in|True|False|None)\b"


def hi(line):
    out, i = [], 0
    tok = re.compile(r'(#.*$)|(f?"[^"]*")|' + KW + r'|(\b\d+(?:\.\d+)?\b)|(\b[A-Za-z_]\w*(?=\())|([=\[\]{}(),.:])')
    for m in tok.finditer(line):
        out.append(html.escape(line[i:m.start()]))
        g = m.group(0)
        cls = "cm" if m.group(1) else "st" if m.group(2) else "kw" if m.group(3) else "nu" if m.group(4) else "fn" if m.group(5) else "op"
        out.append(f'<span class="{cls}">{html.escape(g)}</span>')
        i = m.end()
    out.append(html.escape(line[i:]))
    return "".join(out) or "&nbsp;"


def editor(x, y, w, h, name, lines):
    """lines: list of (code, attrs) — attrs e.g. 'data-s="1" data-fx="grow" data-dur="1.2"'."""
    ln = "".join(f"{i + 1}<br>" for i in range(len(lines)))
    code = "".join(f'<span class="cl" {a}>{hi(c)}</span>' for c, a in lines)
    return (f'<div class="win ed" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><div class="bar"><i></i><i></i><i></i>'
            f'<span class="nm">{name}</span></div><div class="body"><div class="ln">{ln}</div><div class="code">{code}</div></div></div>')


def g(s, d=None, w=None, fx=None, until=None, dur=None):
    a = f'data-s="{s}"'
    if d is not None: a += f' data-d="{d}"'
    if w: a += f' data-w="{w}"'
    if fx: a += f' data-fx="{fx}"'
    if until is not None: a += f' data-until="{until}"'
    if dur is not None: a += f' data-dur="{dur}"'
    return a


def typed(s, d=None, w=None, n=40):
    return g(s, d, w, "grow", dur=round(max(0.5, n / 34), 2))


S = []
exec(open(HERE / "scenes_v2.py", encoding="utf-8").read())

S.append(HOOK)

# 2 plan ---------------------------------------------------------------------------------------------------------
cards = [("Telegram bot", "Sends the photo to your phone", "टेलीग्राम बॉट"), ("Phone camera", "Streams video over Wi-Fi", "फ़ोन को कैमरा"),
         ("YOLO detects people", "Finds a person in each frame", "योलो"), ("Streamlit dashboard", "Live view, settings, alert log", "स्ट्रीमलिट"),
         ("GitHub + auto tests", "Code online, tested on every push", "गिटहब")]
S.append(f'''<section class="scene" data-scene="plan">{prog()}{ch("THE PLAN", "What we will build")}
<div class="big" style="left:120px;top:330px" {g(0, fx="pop")}>₹0</div>
<div class="lbl" style="left:130px;top:560px;font-size:30px" {g(0, 1.0)}>All tools are free</div><div class="lbl" style="left:130px;top:760px;font:600 24px JB" {g(0, w="डिस्क्रिप्शन")}>link in the description ↓</div>
<div class="chip" style="left:120px;top:640px" {g(0, w="गिटहब", fx="pop")}><span class="ic">⌥</span>Full code on GitHub</div>
''' + "".join(f'''<div class="card" style="left:{700 + (i % 3) * 400 + (200 if i > 2 else 0)}px;top:{290 + (i // 3) * 330}px;width:370px;height:290px" {g(1, w=w, fx="pop")}>
<span class="num">{i + 1}</span><h3>{t}</h3><p>{p}</p></div>''' for i, (t, p, w) in enumerate(cards)) + "</section>")

# 3 flow ---------------------------------------------------------------------------------------------------------
S.append(f'''<section class="scene" data-scene="flow">{prog()}{ch("HOW IT WORKS", "The whole system in one picture")}
<div class="bx" style="left:90px;top:420px;width:260px;height:200px" {g(1, fx="pop")}><span class="e">📱</span>Phone camera<small>IP Webcam app</small></div>
<div class="tag b" style="left:380px;top:470px" {g(1, w="वाई-फ़ाई")}>Wi-Fi video</div>
<div class="bx" style="left:560px;top:420px;width:300px;height:200px" {g(1, w="लैपटॉप", fx="pop")}><span class="e">💻</span>Python + YOLO<small>looks at every frame</small></div>
<div class="bx y" style="left:960px;top:445px;width:220px;height:150px" {g(2, fx="pop")}>Person?<small>in this frame</small></div>
<div class="bx" style="left:1290px;top:420px;width:250px;height:200px" {g(2, w="टेलीग्राम बॉट", fx="pop")}><span class="e">🤖</span>Telegram bot<small>sendPhoto</small></div>
<div class="bx r" style="left:1640px;top:420px;width:220px;height:200px" {g(2, w="आपके फ़ोन", fx="pop")}><span class="e">🔔</span>Your phone<small>photo alert</small></div>
<div class="tag g" style="left:1196px;top:470px" {g(2, 0.6)}>yes</div>
<div class="tag" style="left:760px;top:640px;background:#2c4268;color:#cfe0f5" {g(2, 1.2)}>no → next frame</div>
<div class="card" style="left:1180px;top:700px;width:470px;padding:20px 26px" {g(3, w="कूलडाउन", fx="pop")}><h3>⏱ Cooldown</h3><p>One alert, then quiet for a set time</p></div><div class="tag" style="left:1680px;top:740px" {g(3, w="सिर्फ़ एक अलर्ट", fx="pop")}>not one per frame</div>
<svg class="arr"><defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#ffd43b"/></marker></defs>
<path d="M352 520H552" stroke="#ffd43b" stroke-width="5" fill="none" marker-end="url(#ah)" stroke-dasharray="200" data-len="200" {g(1, w="वाई-फ़ाई", fx="draw")}/>
<path d="M862 520H952" stroke="#ffd43b" stroke-width="5" fill="none" marker-end="url(#ah)" stroke-dasharray="90" data-len="90" {g(2, fx="draw")}/>
<path d="M1182 520H1282" stroke="#ffd43b" stroke-width="5" fill="none" marker-end="url(#ah)" stroke-dasharray="100" data-len="100" {g(2, 0.6, fx="draw")}/>
<path d="M1542 520H1632" stroke="#ffd43b" stroke-width="5" fill="none" marker-end="url(#ah)" stroke-dasharray="90" data-len="90" {g(2, w="आपके फ़ोन", fx="draw")}/>
<path d="M1070 597V690H710V628" stroke="#7f93b2" stroke-width="4" fill="none" marker-end="url(#ah)" stroke-dasharray="560" data-len="560" {g(2, 1.2, fx="draw")}/>
</svg></section>''')

# 4 install ------------------------------------------------------------------------------------------------------
libs = [("ultralytics", "YOLO model", "अल्ट्रालिटिक्स", 1), ("opencv-python", "read camera frames", "ओपन-सीवी", 1),
        ("streamlit", "the dashboard", "स्ट्रीमलिट", 2), ("requests", "send photos to Telegram", "रिक्वेस्ट्स", 2)]
S.append(f'''<section class="scene" data-scene="install">{prog()}{ch("SETUP", "Install four libraries")}
<div class="win term" style="left:120px;top:300px;width:1680px;height:290px"><div class="bar"><i></i><i></i><i></i><span class="nm">Terminal — person-alert</span></div>
<div class="body"><span class="cl" {g(0, w="टर्मिनल")}><span class="ps">~/person-alert $</span> </span><span class="cl" {typed(0, 1.0, "टर्मिनल", 55)} style="margin-top:-1.55em;margin-left:330px">pip install ultralytics opencv-python streamlit requests</span>
<span class="cl mut" {g(0, w="इंस्टॉल")}>Successfully installed ultralytics opencv-python streamlit requests …</span></div></div>
''' + "".join(f'''<div class="card" style="left:{120 + i * 425}px;top:660px;width:395px;height:200px" {g(s, w=w, fx="pop")}><div class="k">{n}</div><h3 style="margin-top:12px">{d}</h3></div>''' for i, (n, d, w, s) in enumerate(libs)) + "</section>")

# 5 bot ----------------------------------------------------------------------------------------------------------
S.append(f'''<section class="scene" data-scene="bot">{prog(1)}{ch("PART 1", "Create your Telegram bot")}
<div class="phone" style="left:120px;top:215px;height:840px"><div class="scr"><div class="notch"></div><div class="chat"><div class="top"><div class="av">BF</div><div>BotFather<small>bot</small></div></div>
<div class="msgs"><div class="m me" {g(0, w="स्लैश न्यूबॉट")}>/newbot</div>
<div class="m" {g(0, w="स्लैश न्यूबॉट", fx="pop")} data-d="0.9">Alright, a new bot. How are we going to call it?</div>
<div class="m me" {g(1, w="नाम")}>Person Alert</div>
<div class="m" {g(1, w="यूज़रनेम", fx="pop")}>Good. Now choose a username for your bot. It must end in “bot”.</div>
<div class="m me" {g(1, w="यूज़रनेम", d=None)} data-d="1.0">my_person_alert_bot</div>
<div class="m" {g(1, w="टोकन", fx="pop")}>Done! Use this token to access the HTTP API:<br><span class="tk">7012345678:AAH•••••••••••••••••</span></div></div></div></div></div>
<div class="tag" style="left:572px;top:600px" {g(1, w="चाबी", fx="pop")}>🔑 token = your bot's key</div>
<div class="win br" style="left:880px;top:220px;width:920px;height:390px" {g(2, w="ब्राउज़र")}><div class="bar"><i></i><i></i><i></i></div>
<div class="addr"><span>api.telegram.org/bot&lt;TOKEN&gt;/getUpdates</span></div>
<div class="json">{{"ok": true, "result": [{{
  "message": {{
    "chat": {{<span style="position:relative"><span class="mk" style="left:-8px;right:-8px;top:-2px;--m:0;opacity:var(--m)" {g(2, w="चैट आईडी", fx="mark")}></span>"id": <span class="nu">123456789</span></span>, "type": "private"}},
    "text": "hi" }} }}]}}</div></div>
<div class="win ed" style="left:880px;top:650px;width:920px;height:250px" {g(3, fx="pop")}><div class="bar"><i></i><i></i><i></i><span class="nm">.streamlit/secrets.toml</span></div>
<div class="json" style="font-size:26px">BOT_TOKEN = <span class="st">"7012345678:AAH…"</span>
CHAT_ID = <span class="st">"123456789"</span></div></div>
<div class="tag r" style="left:900px;top:930px" {g(3, w="कोड में कभी नहीं")}>✗ never in your code</div>
<div class="tag r" style="left:1180px;top:930px" {g(3, w="गिटहब")}>✗ never on GitHub (.gitignore)</div>
</section>''')

# 6 camera -------------------------------------------------------------------------------------------------------
S.append(f'''<section class="scene" data-scene="camera">{prog(2, (1,))}{ch("PART 2", "Turn an old phone into a camera")}
<div class="phone" style="left:140px;top:215px;height:840px"><div class="scr"><div class="notch"></div>
<div class="app"><div class="top">IP Webcam</div><div class="row">Video preferences</div><div class="row">Local broadcasting<br><span style="color:#2e7d32;font-weight:700">Login / password: set</span></div><div class="row">Power management</div><div class="row">Motion detection</div>
<div class="btn" {g(1, w="स्टार्ट सर्वर", fx="pulse")}>Start server</div></div>
<div class="cam" {g(1, w="पता")}>{room(person=False, box=False)}<div class="camurl">IPv4: http://192.168.1.5:8080</div></div></div></div>
<div class="card" style="left:700px;top:240px;width:560px;padding:22px 28px" {g(0, w="आईपी वेबकैम", fx="pop")}><h3>📲 IP Webcam</h3><p>Free Android app · Play Store</p></div>
<div class="hl" style="left:700px;top:470px;font:700 46px JB;letter-spacing:0" {g(1, w="पोर्ट")}>http://192.168.1.5<span style="color:#ffd43b">:8080</span></div>
<div class="hl" style="left:1342px;top:470px;font:700 46px JB;letter-spacing:0;color:#58c17c" {g(2, w="स्लैश वीडियो", fx="pop")}>/video</div>
<div class="lbl" style="left:700px;top:550px" {g(2, w="यूआरएल")}>= your camera URL (the IP is different on every phone)</div>
<div class="bx" style="left:720px;top:700px;width:230px;height:170px" {g(2, w="एक ही वाई-फ़ाई", fx="pop")}><span class="e">📱</span>Phone</div>
<div class="bx y" style="left:1060px;top:715px;width:260px;height:140px" {g(2, w="एक ही वाई-फ़ाई", fx="pop")} data-d="0.3">📶 Same Wi-Fi</div>
<div class="bx" style="left:1430px;top:700px;width:230px;height:170px" {g(2, w="एक ही वाई-फ़ाई", fx="pop")} data-d="0.6"><span class="e">💻</span>Laptop</div>
</section>''')

# 7 detect -------------------------------------------------------------------------------------------------------
det = [("from ultralytics import YOLO", typed(0, w="डिटेक्टर", n=28)), ("", g(0)),
       ('model = YOLO("yolo26n.pt")', typed(1, w="लोड", n=26)), ("", g(1)),
       ("def find_people(frame, conf=0.5):", typed(2, w="फ़ाइंड-पीपल", n=34)),
       ("    result = model(frame, classes=[0], conf=conf,", typed(2, w="फ़्रेम दीजिए", n=46)),
       ("                   verbose=False)[0]", typed(2, w="क्लासेस", n=20)),
       ("    return result.plot(), len(result.boxes)", typed(4, w="रिज़ल्ट", n=42))]
S.append(f'''<section class="scene" data-scene="detect">{prog(3, (1, 2))}{ch("PART 3", "Find people with YOLO")}
{editor(90, 270, 1150, 480, "detector.py", det)}
<div class="mk" style="left:577px;top:562px;width:186px;height:42px;--m:0;opacity:var(--m)" {g(2, w="क्लास ज़ीरो", fx="mark")}></div>
<div class="mk" style="left:529px;top:519px;width:138px;height:42px;--m:0;opacity:var(--m)" {g(3, fx="mark")}></div>
<div class="card" style="left:1290px;top:270px;width:540px;padding:20px 26px" {g(1, w="नैनो", fx="pop")}><div class="k">yolo26n.pt</div><h3>n = nano</h3><p><span {g(1, w="पाँच एमबी")}>About 5 MB · fast</span> <span {g(1, w="सीपीयू")}>· runs on a laptop CPU</span></p></div>
<div class="card" style="left:1290px;top:470px;width:540px;padding:20px 26px" {g(2, w="पर्सन", fx="pop")}><div class="k">classes=[0]</div><h3>Class 0 = person</h3><p>in the COCO list the model learned</p></div>
<div class="card" style="left:1290px;top:670px;width:540px;padding:20px 26px" {g(3, w="पचास प्रतिशत", fx="pop")}><div class="k">conf=0.5</div><h3>At least 50% sure</h3><p>lower = more alerts, higher = fewer</p></div>
<div class="win" style="left:90px;top:790px;width:470px;height:270px" {g(4, w="बॉक्स", fx="pop")}><div style="height:270px">{room()}</div></div>
<div class="hl" style="left:600px;top:860px;font-size:46px" {g(4, w="गिनती")}>len(result.boxes) → <em>1 person</em></div>
</section>''')

# 8 send ---------------------------------------------------------------------------------------------------------
snd = [("import requests", typed(0, w="अलर्ट डॉट पाई", n=15)), ("", g(0)),
       ("def send_photo(token, chat_id, jpg_bytes, caption):", typed(0, w="सेंड फ़ोटो", n=50)),
       ('    url = f"https://api.telegram.org/bot{token}/sendPhoto"', typed(1, w="यूआरएल", n=56)),
       ("    try:", typed(2, n=8)), ("        r = requests.post(", typed(2, w="रिक्वेस्ट्स डॉट पोस्ट", n=25)),
       ('            url,', typed(2, 0.4, n=10)), ('            data={"chat_id": chat_id, "caption": caption},', typed(1, w="चैट आईडी", n=60)),
       ('            files={"photo": ("alert.jpg", jpg_bytes, "image/jpeg")},', typed(1, w="फ़ाइल्स", n=64)),
       ("            timeout=20,", typed(2, 0.8, n=12)), ("        )", typed(2, 1.0, n=9)), ("        return r.ok", typed(2, w="जवाब", n=19)),
       ("    except requests.RequestException:", typed(2, w="पहुँच", n=36)), ("        return False", typed(2, w="पहुँच", n=20))]
S.append(f'''<section class="scene" data-scene="send">{prog(3, (1, 2))}{ch("PART 3", "Send the photo to Telegram")}
{editor(70, 260, 1220, 800, "alert.py", snd)}
<div class="card" style="left:1330px;top:260px;width:520px;padding:20px 26px" {g(1, w="टोकन", fx="pop")}><div class="k">url</div><h3>…/bot{{token}}/sendPhoto</h3><p>your token goes in the URL</p></div>
<div class="card" style="left:1330px;top:450px;width:520px;padding:20px 26px" {g(1, w="चैट आईडी", fx="pop")}><div class="k">data</div><h3>chat_id + caption</h3><p>who gets it, and the text</p></div>
<div class="card" style="left:1330px;top:640px;width:520px;padding:20px 26px" {g(1, w="जेपीजी", fx="pop")}><div class="k">files</div><h3>photo = the JPG</h3><p>the frame with the box</p></div>
<div class="notif small" style="left:1330px;top:850px;width:520px" {g(2, w="पहुँच", fx="pop")}><div class="hd"><div class="tg">{TG}</div>Person Alert Bot · now</div><div class="t">🚨 Person detected (1)</div></div>
</section>''')

# 9 mistake ------------------------------------------------------------------------------------------------------
flood = "".join(f'<div class="notif small" style="left:14px;right:14px;top:{196 + k * 78}px" {g(0 if k < 3 else 1, 0.4 + (k % 3) * 0.7 if k < 3 else None, w=None if k < 3 else "भर जाएगा", fx="pop")}{" data-d=%s" % (0.25 * (k - 3)) if k >= 3 else ""}><div class="hd"><div class="tg">{TG}</div>Person Alert Bot · now</div><div class="t" style="font-size:18px">🚨 Person detected (1)</div></div>' for k in range(8))
coo = [("class Cooldown:", typed(2, w="कूलडाउन क्लास", n=15)), ("    def __init__(self, seconds=60):", typed(2, w="कूलडाउन क्लास", n=34)),
       ("        self.seconds, self.last = seconds, 0.0", typed(2, w="एक अलर्ट", n=44)), ("", g(2)),
       ("    def ready(self):", typed(2, w="चुप", n=20)), ("        now = time.time()", typed(2, w="चुप", n=25)),
       ("        if now - self.last >= self.seconds:", typed(2, w="तय सेकंड", n=40)), ("            self.last = now", typed(2, w="तय सेकंड", n=27)),
       ("            return True", typed(2, w="हम साठ", n=23)), ("        return False", typed(2, w="हम साठ", n=20))]
S.append(f'''<section class="scene" data-scene="mistake">{prog(3, (1, 2))}{ch("COMMON MISTAKE", "No cooldown = alert spam")}
<div class="phone" style="left:110px;top:215px;height:840px" {g(0)}><div class="scr"><div class="notch"></div><div class="lock"><div class="dt">Thursday, 24 December</div><div class="tm" style="font-size:60px;top:104px">9:41</div></div>{flood}</div></div>
<div class="tag r" style="left:600px;top:300px;font-size:30px" {g(0, w="हर फ़्रेम", fx="pop")}>✗ one alert per frame</div>
<div class="tag" style="left:600px;top:380px;font-size:26px;background:#2c4268;color:#ffb3b3" {g(1, w="रोक", fx="pop")}>Telegram: 429 Too Many Requests</div>
{editor(600, 480, 1240, 520, "detector.py — the fix", coo)}
<div class="tag g" style="left:1500px;top:300px;font-size:30px" {g(2, w="हम साठ", fx="pop")}>✓ 1 alert, then 60 s quiet</div>
</section>''')

# 10 app ---------------------------------------------------------------------------------------------------------
appc = [('url = st.text_input("Camera URL (IP Webcam app)", …)', typed(1, w="यूआरएल", n=50)),
        ('conf = st.slider("Confidence", 0.3, 0.9, 0.5, 0.05)', typed(1, w="स्लाइडर", n=50)),
        ('gap = st.slider("Seconds between alerts", 10, 300, 60, 10)', typed(1, w="समय", n=58)),
        ('run = st.toggle("Start watching")', typed(1, w="टॉगल", n=32)), ("", g(1)),
        ("while run and cam.isOpened():", typed(2, w="लूप", n=29)), ("    ok, frame = cam.read()", typed(2, w="फ़्रेम पढ़ो", n=26)),
        ("    boxed, people = find_people(frame, conf)", typed(2, w="इंसान ढूँढो", n=42)), ('    view.image(boxed, channels="BGR")', typed(2, w="दिखाओ", n=36)),
        ("    if people and st.session_state.cool.ready():", typed(2, w="कूलडाउन", n=46)), ("        sent = send_photo(TOKEN, CHAT_ID, …)", typed(2, w="भेज दो", n=38)),
        ('        log.write(f"{when} — {people} person(s) …")', typed(3, w="लॉग", n=46))]
S.append(f'''<section class="scene" data-scene="app">{prog(4, (1, 2, 3))}{ch("PART 4", "Put it together in Streamlit")}
{editor(60, 260, 1130, 680, "app.py", appc)}
<div class="lbl" style="left:70px;top:960px" {g(0)}>Full file on GitHub — this is the core of it.</div>
<div class="win stapp" style="left:1230px;top:260px;width:630px;height:780px" {g(0, 1.0, fx="pop")}><div class="bar" style="background:#e9ecf1;color:#555"><i></i><i></i><i></i><span class="nm" style="color:#555">localhost:8501</span></div><div class="in">
<h1>📷 Person Alert</h1>
<div {g(1, w="यूआरएल")}><div class="stlab">Camera URL (IP Webcam app)</div><div class="stbox">http://192.168.1.5:8080/video</div></div>
<div {g(1, w="स्लाइडर")}><div class="stlab">Confidence</div><div class="sld" style="margin-top:44px"><b style="width:33%"></b><i style="left:33%"></i><em style="left:33%">0.50</em></div></div>
<div {g(1, w="समय")}><div class="stlab" style="margin-top:28px">Seconds between alerts</div><div class="sld" style="margin-top:44px"><b style="width:17%"></b><i style="left:17%"></i><em style="left:17%">60</em></div></div>
<div class="tgl" {g(1, w="टॉगल")}><div class="sw"></div>Start watching</div>
<div class="logl" style="margin-top:40px" {g(3, w="लॉग", fx="pulse")}>09:41:07 PM — 1 person(s) — alert sent ✅</div></div></div>
</section>''')

# 11 ethics ------------------------------------------------------------------------------------------------------
S.append(f'''<section class="scene" data-scene="ethics">{prog(None, (1, 2, 3, 4))}{ch("IMPORTANT", "Use it responsibly")}
<div class="x g" style="left:130px;top:320px" {g(0, w="अपना कमरा", fx="pop")}><span class="c">✓</span>Your own room</div>
<div class="x g" style="left:130px;top:420px" {g(0, w="अपनी दुकान", fx="pop")}><span class="c">✓</span>Your own shop</div>
<div class="x g" style="left:130px;top:520px" {g(0, w="अपना गेट", fx="pop")}><span class="c">✓</span>Your own gate</div>
<div class="x g" style="left:130px;top:620px" {g(1, fx="pop")}><span class="c">✓</span>Tell the people who live or work there</div>
<div class="x r" style="left:1050px;top:320px" {g(1, w="पड़ोसियों", fx="pop")}><span class="c">✗</span>Neighbours</div>
<div class="x r" style="left:1050px;top:420px" {g(1, w="अनजान लोगों", fx="pop")}><span class="c">✗</span>Strangers</div>
<div class="x r" style="left:1050px;top:520px" {g(2, w="छुपाकर", fx="pop")}><span class="c">✗</span>A hidden camera</div>
<div class="x r" style="left:1050px;top:620px" {g(2, w="निजी जगह", fx="pop")}><span class="c">✗</span>Bathrooms, other people's rooms</div>
<div class="card" style="left:130px;top:780px;width:1660px;padding:22px 30px" {g(2, w="सर्वर", fx="pop")}><h3>ℹ️ Photos travel through Telegram's servers</h3><p>So use it only where you would be fine with that.</p></div>
</section>''')

S.append(DEMO)
S.append(REPO)
S.append(GHSEC)
S.append(INTRO)

# 13 challenge ---------------------------------------------------------------------------------------------------
S.append(f'''<section class="scene" data-scene="challenge">{prog(None, (1, 2, 3, 4, 5))}{ch("YOUR TURN", "The challenge")}
<div class="card" style="left:130px;top:330px;width:780px;height:300px" {g(0, w="रात में", fx="pop")}><span class="num">1</span><h3>Alert only at night</h3><p>Check the time before sending — e.g. only between 10 PM and 6 AM.</p></div>
<div class="card" style="left:1000px;top:330px;width:780px;height:300px" {g(0, w="एक हिस्से", fx="pop")}><span class="num">2</span><h3>Watch one zone only</h3><p>Count a person only if their box is inside the door area.</p></div>
<div class="card" style="left:130px;top:700px;width:1650px;padding:24px 30px" {g(1, w="गिटहब लिंक", fx="pop")}><p style="margin:0;font:600 26px Inter;color:#9fb3cf">💬 Comment</p><h3 style="font:600 30px JB;margin-top:10px">Here's my version → github.com/&lt;you&gt;/person-alert</h3></div>
</section>''')

# 14 outro -------------------------------------------------------------------------------------------------------
S.append(f'''<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:300px;width:1660px" {g(0)}>“Run the code exactly as it is first.</div>
<div class="quote" style="left:130px;top:430px;width:1660px;color:#ffd43b" {g(0, w="अपनी एक चीज़")}>Then change one thing of your own —</div>
<div class="quote" style="left:130px;top:560px;width:1660px" {g(0, w="असली सीखना")}>that is where real learning starts.”</div>
<div class="card" style="left:130px;top:770px;width:1000px;padding:22px 30px" {g(1, w="व्हाट्सऐप", fx="pop")}><p style="margin:0">Coming up</p><h3>Sending alerts to WhatsApp</h3></div>
<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div>
</section>''')

page = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="bgfx"></div>
<div class="brand"><img src="../../assets/brand/logo_v2.png" style="height:56px">Python for <i>AI</i></div>
{"".join(S)}<script>{LIVEJS}</script></body></html>'''
(HERE / "templates" / "pfa_person_alert.html").write_text(page, encoding="utf-8")
print("ok", len(page))
