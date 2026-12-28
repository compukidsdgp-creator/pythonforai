#!/usr/bin/env python3
"""Builds templates/pfa_claude_cronjob.html: Claude writes the code once, cron-job.org rings, GitHub works. World: a street at night with a bell tower, then a ride along the rim of a huge clock.
All numbers are measured (projects/night-shift/README.md). The cron-job.org form is our own drawing with the labels of its open source code."""
import json
import math
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, ch, g, typed, editor, icon, hi = (NS[k] for k in ("CSS", "ch", "g", "typed", "editor", "icon", "hi"))
INTRO, V2CSS, LIVEJS, HOOK_CSS, grain = (NS[k] for k in ("INTRO", "V2CSS", "LIVEJS", "HOOK_CSS", "grain_dots"))
SPEC = json.loads((HERE / "specs/pfa_claude_cronjob.json").read_text(encoding="utf-8"))
SAY = {s["id"]: s["say"] for s in SPEC["scenes"]}
val = lambda x: x if isinstance(x, str) else next(iter(x.values()))
SITES = ["Home page", "Blog", "Roadmap", "Privacy", "Practice page"]

XCSS = """<style>
.n6{position:absolute;font-family:Inter;transform-style:preserve-3d}
.site6{position:absolute;left:-230px;top:-170px;width:460px;height:340px;border-radius:22px;background:#0c1830;box-shadow:0 0 0 4px #2c4570,0 40px 90px #000a;overflow:hidden}
.site6 .b6{height:46px;background:#1b2f52;display:flex;align-items:center;gap:8px;padding-left:18px}.site6 .b6 i{width:12px;height:12px;border-radius:50%;background:#4a6494}
.site6 .p6{position:absolute;inset:46px 0 0;background:linear-gradient(160deg,#f3f7ff,#cfdcf3);opacity:.05}.site6 .p6 u{display:block;height:20px;border-radius:8px;background:#9db3d8;margin:24px 30px 0}
.site6 b{position:absolute;left:0;right:0;bottom:20px;text-align:center;font:800 32px Inter;color:#cfe0f5}
.site6 em{position:absolute;left:50%;top:86px;margin-left:-66px;width:132px;height:132px;border-radius:50%;font:900 84px/132px Inter;font-style:normal;text-align:center;opacity:0}
.moon6{position:absolute;width:190px;height:190px;border-radius:50%;background:radial-gradient(circle at 36% 34%,#fffbe6,#ffe9a3 60%,#d8bf6a);box-shadow:0 0 120px 30px #ffe9a355}
.wave6{position:absolute;left:-300px;top:-300px;width:600px;height:600px;border-radius:50%;box-shadow:inset 0 0 0 10px #ffd43b;opacity:0}
.st6{position:absolute;left:-360px;top:-520px;width:720px;height:480px;border-radius:34px;background:linear-gradient(165deg,#16305af7,#0a1730);box-shadow:0 0 0 4px #4f8dff88,0 40px 110px #000b;text-align:center;font-family:Inter;overflow:hidden;backface-visibility:hidden}
.st6 h4{font:800 46px 'Inter Display',Inter;letter-spacing:-1px;margin-top:26px}
.hour{position:absolute;top:250px;width:560px;height:710px;border-radius:26px;background:#172a49;box-shadow:inset 0 0 0 2px #2c4570;padding:26px 30px}
.fld{position:absolute;left:36px;right:36px;height:76px;border-radius:14px;background:#0f1f3a;box-shadow:inset 0 0 0 2px #35507e;padding:10px 20px;font:600 25px JB;color:#eef3fb;white-space:nowrap;overflow:hidden}.fld small{display:block;font:600 17px Inter;color:#8fa9cf;margin-bottom:3px}
.key7{font-size:120px;line-height:1}
</style>"""
S = []
P = "padding:22px 30px"
card = lambda x, y, w, h, body, a, extra="": f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" {a}>{body}</div>'
tag = lambda x, y, t, a, cls="", size=27: f'<div class="tag {cls}" style="left:{x}px;top:{y}px;font-size:{size}px{"" if cls else ";background:#2c4268;color:#cfe0f5"}" {a}>{t}</div>'
two = lambda t, p, c="": f'<h3 style="font-size:36px;{c}">{t}</h3><p style="font-size:27px;margin-top:6px;color:#dbe6f5">{p}</p>'


def prog(on=None, done=()):
    names = ["1 Claude", "2 GitHub", "3 The clock"]
    return '<div class="prog">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


def clock(size, uid, face="#f6f2e4", ink="#13213a", numbers=True):
    """Our own clock face. The hands are moved by the live code (classes hh and mm)."""
    ticks = "".join(f'<path d="M100 {8 if i % 3 else 6}V{16 if i % 3 else 22}" transform="rotate({i * 30} 100 100)" stroke="{ink}" stroke-width="{3 if i % 3 else 5}"/>' for i in range(12))
    nums = "".join(f'<text x="{100 + 66 * math.sin(math.radians(a)):.1f}" y="{100 - 66 * math.cos(math.radians(a)) + 7:.1f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="20" fill="{ink}">{n}</text>' for n, a in ((12, 0), (3, 90), (6, 180), (9, 270))) if numbers else ""
    return f'<svg viewBox="0 0 200 200" style="width:{size}px;height:{size}px;display:block"><circle cx="100" cy="100" r="98" fill="{face}" stroke="#ffd43b" stroke-width="4"/>{ticks}{nums}<path class="hh" d="M100 106V56" stroke="{ink}" stroke-width="8" stroke-linecap="round"/><path class="mm" d="M100 108V32" stroke="{ink}" stroke-width="5" stroke-linecap="round"/><circle cx="100" cy="100" r="7" fill="#e5484d"/></svg>'


BELL = '<svg viewBox="0 0 120 130" style="width:100%;height:100%;display:block"><path d="M60 8a10 10 0 0 1 10 10c22 6 30 24 30 50 0 20 6 26 12 34H8c6-8 12-14 12-34 0-26 8-44 30-50A10 10 0 0 1 60 8z" fill="#ffd43b"/><path d="M34 60c0-18 6-28 18-33" stroke="#fff6cf" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="60" cy="112" r="12" fill="#c99700"/></svg>'
SLEEP = '<svg viewBox="0 0 360 260" style="width:100%;height:100%;display:block"><rect width="360" height="260" fill="#1b2c52"/><rect x="20" y="150" width="320" height="70" rx="14" fill="#3f5f9c"/><rect x="28" y="118" width="96" height="52" rx="20" fill="#f1f5ff"/><circle cx="92" cy="120" r="30" fill="#e2b48c"/><path d="M62 116a30 30 0 0 1 58-10q-20 2-34-8-8 14-24 18z" fill="#2a1d18"/><path d="M84 126q6 5 12 0" stroke="#6b4630" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M112 146q60-46 130-22 60 20 98 30v44H112z" fill="#5a86d8"/><rect x="20" y="214" width="14" height="36" fill="#2a4274"/><rect x="326" y="214" width="14" height="36" fill="#2a4274"/></svg>'
tree = lambda x, z, h: f'<div class="n6" style="left:0;top:0;transform:translate3d({x}px,{420 - h}px,{z}px)"><svg viewBox="0 0 100 200" style="position:absolute;left:{-h // 4}px;width:{h // 2}px;height:{h}px"><path d="M50 4 88 80H70l24 50H56v68H44v-68H6l24-50H12z" fill="#0f1d3a"/></svg></div>'
site = lambda i, n: f'<div class="n6 s6" data-i="{i}"><div style="position:absolute;left:-7px;top:160px;width:14px;height:270px;background:#22385f"></div><div class="site6"><div class="b6"><i></i><i></i><i></i></div><div class="p6"><u style="width:70%"></u><u style="width:88%"></u><u style="width:54%"></u></div><em></em><b>{n}</b></div></div>'
stars = "".join(f'<circle cx="{(i * 613) % 6400}" cy="{(i * 397) % 1500}" r="{1.6 + (i * 7 % 5) * .7:.1f}" fill="#fff" opacity="{.35 + (i * 11 % 6) / 10:.2f}"/>' for i in range(150))

# 1 ---- cold open: along a street at night
S.append(f'''<section class="scene" data-scene="hook">{XCSS}{V2CSS}{HOOK_CSS}
<div class="hk" data-live="chook"><div class="st3"><div class="w3">
<div class="n6" style="transform:translate3d(-3300px,-1500px,-1500px)"><svg width="9600" height="2250" viewBox="0 0 6400 1500">{stars}</svg></div><div class="n6 mo" style="left:0;top:0"><div class="moon6"></div></div>
<div class="n6" style="transform:translate3d(-3600px,120px,-900px)"><svg width="9000" height="700" viewBox="0 0 9000 700"><path d="M0 330Q700 60 1500 280T3100 240 4700 300 6300 220 7900 290 9000 250V700H0z" fill="#1a3261"/></svg></div>
<div class="n6" style="transform:translate3d(-4000px,430px,-900px) rotateX(90deg);transform-origin:0 0"><div style="width:9600px;height:4200px;background:linear-gradient(#142850,#2a4a86 40%,#1c3563)"></div></div>
{"".join(tree(x, z, h) for x, z, h in ((-3150, -420, 520), (-2050, -560, 640), (-1780, 260, 420), (-560, -520, 600), (560, -480, 520), (1750, -540, 660), (2650, 300, 420), (3560, -420, 560)))}
<div class="n6 win6" style="transform:translate3d(-2600px,-60px,0)"><div style="position:absolute;left:-330px;top:-260px;width:660px;height:740px;background:#345490;border-radius:14px 14px 0 0"></div><div style="position:absolute;left:-380px;top:-430px;width:0;height:0;border:380px solid transparent;border-top:0;border-bottom:190px solid #20386a"></div><div style="position:absolute;left:-240px;top:-150px;width:480px;height:350px;border:16px solid #e8eefc;border-radius:12px;overflow:hidden;box-shadow:0 0 130px 10px #ffd43b66">{SLEEP}</div>{"".join(f'<div class="zz" style="position:absolute;left:{120 + i * 60}px;top:{-190 - i * 66}px;font:900 {60 + i * 22}px Inter;color:#cfe0f5">z</div>' for i in range(3))}</div>
<div class="n6 tow6" style="transform:translate3d(-1250px,0,0)"><div style="position:absolute;left:-190px;top:-420px;width:380px;height:850px;background:linear-gradient(90deg,#2b4474,#3b5a94 45%,#22385f)"></div><div style="position:absolute;left:-230px;top:-460px;width:460px;height:46px;background:#4a6ba8;border-radius:8px"></div><div style="position:absolute;left:-170px;top:-730px;width:30px;height:280px;background:#3b5a94"></div><div style="position:absolute;left:140px;top:-730px;width:30px;height:280px;background:#22385f"></div><div style="position:absolute;left:-250px;top:-860px;width:0;height:0;border:250px solid transparent;border-top:0;border-bottom:140px solid #162647"></div><div class="bell" style="position:absolute;left:-85px;top:-700px;width:170px;height:190px;transform-origin:50% 0">{BELL}</div><div style="position:absolute;left:-150px;top:-380px">{clock(300, "h")}</div><div style="position:absolute;left:-110px;top:110px;width:220px;text-align:center;font:800 34px Inter;color:#ffd43b">06:07</div></div>
<div class="n6" style="transform:translate3d(-1250px,-600px,30px)"><div class="wave6"></div><div class="wave6"></div><div class="wave6"></div></div>
{"".join(site(i, n) for i, n in enumerate(SITES))}
<div class="n6 ph6" style="transform:translate3d(3250px,-20px,120px)"><div style="position:absolute;left:-190px;top:-380px;width:380px;height:760px;border-radius:54px;background:#05080f;box-shadow:0 0 0 4px #46618f,0 40px 100px #000c;padding:16px"><div style="position:relative;width:100%;height:100%;border-radius:40px;background:linear-gradient(170deg,#294b7a,#101d33);text-align:center;color:#fff"><div style="padding-top:70px;font:300 92px Inter;letter-spacing:-3px">06:08</div><div class="nt6" style="position:absolute;left:12px;right:12px;top:260px;background:#f4f7fb;color:#152238;border-radius:22px;padding:18px;text-align:left"><div style="font:700 20px Inter;color:#4d5b72">Night shift</div><div style="font:800 26px/1.3 Inter;margin-top:8px">🔴 Practice page:<br>no answer</div></div></div></div></div>
</div></div><div class="vig"></div><div class="hcap"><b>01</b><span></span></div>
<div class="hchips"><div class="chip y"><span class="ic">✎</span>Claude writes the code</div><div class="chip"><span class="ic">{icon("githubactions", 34, "ffffff")}</span>GitHub does the work</div><div class="chip y"><span class="ic">⏰</span>cron-job.org is the clock</div></div>
</div></section>''')
S.append(INTRO)

# 3 ---- plan
S.append(f'''<section class="scene" data-scene="plan">{prog()}{ch("WHAT WE BUILD", "The boring morning round, done by a machine")}
{"".join(card(110 + i * 344, 260, 324, 190, f'<div style="font-size:52px;line-height:1.1">🌐</div><h3 style="font-size:29px;margin-top:10px">{n}</h3><div class="tag g" style="right:18px;top:20px;font-size:30px" {g(0, w="मशीन", fx="pop")}>✓</div>', g(0, w="पाँच वेबसाइट", d=None, fx="pop") if i == 0 else g(0, w=("वेबसाइट", "सँभालते", "रोज़ सुबह", "हर एक")[i - 1], fx="pop"), "padding:24px 26px") for i, n in enumerate(SITES))}
{tag(110, 470, "Open each one. Is everything fine?", g(0, w="खोलकर", fx="pop"), "", 30)}{tag(1180, 470, "From now on: automatic, every morning", g(0, w="मशीन", fx="pop"), "g", 32)}
{"".join(card(110 + i * 580, 570, 540, 220, f'<div style="display:flex;gap:26px;align-items:center"><span class="num" style="margin:0">{i + 1}</span><div><h3 style="font-size:40px">{t}</h3><p style="margin:8px 0 0;font-size:27px">{p}</p></div></div>', g(1, w=w, fx="pop"), "padding:56px 34px") for i, (t, p, w) in enumerate((("Claude", "writes the code, once", "क्लॉड"), ("GitHub", "the computer that works", "गिटहब"), ("The clock", "rings from outside", "घड़ी"))))}
{card(110, 830, 1700, 170, f'<div style="display:flex;align-items:center;gap:40px"><b style="font:900 92px/1 Inter Display,Inter;color:#58c17c;letter-spacing:-3px">Free</b><div style="font:600 33px/1.5 Inter;color:#eef3fb"><span {g(2, w="क्लॉड का")}>Claude free chat</span> <span {g(2, w="गिटहब का")}>&nbsp;+&nbsp; free GitHub account</span> <span {g(2, w="क्रॉन")}>&nbsp;+&nbsp; free cron-job.org account</span><br><span style="color:#9fb3cf;font-size:27px" {g(2, w="पूरा कोड")}>The whole code is in the description</span></div></div>', g(2, fx="pop"), "padding:32px 44px")}</section>''')

# 4 ---- how late (true to scale: 24 hours = 1500 px)
X = lambda h, m=0: 330 + (h + m / 60) * 62.5
bar = lambda y, day, h, m, txt, l, w, w2: f'<div class="lbl" style="left:80px;top:{y + 22}px;font:800 34px Inter;color:#eef3fb" {g(l, w=w)}>{day}</div><div style="position:absolute;left:{X(5, 23):.0f}px;top:{y}px;width:{X(h, m) - X(5, 23):.0f}px;height:90px;border-radius:0 18px 18px 0;background:linear-gradient(90deg,#ef444444,#ef4444);transform-origin:0 50%" {g(l, w=w, fx="grow", dur=1.6)}></div><div class="tag r" style="left:{X(h, m) + 18:.0f}px;top:{y + 14}px;font-size:36px;padding:8px 20px" {g(l, w=w2, fx="pop")}>{txt}</div><div class="lbl" style="left:{X(h, m) + 22:.0f}px;top:{y + 74}px;font:600 23px JB" {g(l, w=w2)}>ran at {h:02d}:{m:02d}</div>'
S.append(f'''<section class="scene" data-scene="late">{prog()}{ch("WHY ANOTHER CLOCK?", "GitHub has a clock too, but…")}
<div class="lbl" style="left:80px;top:248px;font-size:27px" {g(0, w="रिकॉर्ड")}>Our own daily job on GitHub’s schedule. Times in UTC.</div>
{"".join(f'<div style="position:absolute;left:{X(h):.0f}px;top:320px;width:2px;height:400px;background:#2c4570"></div><div class="lbl" style="left:{X(h) - 32:.0f}px;top:730px;font:600 22px JB">{h:02d}:00</div>' for h in range(0, 25, 4))}
<div style="position:absolute;left:{X(5, 23) - 3:.0f}px;top:300px;width:6px;height:430px;background:#ffd43b;border-radius:3px" {g(0, w="हमारे अपने", fx="pop")}></div><div class="tag" style="left:{X(5, 23) - 130:.0f}px;top:282px;font-size:27px" {g(0, w="हमारे अपने", fx="pop")}>planned 05:23</div>
{bar(370, "27 Dec", 11, 56, "6 h 33 min late", 1, "सत्ताईस", "छह घंटे")}{bar(540, "28 Dec", 14, 39, "9 h 17 min late", 1, "अगले दिन", "नौ घंटे")}
{card(80, 800, 1130, 220, f'<p style="margin:0;font-size:25px">What GitHub’s documentation says</p><div style="font:700 35px/1.5 Inter;margin-top:10px;color:#eef3fb"><span {g(2, w="भीड़")}>⏳ At busy times, scheduled runs can be delayed</span><br><span {g(2, w="छूट")}>🕳️ Some can be dropped</span></div>', g(2, w="गिटहब ख़ुद", fx="pop"), "padding:28px 36px")}
{card(1250, 800, 590, 220, two("Yours may be faster", "ours is one new, small repository", "color:#ffd43b") + f'<p style="font-size:27px;margin-top:14px;color:#ff8f8f;font-weight:700" {g(2, w="भरोसा")}>but you cannot plan with it</p>', g(2, w="आपके यहाँ", fx="pop"), "padding:34px 36px")}</section>''')

# 5 ---- flow
node = lambda x, e, t, p, a, col="#4f8dff": f'<div class="card" style="left:{x}px;top:300px;width:380px;height:400px;text-align:center;padding:36px 20px;box-shadow:inset 0 0 0 4px {col}aa" {a}><div style="height:130px;font-size:104px;line-height:1.2;display:flex;justify-content:center;align-items:center">{e}</div><h3 style="font-size:40px;margin-top:20px">{t}</h3><p style="font-size:27px;margin-top:10px;color:#dbe6f5">{p}</p></div>'
arr = lambda x, l, w: f'<path d="M{x} 500H{x + 78}" stroke="#ffd43b" stroke-width="8" fill="none" marker-end="url(#ca1)" stroke-dasharray="90" data-len="90" {g(l, w=w, fx="draw")}/>'
S.append(f'''<section class="scene" data-scene="flow">{prog()}{ch("HOW IT WORKS", "Four parts, one bell")}
{node(70, "✎", "Claude", "writes the code", g(0, w="क्लॉड", fx="pop"), "#d9a26b")}{node(540, f'<span style="width:112px;height:120px">{BELL}</span>', "cron-job.org", "rings every morning", g(1, w="क्रॉन-जॉब", fx="pop"), "#ffd43b")}{node(1010, icon("githubactions", 112, "8fc2ff"), "GitHub", "starts a computer", g(1, w="कंप्यूटर", fx="pop"))}{node(1480, "🌐", "Your websites", "opened one by one", g(2, w="वेबसाइट", fx="pop"), "#58c17c")}
<svg class="arr"><defs><marker id="ca1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L10 5L0 10z" fill="#ffd43b"/></marker></defs>{arr(454, 1, "रोज़ सुबह")}{arr(924, 1, "घंटी बजाता")}{arr(1394, 1, "प्रोग्राम")}</svg>
{tag(120, 725, "only once", g(0, w="एक बार", fx="pop"), "", 32)}{tag(640, 725, "every day", g(1, w="घंटी बजाता", fx="pop"), "g", 32)}{tag(1075, 725, "runs our program", g(1, w="प्रोग्राम", fx="pop"), "b", 30)}
{card(330, 830, 600, 180, '<div style="display:flex;gap:26px;align-items:center"><span style="font-size:76px">📄</span><div>' + two("report.md", "saved every day") + '</div></div>', g(2, w="रिपोर्ट", fx="pop"), "padding:36px 40px")}{card(980, 830, 720, 180, '<div style="display:flex;gap:26px;align-items:center"><span style="font-size:76px">💬</span><div>' + two("Telegram message", "only if something changed", "color:#ffd43b") + '</div></div>', g(2, w="कुछ बदला", fx="pop"), "padding:36px 40px")}</section>''')

# 6 ---- prompt
pl = lambda t, l, w, extra="": f'<div style="margin-bottom:14px;{extra}" {g(l, w=w)}>{t}</div>'
S.append(f'''<section class="scene" data-scene="prompt">{prog(1)}{ch("PART 1 · CLAUDE", "One good prompt")}
<div class="win" style="left:70px;top:250px;width:1130px;height:770px;background:#f7f5ef;color:#23272f" {g(0, w="फ़्री चैट", fx="pop")}><div class="bar"><i></i><i></i><i></i><span class="nm">Chat with Claude, free plan (our drawing)</span></div>
<div style="padding:34px 44px;font:600 31px/1.42 Inter">{pl("Write a small Python program for me.", 0, "लिखिए")}{pl("Read <b>sites.csv</b>: name, url, must_have.", 0, "सूची पढ़ो")}{pl("Open every website. Is it there, <b>and</b> does the page have the words in must_have?", 0, "हर वेबसाइट")}{pl("Save a table in <b>report.md</b>.", 0, "रिपोर्ट")}{pl("Send a Telegram message <b>only when something changed</b>.", 1, "मैसेज तभी", "background:#ffe58a;border-radius:12px;padding:12px 18px;margin:18px -18px")}{pl("Then write the GitHub Actions file, and tests.", 1, "वरना")}
<div style="margin-top:34px;background:#fff;border-radius:18px;padding:20px 26px;box-shadow:0 0 0 3px #d9a26b" {g(2, w="रात में", fx="pop")}><b>“What can go wrong with this at night, when nobody is looking?”</b></div></div></div>
{card(1240, 250, 610, 200, two("The free chat is enough", "copy the prompt from PROMPT.md"), g(0, w="काफ़ी", fx="pop"), "padding:46px 36px")}
{card(1240, 480, 610, 260, two("The most useful line", "", "color:#ffd43b") + f'<p style="font-size:31px;color:#eef3fb">No change, no message.</p><p style="font-size:28px;margin-top:14px;color:#ff8f8f" {g(1, w="देखना ही")}>A message every day? Soon nobody reads it.</p>', g(1, w="काम की", fx="pop"), "padding:34px 36px;box-shadow:inset 0 0 0 4px #ffd43b99")}
{card(1240, 770, 610, 250, two("Then ask one more question", "", "") + f'<p style="font-size:29px;color:#dbe6f5" {g(2, w="बिगड़ सकता")}>It finds slow internet, two runs at the same time, an old key…</p>', g(2, w="एक सवाल", fx="pop"), "padding:36px 36px;box-shadow:inset 0 0 0 4px #d9a26baa")}</section>''')

# 7 ---- code
code = [("for attempt in (1, 2):", typed(0, w="एक बार न", n=22)), ("    status, seconds, text = fetch(url)", typed(0, w="न खुले", n=38)), ("    if status == 200 and must_have in text:", typed(1, w="वो शब्द", n=42)), ("        return \"fine\"", typed(1, w="होने चाहिए", n=22)), ("    time.sleep(5)      # look again later", typed(0, w="पाँच सेकंड", n=40)), ("return \"problem\"", typed(0, w="दोबारा", n=16))]
rows = [("name", "url", "must_have"), ("Home page", "pythonforai.in/", "Python for AI"), ("Blog", "…/blog.html", "Tips for Learners"), ("Roadmap", "…/roadmap.html", "Learning Roadmap…"), ("Privacy", "…/privacy.html", "Privacy Policy")]
S.append(f'''<section class="scene" data-scene="code">{prog(1)}{ch("PART 1 · THE CODE", "Look twice, then read the page")}
{editor(70, 250, 1080, 420, "check_sites.py (simplified)", code)}
{card(1190, 250, 660, 195, two("1 · Try twice", f'<span {g(0, w="धीमा")}>one slow moment is not a problem</span>', "color:#ffd43b"), g(0, w="दोबारा", fx="pop"), "padding:44px 36px")}{card(1190, 475, 660, 195, two("2 · Read the words", "opening the page is not enough", "color:#ffd43b"), g(1, w="काफ़ी नहीं", fx="pop"), "padding:44px 36px")}
<div class="win" style="left:70px;top:700px;width:1780px;height:320px" {g(1, w="पेज पर", fx="pop")}><div class="bar"><i></i><i></i><i></i><span class="nm">sites.csv: your list</span></div><div style="display:grid;grid-template-columns:420px 640px 1fr;padding:14px 36px;font:600 27px/1.68 JB">{"".join(f'<span style="color:{"#8fa9cf" if i == 0 else "#ffd43b" if j == 2 else "#dbe6f5"}" {g(1, w="लिखे", ) if j == 2 and i else ""}>{c}</span>' for i, r in enumerate(rows) for j, c in enumerate(r))}</div></div></section>''')

# 8 ---- mistake
pagebox = lambda x, title, ok, l, w: f'<div class="win" style="left:{x}px;top:250px;width:870px;height:500px;background:#f4f7fc;color:#1d2838" {g(l, w=w, fx="pop")}><div class="bar"><i></i><i></i><i></i><span class="nm">{title}</span></div><div style="padding:34px 40px">{"<div style=&quot;&quot;></div>" if 0 else ""}<div style="font:800 40px Inter">{"Python for AI" if ok else "Just a moment…"}</div>{"".join(f"<div style=height:22px;border-radius:8px;background:#cdd8ea;margin-top:24px;width:{q}%></div>" for q in ((92, 80, 88) if ok else (46, 30)))}</div>'
S.append(f'''<section class="scene" data-scene="mistake">{prog(1)}{ch("COMMON MISTAKE", "“200 OK” is not enough")}
{pagebox(70, "the page we want", True, 0, None)}<div class="tag g" style="left:40px;bottom:36px;font-size:36px;padding:10px 22px" {g(1, w="दो सौ")}>200 OK</div><div class="tag g" style="left:260px;bottom:36px;font-size:36px;padding:10px 22px" {g(0, w="यही जाँच", fx="pop")}>✓ our words are there</div></div>
{pagebox(980, "some other page (our drawing)", False, 0, "एक पेज")}<div class="tag g" style="left:40px;bottom:36px;font-size:36px;padding:10px 22px" {g(1, w="दो सौ")}>200 OK</div><div class="tag r" style="left:260px;bottom:36px;font-size:36px;padding:10px 22px" {g(0, w="थे ही नहीं", fx="pop")}>✗ our words are missing</div></div>
{card(70, 790, 870, 230, two("What the number says", "", "") + f'<p style="font-size:34px;color:#eef3fb">200 = “I sent <b>a</b> page”</p><p style="font-size:34px;margin-top:6px;color:#ff8f8f" {g(1, w="ग़लत पेज")}>not: “I sent <b>your</b> page”</p>', g(1, w="आम ग़लती", fx="pop"), "padding:32px 40px")}
{card(980, 790, 870, 230, two("The fix", "", "color:#58c17c") + f'<p style="font-size:34px;color:#eef3fb">For every site, write words</p><p style="font-size:34px;margin-top:6px;color:#ffd43b;font-weight:800" {g(2, w="सिर्फ़ उसी")}>that are only on that page</p>', g(2, w="ऐसे शब्द", fx="pop"), "padding:32px 40px;box-shadow:inset 0 0 0 5px #58c17c")}</section>''')

# 9 ---- three mornings (the lines are the real output)
out = lambda bad: "".join(f'<div style="font:600 25px/1.75 JB;color:{"#ff8f8f" if n == "Broken page" else "#9fe3b6"}">{"✗" if n == "Broken page" else "✓"} {n}</div>' for n in SITES + (["Broken page"] if bad else []))
morning = lambda i, x, t, bad, res, a, ares: f'<div class="hour" style="left:{x}px" {a}><p style="margin:0;font:600 26px Inter;color:#9fb3cf">Morning {i}</p><h3 style="font:800 40px Inter;margin:4px 0 18px">{t}</h3>{out(bad)}<div style="position:absolute;left:30px;right:30px;bottom:26px;height:216px;border-radius:22px;{"background:#f4f7fb;color:#152238" if i == 2 else "background:#0f1f3a;color:#9fb3cf;box-shadow:inset 0 0 0 2px #35507e"};padding:28px 26px" {ares}>{res}</div></div>'
quietbox = '<div style="text-align:center;font:700 34px/1.35 Inter;padding-top:14px"><div style="font-size:54px">😴</div>No message</div>'
S.append(f'''<section class="scene" data-scene="quiet">{prog(1)}{ch("THREE MORNINGS", "A message only when something changes")}
{morning(1, 70, "All fine", False, quietbox, g(0, w="पहली सुबह", fx="pop"), g(0, w="कोई मैसेज", fx="pop"))}
{morning(2, 680, "One page is gone", True, '<div style="font:700 23px Inter;color:#4d5b72">💬 Night shift</div><div style="font:800 35px/1.35 Inter;margin-top:14px">🔴 Broken page:<br>error 404</div>', g(0, w="दूसरी सुबह", fx="pop"), g(0, w="तुरंत", fx="pop"))}
{morning(3, 1290, "Still gone", True, quietbox.replace("No message", "Nothing new,<br>no message"), g(1, w="तीसरी सुबह", fx="pop"), g(1, w="दोबारा", fx="pop"))}
{tag(1290, 976, "Back again? 🟢 Then one more message", g(1, w="लौटेगा", fx="pop"), "g", 27)}</section>''')

# 10 ---- workflow
y = [("on:", typed(0, w="फ़ाइल", n=4)), ("  workflow_dispatch:     # the bell", typed(0, w="वर्कफ़्लो डिस्पैच", n=34)), ("concurrency:", typed(1, w="दो घंटियाँ", n=12)), ("  group: night-shift     # one at a time", typed(1, w="दो घंटियाँ", n=40)), ("jobs:", typed(1, d=.1, n=6)), ("  check:", typed(1, d=.4, n=9)), ("    runs-on: ubuntu-latest", typed(1, d=.7, n=26)), ("    timeout-minutes: 10", typed(1, w="दस मिनट", n=23)), ("    steps:", typed(2, d=.1, n=10)), ("      - run: python3 check_sites.py", typed(2, d=.4, n=33)), ("        env:", typed(2, w="टेलीग्राम", n=12)), ("          BOT_TOKEN: ${{ secrets.TELEGRAM_BOT_TOKEN }}", typed(2, w="सीक्रेट्स", n=52))]
S.append(f'''<section class="scene" data-scene="workflow">{prog(2, (1,))}{ch("PART 2 · GITHUB", "The file that waits for the bell")}
{editor(70, 250, 1110, 770, ".github/workflows/night-shift.yml (shorter)", y).replace("font:500 27px/1.62 JB", "font:500 27px/1.62 JB")}
{card(1220, 250, 630, 230, f'<div style="display:flex;gap:28px;align-items:center"><span style="width:104px;height:112px;flex:none">{BELL}</span><div>' + two("workflow_dispatch", "a ring from outside starts it", "font-family:JB;font-size:32px;color:#ffd43b") + '</div></div>', g(0, w="यही हमारी", fx="pop"), "padding:52px 34px;box-shadow:inset 0 0 0 4px #ffd43b99")}
{card(1220, 510, 630, 110, '<p style="margin:0;font-size:31px;color:#eef3fb">⏱️ Stops by itself after 10 minutes</p>', g(1, w="अपने-आप", fx="pop"), "padding:34px 34px")}{card(1220, 645, 630, 110, '<p style="margin:0;font-size:31px;color:#eef3fb">🔔🔔 Two rings: one job at a time</p>', g(1, w="एक ही काम", fx="pop"), "padding:34px 34px")}
{card(1220, 785, 630, 235, two("🔒 GitHub Secrets", "Settings → Secrets and variables → Actions") + f'<p style="font-size:30px;margin-top:16px;color:#ff8f8f;font-weight:700" {g(2, w="कोड में")}>Never in the code</p>', g(2, w="गिटहब सीक्रेट्स", fx="pop"), "padding:34px 34px")}</section>''')

# 11 ---- token
S.append(f'''<section class="scene" data-scene="token">{prog(3, (1, 2))}{ch("PART 3 · THE CLOCK", "First, a small key")}
<div class="win" style="left:70px;top:250px;width:1060px;height:560px;background:#0f1c33" {g(0, w="गिटहब में", fx="pop")}><div class="bar"><i></i><i></i><i></i><span class="nm">GitHub → Settings → Developer settings (our drawing)</span></div>
<div style="padding:26px 40px"><h3 style="font:800 38px Inter" {g(0, w="फ़ाइन")}>Fine-grained token</h3>
{"".join(f'<div style="display:flex;justify-content:space-between;align-items:center;margin-top:20px;height:104px;border-radius:16px;background:#192c4b;padding:0 30px;font:700 30px Inter" {g(1, w=w, fx="pop")}><span style="color:#b7c7de">{a}</span><span style="color:#ffd43b">{b}</span></div>' for a, b, w in (("Repository access", "Only this one repository", "सिर्फ़ एक"), ("Permissions", "Actions: Read and write", "एक्शंस"), ("Expiration", "an end date", "तारीख़")))}</div></div>
<div class="card" style="left:1170px;top:250px;width:680px;height:560px;text-align:center;padding-top:60px" {g(0, w="चाबी", fx="pop")}><div class="key7">🔑</div><h3 style="font-size:48px;margin-top:26px">A key for one door</h3><p style="font-size:30px;margin-top:14px">It can ring the bell.</p><p style="font-size:30px;margin-top:6px;color:#eef3fb" {g(2, w="कम-से-कम")}>As few rights as possible,</p><p style="font-size:30px;margin-top:6px;color:#eef3fb" {g(2, w="दूसरी वेबसाइट")}>because another website keeps it.</p></div>
{card(70, 840, 1780, 180, '<div style="display:flex;gap:34px;align-items:center"><span style="font-size:76px">🗑️</span><div>' + two(f'Lost the key? <span {g(2, w="डिलीट", fx="pop")}>Delete it on GitHub at once</span>', f'<span {g(2, w="चला या")}>with it, somebody could start or stop your workflows</span>', "font-size:40px;color:#ff8f8f") + '</div></div>', g(2, w="खो जाए", fx="pop"), "padding:36px 44px;box-shadow:inset 0 0 0 4px #ef4444aa")}</section>''')

# 12 ---- cron-job.org
fld = lambda y, n, v, w: f'<div class="fld" style="top:{y}px"><small>{n}</small><span {g(1, w=w)}>{v}</span></div>'
S.append(f'''<section class="scene" data-scene="clock">{prog(3, (1, 2))}{ch("PART 3 · CRON-JOB.ORG", "Paste one line")}
<div class="win term" style="left:70px;top:250px;width:960px;height:330px" {g(1, fx="pop")}><div class="bar"><i></i><i></i><i></i><span class="nm">Terminal</span></div><div class="body" style="font-size:25px;line-height:1.6"><span class="cl" {typed(1, w="प्रोग्राम", n=52)}><span class="ps">$</span> python ring.py you/repo night-shift.yml --line</span><span class="cl yel" {typed(1, w="एक लाइन", n=20)}>7 6 * * * curl -X POST</span><span class="cl" {typed(1, w="एक लाइन", d=None, n=40)}>  -H 'Authorization: Bearer YOUR_TOKEN' …</span><span class="cl" {typed(1, w="बनाकर", n=52)}>  https://api.github.com/repos/you/repo/…</span></div></div>
<div class="win" style="left:1070px;top:250px;width:780px;height:770px" {g(0, w="नई क्रॉन-जॉब", fx="pop")}><div class="bar"><i></i><i></i><i></i><span class="nm">Create cronjob (our drawing)</span></div>
<div style="position:absolute;right:36px;top:76px;border-radius:12px;background:#ffd43b;color:#13213a;font:800 27px Inter;padding:14px 24px" {g(0, w="इम्पोर्ट", fx="pulse")}>Import from cURL</div><div style="position:absolute;left:36px;top:88px;font:800 32px Inter">New cronjob</div>
{fld(160, "URL", "https://api.github.com/repos/you/…", "पता")}{fld(252, "Request method", "POST", "पता")}{fld(344, "Custom headers", "Authorization: Bearer ••••••••", "टोकन")}{fld(436, "Crontab expression", "7 6 * * *", "समय")}{fld(528, "Time zone", "your own", "टाइम ज़ोन")}
<div style="position:absolute;left:36px;right:36px;bottom:36px;display:flex;gap:20px;font:800 29px Inter;text-align:center"><span style="flex:1;border-radius:14px;padding:22px;background:#2c4268" {g(2, w="टेस्ट रन", fx="pulse")}>Test run</span><span style="flex:1;border-radius:14px;padding:22px;background:#3776ab">Create</span></div></div>
{card(70, 610, 460, 190, two("🌍 Time zone", "check it before you save"), g(1, w="टाइम ज़ोन", fx="pop"), "padding:42px 34px")}{card(570, 610, 460, 190, two("▶ Test run", "GitHub took the ring", "color:#58c17c"), g(2, w="टेस्ट रन", fx="pop"), "padding:42px 34px")}
{card(70, 830, 960, 190, f'<div style="display:flex;gap:40px;align-items:center"><b style="font:900 104px/1 Inter Display,Inter;letter-spacing:-4px;color:#ffd43b">06:07</b><div>' + two("Not exactly 06:00", f'<span {g(2, w="भीड़")}>the start of an hour is the busiest time</span>') + '</div></div>', g(2, w="छह बजकर", fx="pop"), "padding:42px 40px")}
<div class="lbl" style="left:75px;top:1034px;font-size:21px">Steps from cron-job.org’s documentation and open source code. Buttons may differ a little.</div></section>''')

# 13 ---- speed (true to scale: 1 second = 130 px)
runs = [5.0, 4.4, 6.9, 6.9, 5.9]
S.append(f'''<section class="scene" data-scene="speed">{prog(3, (1, 2))}{ch("MEASURED", "How fast is the bell?")}
{card(70, 250, 1210, 560, f'<p style="margin:0;font-size:27px">From our request to a working GitHub computer, five tries</p>' + "".join(f'<div style="position:absolute;left:36px;top:{96 + i * 84}px;font:800 30px Inter;color:#9fb3cf" {g(0, w="पाँच बार")}>{i + 1}</div><div style="position:absolute;left:86px;top:{92 + i * 84}px;width:{s * 130:.0f}px;height:50px;border-radius:0 14px 14px 0;background:linear-gradient(90deg,#58c17c55,#58c17c);transform-origin:0 50%" {g(0, w="हर बार", d=None, fx="grow", dur=round(s / 3, 1))}></div><b style="position:absolute;left:{104 + s * 130:.0f}px;top:{98 + i * 84}px;font:800 32px JB;color:#eef3fb" {g(0, w="सात सेकंड")}>{s} s</b>' for i, s in enumerate(runs)), g(0, fx="pop"), "padding:32px 36px")}
<div class="card" style="left:1320px;top:250px;width:530px;height:560px;text-align:center;padding-top:70px;box-shadow:inset 0 0 0 5px #58c17c" {g(0, w="चार से", fx="pop")}><p style="margin:0;font-size:32px">started after</p><div style="font:900 210px/1.1 'Inter Display',Inter;letter-spacing:-9px;color:#58c17c">4–7</div><p style="font-size:40px;font-weight:800;color:#eef3fb">seconds</p><p style="font-size:26px;margin-top:34px;color:#ff8f8f" {g(0, w="काम पर")}>GitHub’s own schedule: 9 h 17 min</p></div>
{card(70, 840, 870, 180, two("What we measured", f'<span {g(1, w="रिक्वेस्ट")}>our own request, sent to GitHub</span>'), g(1, w="नाप", fx="pop"), "padding:42px 40px")}{card(980, 840, 870, 180, two("What we did not", "how late cron-job.org itself is. " + f'<span {g(1, w="गारंटी")}>It gives no guarantee.</span>', "color:#ffd43b"), g(1, w="नहीं नापा", fx="pop"), "padding:42px 40px;box-shadow:inset 0 0 0 4px #ffd43b88")}</section>''')

# 14 ---- errors
err = lambda i, n, t, p, l, w: card(70 + (i % 2) * 900, 250 + (i // 2) * 265, 880, 240, f'<div style="display:flex;gap:38px;align-items:center"><b style="font:900 128px/1 Inter Display,Inter;letter-spacing:-6px;color:#ff8f8f;width:260px">{n}</b><div>{two(t, p, "font-size:40px")}</div></div>', g(l, w=w, fx="pop"), "padding:54px 40px")
S.append(f'''<section class="scene" data-scene="errors">{prog(3, (1, 2))}{ch("NO BELL?", "The number tells you why")}
{err(0, 401, "Unknown token", "wrong, or it has expired", 0, "चार सौ एक")}{err(1, 403, "Not allowed", "Actions needs “Read and write”", 0, "चार सौ तीन")}{err(2, 404, "Not found", "a wrong name, or no access to this repository", 0, "चार सौ चार")}{err(3, 422, "Not possible", f'<span {g(1, w="ब्रांच")}>wrong branch,</span> <span {g(1, w="वर्कफ़्लो")}>or no workflow_dispatch</span>', 1, "चार सौ बाईस")}
{card(70, 800, 1780, 210, '<div style="display:flex;gap:36px;align-items:center"><span style="font-size:88px">📧</span><div>' + two("Keep the “it failed” e-mail on", f'<span {g(2, w="चालू")}>so you know before it is too late</span>', "font-size:42px;color:#ffd43b") + '</div></div>', g(2, w="ईमेल", fx="pop"), "padding:50px 44px;box-shadow:inset 0 0 0 4px #ffd43b99")}{tag(1230, 775, "many failures in a row: switched off", g(2, w="ख़ुद बंद", fx="pop"), "r", 30)}</section>''')

# 15 ---- responsibly
mk = lambda x, y, ok, t, a: f'<div class="x {"g" if ok else "r"}" style="left:{x}px;top:{y}px;font-size:35px" {a}><span class="c">{"✓" if ok else "✗"}</span>{t}</div>'
S.append(f'''<section class="scene" data-scene="safe">{prog(3, (1, 2))}{ch("USE IT RESPONSIBLY", "A quiet, polite night worker")}
{card(70, 250, 870, 640, "", g(0, fx="pop"), "box-shadow:inset 0 0 0 4px #58c17c88")}{card(980, 250, 870, 640, "", g(0, w="हर मिनट", fx="pop"), "box-shadow:inset 0 0 0 4px #ef444488")}
<div class="lbl" style="left:120px;top:290px;font:800 46px Inter;color:#58c17c" {g(0)}>Yes</div><div class="lbl" style="left:1030px;top:290px;font:800 46px Inter;color:#ff8f8f" {g(0, w="हर मिनट")}>No</div>
{mk(120, 400, 1, "Your own websites", g(0, w="अपनी", fx="pop"))}{mk(120, 500, 1, "Sites you look after", g(0, w="देखभाल", fx="pop"))}{mk(120, 600, 1, "Once a day", g(0, w="दिन में", fx="pop"))}{mk(120, 700, 1, "Read the code, run the tests", g(1, w="पहले पढ़िए", fx="pop"))}
{mk(1030, 400, 0, "Every minute, all night", g(0, w="हर मिनट", fx="pop"))}{mk(1030, 500, 0, "Other people’s websites", g(0, w="नहीं", fx="pop"))}{mk(1030, 600, 0, "Run code you never read", g(1, w="बिना पढ़े", fx="pop"))}
{card(70, 920, 1780, 100, '<p style="margin:0;font-size:32px;color:#eef3fb">👀 Claude wrote it. <b style="color:#ffd43b">You decide if it gets the night shift.</b></p>', g(1, w="ड्यूटी", fx="pop"), "padding:28px 40px")}</section>''')

# 16 ---- cinematic: along the rim of a huge clock
ticks = "".join(f'<path d="M1000 {30 if i % 5 else 14}V{70 if i % 5 else 104}" transform="rotate({i * 6} 1000 1000)" stroke="{"#4f8dff" if i % 5 else "#ffd43b"}" stroke-width="{6 if i % 5 else 13}"/>' for i in range(60))
dnum = "".join(f'<text x="{1000 + 760 * math.sin(math.radians(a)):.0f}" y="{1000 - 760 * math.cos(math.radians(a)):.0f}" text-anchor="middle" dominant-baseline="central" transform="rotate({a + 180} {1000 + 760 * math.sin(math.radians(a)):.0f} {1000 - 760 * math.cos(math.radians(a)):.0f})" font-family="Inter" font-weight="900" font-size="120" fill="#6fa2ff" opacity=".55">{n}</text>' for n, a in ((12, 0), (3, 90), (6, 180), (9, 270)))
stn = lambda i, t, body: f'<div class="n6 sta" data-i="{i}"><div class="st6" style="transform:rotateY(180deg) translateZ(2px);background:linear-gradient(165deg,#1c3a70,#0d1d3c)"></div><div class="st6"><h4>{t}</h4>{body}</div></div>'
S.append(f'''<section class="scene" data-scene="demo">{V2CSS}{prog(None, (1, 2, 3))}{ch("ONE MORNING", "From the bell to the report")}
<div class="cine" data-live="ccine"><svg class="sky6" viewBox="0 0 6400 1500" style="position:absolute;left:0;top:60px;width:6400px;height:1500px">{stars}</svg><div class="moon6" style="left:1480px;top:150px;width:130px;height:130px"></div><div class="st3"><div class="w3">
<div class="n6" style="left:0;top:0;transform:rotateX(90deg)"><svg viewBox="0 0 2000 2000" style="position:absolute;left:-1700px;top:-1700px;width:3400px;height:3400px"><circle cx="1000" cy="1000" r="990" fill="#13295a" stroke="#4f8dff" stroke-width="8"/><circle cx="1000" cy="1000" r="640" fill="none" stroke="#2c4570" stroke-width="4"/><circle cx="1000" cy="1000" r="330" fill="#1a3a78" stroke="#4f7dcc" stroke-width="4"/>{dnum}{ticks}<g class="hand6"><path d="M1000 1000L972 120 1000 40 1028 120z" fill="#ffd43b"/><path d="M1000 1000L760 90A940 940 0 0 1 1000 60z" fill="#ffd43b" opacity=".13"/></g><circle cx="1000" cy="1000" r="46" fill="#ffd43b"/></svg></div>
{stn(0, "06:07 · the bell", f'<div class="bl6" style="width:210px;height:230px;margin:34px auto 0;transform-origin:50% 0">{BELL}</div>')}
{stn(1, "GitHub starts a computer", '<div style="margin:34px auto 0;width:420px">' + "".join(f'<div class="led" style="height:70px;margin-bottom:16px;border-radius:14px;background:#20365f;display:flex;align-items:center;gap:16px;padding:0 24px"><i style="width:18px;height:18px;border-radius:50%;background:#58c17c;display:block"></i><i style="flex:1;height:12px;border-radius:6px;background:#3d5f9f;display:block"></i></div>' for _ in range(3)) + '</div>')}
{stn(2, "Every page, the right words", '<div style="margin:22px 60px 0;text-align:left">' + "".join(f'<div class="ln6" style="font:700 33px/1.95 Inter;color:#eaf2ff"><b style="color:#58c17c">✓</b>&nbsp; {n}</div>' for n in SITES) + '</div>')}
{stn(3, "The report is saved", '<div style="margin:30px auto 0;width:440px;height:300px;border-radius:16px;background:#f6f8fd;color:#13213a;text-align:left;padding:28px 34px"><b style="font:800 36px Inter">Morning report</b><p style="font:800 58px/1.3 Inter;color:#1f8a57;margin-top:18px">5 of 5</p><p style="font:600 28px Inter">websites are fine</p></div>')}
{stn(4, "And you?", f'<div style="margin:30px auto 0;width:440px;height:318px;border-radius:18px;overflow:hidden;border:10px solid #e8eefc">{SLEEP}</div>')}
</div></div><div class="vig"></div>
<svg class="grain" width="2020" height="1180"><defs><pattern id="gr8" width="512" height="512" patternUnits="userSpaceOnUse">{grain}</pattern></defs><rect class="grr" width="2020" height="1180" fill="url(#gr8)"/></svg>
<div class="bars"><i class="bt" style="top:0"></i><i class="bb" style="bottom:0"></i></div><div class="capt"><b>01</b><span></span></div></div></section>''')

# 17 ---- repo
S.append(f'''<section class="scene" data-scene="repo">{prog(None, (1, 2, 3))}{ch("THE CODE", "Free on GitHub")}
<div class="gh" style="left:70px;top:250px;width:860px;height:430px" {g(0, fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} projects / <b>night-shift</b></div>{"".join(f'<div class="row" style="font-size:25px;padding:12px 24px" {g(0, w=w) if w else ""}><span>📄 {a}</span><span>{b}</span></div>' for a, b, w in (("PROMPT.md", "the prompt for Claude", "प्रॉम्प्ट"), ("check_sites.py", "the morning check", None), ("sites.csv", "your list", "सूची"), ("night-shift.yml", "the workflow", "वर्कफ़्लो"), ("ring.py", "rings the bell", None), ("how_late.py", "measures the delay", None)))}</div>
{card(970, 250, 880, 200, f'<div style="font:600 27px Inter;color:#9fb3cf">Put the workflow file here</div><div style="font:700 34px JB;color:#ffd43b;margin-top:16px">.github/workflows/night-shift.yml</div>', g(0, w="फ़ोल्डर", fx="pop"), "padding:44px 38px")}
<div class="gh" style="left:970px;top:480px;width:880px;height:200px" {g(0, w="चौबीस", fx="pop")}><div class="hd">{icon("githubactions", 30)} Actions</div><div class="row" style="font-family:Inter;font-size:33px;padding:34px 28px"><span><span style="color:#3fb950">✓</span> 24 tests passed</span><span style="font-size:27px">Windows and Linux</span></div></div>
<div class="win term" style="left:70px;top:710px;width:860px;height:310px" {g(1, fx="pop")}><div class="bar"><i></i><i></i><i></i><span class="nm">Test your key</span></div><div class="body" style="font-size:26px;line-height:1.7"><span class="cl" {typed(1, w="रिंग", n=44)}><span class="ps">$</span> python ring.py you/repo night-shift.yml</span><span class="cl ok" {typed(1, w="घंटी", n=20)}>The bell rang.</span><span class="cl" {typed(1, w="देख", n=44)}>GitHub created the run 1 second(s) later.</span></div></div>
<div class="win term" style="left:970px;top:710px;width:880px;height:310px" {g(2, fx="pop")}><div class="bar"><i></i><i></i><i></i><span class="nm">How late is GitHub’s clock?</span></div><div class="body" style="font-size:25px;line-height:1.7"><span class="cl" {typed(2, w="हाउ लेट", n=52)}><span class="ps">$</span> python how_late.py you/repo job.yml 05:23</span><span class="cl red" {typed(2, w="ख़ुद नाप", n=46)}>27 Dec, planned 05:23 UTC: 6 h 33 min late</span><span class="cl red" {typed(2, w="नाप", n=46)}>28 Dec, planned 05:23 UTC: 9 h 17 min late</span></div></div></section>''')

# 18 + 19 ---- challenge, outro
S.append(f'''<section class="scene" data-scene="challenge">{prog(None, (1, 2, 3))}{ch("YOUR TURN", "One more job for the night shift")}
{card(130, 280, 800, 400, '<span class="num">1</span><h3 style="font-size:46px">🔗 Broken links</h3><p style="font-size:33px;margin-top:20px">Open a page, test every link on it, and list the dead ones.</p>', g(0, w="लिंक", fx="pop"), "padding:44px 46px")}
{card(990, 280, 800, 400, '<span class="num">2</span><h3 style="font-size:46px">💾 A daily backup</h3><p style="font-size:33px;margin-top:20px">Copy one important file every morning. Keep the last seven.</p>', g(0, w="बैकअप", fx="pop"), "padding:44px 46px")}
<div class="card" style="left:130px;top:740px;width:1660px;padding:46px 50px" {g(1, fx="pop")}><p style="margin:0;font:600 28px Inter;color:#9fb3cf">💬 Comment</p><h3 style="font:600 40px JB;margin-top:16px">My night shift → github.com/&lt;you&gt;/night-shift</h3></div></section>''')
S.append(f'''<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:280px;width:1660px;font-size:68px" {g(0, w="जो काम")}>“The same work every day? <span {g(0, w="मशीन को")}>Give it to a machine.</span></div><div class="quote" style="left:130px;top:430px;width:1660px;color:#ffd43b;font-size:68px" {g(0, w="जो हर बार")}>New work every time? <span {g(0, w="अपने पास")}>Keep it for yourself.”</span></div>
{card(130, 770, 1000, 150, '<p style="margin:0">Ideas for later</p><h3>A free website with Claude</h3>', g(1, w="वेबसाइट", fx="pop"), "padding:22px 30px")}<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div></section>''')

JS = """
(function(){
const cl=(x)=>Math.max(0,Math.min(1,x)),eo=(x)=>1-Math.pow(1-cl(x),3),io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},sm=(a,b,x)=>cl((x-a)/(b-a));
const back=(x)=>{x=cl(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const cam=(K,t)=>{let c=K[0][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];c={};for(const k in A)c[k]=A[k]+(B[k]-A[k])*u;}if(t>=K[K.length-1][0])c=K[K.length-1][1];return c;};
const place=(w,c,t)=>{const q=Math.sin(t*.7)*.5;w.style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+q*.3}deg) rotateY(${c.yaw+q}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;};
const cap=(e,list,at,t,on)=>{let i=0;at.forEach((x,k)=>{if(t>=x)i=k});e.querySelector('b').textContent='0'+(i+1);e.querySelector('span').textContent=list[i];const q=t-at[i];e.style.opacity=on*cl(q/.35);e.style.transform=`translateX(${(1-eo(q/.5))*-30}px)`;};
const V=(x,y,z,d,yaw,pitch)=>({x,y,z,d,yaw,pitch}),swing=(t,a)=>t<a?0:Math.sin((t-a)*7)*26*Math.exp(-(t-a)*.55);
window.LIVE.chook=function(el,t,s){
 const st=s.steps,L=s.lens,q=(x)=>el.querySelector(x),r=st[1]+L[1]*.07,o=st[1]+L[1]*.36,m=st[1]+L[1]*.72,e=st[2];
 // one long sideways move along the street: the sleeper, the tower, the five websites, the phone; then up and back to see it all
 place(q('.w3'),cam([[0,V(-2600,-20,0,-150,0,2)],[L[0]*.45,V(-2520,-80,0,150,8,0)],[st[1]-.1,V(-1330,-230,0,330,12,3)],[r+.3,V(-1240,-470,0,-20,-5,9)],[r+1.5,V(-1050,-330,0,260,-12,3)],[o+.2,V(-150,-40,0,120,-22,-2)],[m-.5,V(2150,-40,0,90,-22,-2)],[m+.7,V(3180,-40,60,-120,6,0)],[e-.2,V(3240,-40,60,-190,4,0)],[e+1.6,V(700,-330,0,3700,-7,-10)],[s.dur+1,V(560,-330,0,3500,3,-9)]],t),t);
 q('.mo').style.transform=`translate3d(${-2300+cl(t/(s.dur))*5200}px,${-1250-Math.sin(cl(t/s.dur)*Math.PI)*260}px,-1300px)`;
 el.querySelectorAll('.zz').forEach((z,i)=>{const u=(t*.45+i*.33)%1;z.style.opacity=Math.sin(u*Math.PI);z.style.transform=`translate(${u*36}px,${-u*60}px)`;});
 const h=23.5+(6+7/60+.5)*io(sm(.8,r,t)),mi=(h%1)*360;q('.tow6 .hh').setAttribute('transform',`rotate(${(h%12)*30} 100 100)`);q('.tow6 .mm').setAttribute('transform',`rotate(${mi} 100 100)`);
 q('.bell').style.transform=`rotate(${swing(t,r)}deg)`;
 el.querySelectorAll('.wave6').forEach((w,i)=>{const u=sm(r+i*.4,r+i*.4+1.8,t);w.style.opacity=u>0&&u<1?(1-u)*.9:0;w.style.transform=`scale(${.3+u*3.2})`;});
 el.querySelectorAll('.s6').forEach((d,i)=>{const at=o+(m-o-.6)*i/4.6,u=eo(sm(at,at+.35,t)),k=back(sm(at+.2,at+.6,t)),bad=i===4;d.style.transform=`translate3d(${-100+i*610}px,${i%2?-50:20}px,${i%2?-120:60}px) rotateY(18deg)`;
  d.querySelector('.p6').style.opacity=.05+.95*u;const x=d.querySelector('.site6');x.style.boxShadow=u>.4?`0 0 0 6px ${bad?'#ef4444':'#58c17c'},0 0 90px ${bad?'#ef444488':'#58c17c66'}`:'0 0 0 4px #2c4570';
  const m2=d.querySelector('em');m2.textContent=bad?'!':'✓';m2.style.background=bad?'#ef4444':'#58c17c';m2.style.color=bad?'#fff':'#0c2a17';m2.style.opacity=sm(at+.2,at+.35,t);m2.style.transform=`scale(${.4+.6*k})`;d.querySelector('b').style.color=u>.4?'#13213a':'#cfe0f5';});
 const n=q('.nt6'),nu=back(sm(m+.75,m+1.2,t));n.style.opacity=sm(m+.75,m+.95,t);n.style.transform=`translateY(${(1-nu)*-60}px)`;
 cap(q('.hcap'),['You are asleep','06:07: the bell rings','Every website is opened','A message only if it breaks'],[.3,r-.2,o,m+.5],t,1-sm(e-.1,e+.3,t));
 el.querySelectorAll('.hchips .chip').forEach((c,i)=>{const at=e+L[2]*[.06,.38,.66][i],v=back(sm(at,at+.4,t));c.style.opacity=sm(at,at+.2,t);c.style.transform=`translateY(${(1-v)*40}px)`;});
};
window.LIVE.ccine=function(el,t,s){
 const st=s.steps,L=s.lens,on=sm(.05,.8,t),R=1480,A=[0,58,122,196,268],rad=Math.PI/180;el.style.opacity=on;
 el.querySelectorAll('.bars i').forEach(b=>b.style.height=100*io(sm(.2,1.2,t))+'px');
 // the camera stays outside the rim and rides with the hand of the clock, always looking in over the dial
 const at=[st[1]-.1,st[2]-.1,st[3]-.1,st[4]-.1,st[4]+L[4]*.44],P=(a,d,p,y)=>({a,d,pitch:p,y:y==null?-250:y});
 const K=[[0,P(-70,2500,-34,-60)],[at[0]+.2,P(A[0],-250,-8,-265)]];
 for(let i=1;i<5;i++){K.push([at[i]-.05,P(A[i-1]+6,-280,-7,-265)]);K.push([at[i]+1.15,P(A[i],i===2?-330:-250,-8,-265)]);}
 K.push([st[4]+L[4]*.8,P(A[4]+4,-300,-6,-265)]);K.push([st[4]+L[4]+.8,P(A[4]+40,1900,-27,-120)]);
 const c=cam(K,t),X=R*Math.sin(c.a*rad),Z=-R*Math.cos(c.a*rad),far=cl((c.d+100)/1700);place(el.querySelector('.w3'),{x:X*(1-far),y:c.y,z:Z*(1-far),d:c.d+far*900,yaw:180+c.a,pitch:c.pitch},t);
 el.querySelector('.sky6').style.transform=`translateX(${-(((c.a+80)*9)%4000)}px)`;
 el.querySelector('.hand6').setAttribute('transform',`rotate(${c.a} 1000 1000)`);
 el.querySelectorAll('.sta').forEach((d,i)=>{const u=back(sm(at[i]-.5,at[i]+.4,t));d.style.transform=`translate3d(${R*Math.sin(A[i]*rad)}px,0,${-R*Math.cos(A[i]*rad)}px) rotateY(${-(180+A[i])}deg) scale(${.55+.45*u})`;d.style.opacity=.25+.75*sm(at[i]-.5,at[i],t);});
 el.querySelector('.bl6').style.transform=`rotate(${swing(t,st[1]+L[1]*.62)*.9}deg)`;
 el.querySelectorAll('.led').forEach((e,i)=>{const v=sm(at[1]+.9+i*.3,at[1]+1.1+i*.3,t);e.style.opacity=.3+.7*v;e.children[0].style.opacity=v*(.6+.4*Math.sin(t*9+i));e.children[1].style.transform=`scaleX(${.15+.85*Math.abs(Math.sin(t*1.7+i))*v})`;e.children[1].style.transformOrigin='0 50%';});
 el.querySelectorAll('.ln6').forEach((e,i)=>{const a=st[3]+L[3]*(.22+.14*i);e.style.opacity=.15+.85*sm(a,a+.2,t);e.style.transform=`translateX(${(1-eo(sm(a,a+.4,t)))*-24}px)`;});
 cap(el.querySelector('.capt'),['One morning','06:07, the bell','A few seconds later, GitHub is awake','Five websites, five times the right words','Saved. You sleep on'],[.3,st[1],st[2],st[3],st[4]],t,on);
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
(HERE / "templates" / "pfa_claude_cronjob.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S))
