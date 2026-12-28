#!/usr/bin/env python3
"""Builds templates/pfa_phone_app.html: an app made with only a phone. The phone is the stage; every app picture is real (shoot_phone_app.py)."""
import base64
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, ch, g, typed, editor, icon = (NS[k] for k in ("CSS", "ch", "g", "typed", "editor", "icon"))
INTRO, V2CSS, LIVEJS, HOOK_CSS, grain = (NS[k] for k in ("INTRO", "V2CSS", "LIVEJS", "HOOK_CSS", "grain_dots"))
PROJ = HERE.parent / "projects/kharcha-phone-app"
SPEC = json.loads((HERE / "specs/pfa_phone_app.json").read_text(encoding="utf-8"))
SAY = {s["id"]: s["say"] for s in SPEC["scenes"]}
val = lambda x: x if isinstance(x, str) else next(iter(x.values()))
APPICON = (PROJ / "app/icon.svg").read_text(encoding="utf-8").replace("sans-serif", "Inter,sans-serif").replace('width="512" height="512" viewBox', 'width="100%" height="100%" viewBox')
LINES = len((PROJ / "first-version/index.html").read_text(encoding="utf-8").splitlines())
PICS = sorted((HERE / "assets/phone_app").glob("*.jpg"))      # inside the page, so the reel cutter finds them too

XCSS = """<style>
.pf{position:absolute;background:#05080f;box-shadow:0 0 0 3px #46618f,0 40px 90px #000a}
.pf .sc{position:absolute;overflow:hidden;background:#0f1115}
.pf img{position:absolute;left:0;top:0;width:100%;display:block}
.hs{position:absolute;inset:0;background:radial-gradient(130% 70% at 20% 10%,#3667b5,transparent 60%),radial-gradient(120% 70% at 100% 90%,#7b4bb8,transparent 60%),#16284a}
.hs .ap{position:absolute;border-radius:24%;background:#ffffff2e}
.hs .me{position:absolute;border-radius:24%;overflow:hidden;box-shadow:0 8px 22px #0008}
.hs .nm{position:absolute;text-align:center;font-family:Inter;font-weight:700;color:#fff;text-shadow:0 2px 6px #0009}
.gp{position:absolute;inset:0;background:#0d1117;color:#e6edf3;font-family:Inter;text-align:left}
.gp .top{height:58px;background:#161b22;border-bottom:1px solid #30363d;display:flex;align-items:center;gap:10px;padding:0 18px;font:700 22px Inter}
.gp .in{padding:20px 20px}.gp .in label{display:block;font:600 21px Inter;color:#9aa7b6;margin:0 0 8px}
.gp .f{border:2px solid #30363d;border-radius:10px;background:#010409;font:600 25px JB;padding:12px 14px;margin-bottom:18px}
.gp .bt{background:#238636;border-radius:10px;font:800 24px Inter;padding:14px;text-align:center}
.gp .cd{font:500 17px/1.6 JB;color:#a5d6ff;white-space:pre;overflow:hidden}
.pr .ln1{position:relative;font:600 30px/1.72 Inter;color:#eef3fb;padding-left:4px;white-space:nowrap}
.pr .ln1 .mk{left:-8px;top:4px;height:45px;opacity:var(--m,0);transform-origin:0 50%;transform:scaleX(var(--m,0));z-index:0}
.pr .ln1 b{position:relative;font-weight:600;z-index:1}
.glap{position:absolute;left:-560px;top:-390px;width:1120px;height:700px;border:7px dashed #6f8fc4;border-radius:34px;background:#0c1a3355;transform-origin:50% 100%;display:flex;align-items:center;justify-content:center;font-size:290px}
.gdeck{position:absolute;left:-660px;top:310px;width:1320px;height:600px;border:7px dashed #6f8fc4;border-radius:0 0 40px 40px;background:#0c1a3355;transform-origin:50% 0}
.pan{position:absolute;border-radius:28px;background:linear-gradient(160deg,#16305af2,#0b1832);box-shadow:0 0 0 3px #4f8dff77,0 40px 90px #000a;overflow:hidden}
.pan .nt{font:800 30px Inter;color:#9fc3ff;padding:24px 28px 0}
.fly{position:absolute;border-radius:18px;padding:16px 26px;background:#13284ce8;box-shadow:0 0 0 2px #4f8dff66;font:700 34px Inter;white-space:nowrap}
.pill{position:absolute;border-radius:999px;background:#ffd43b;color:#13213a;font-family:Inter;font-weight:800;white-space:nowrap;text-align:center}
.xx{color:#ff8f8f}.okk{color:#58c17c}
</style>"""
XCSS += "<style>" + "".join(f".i-{p.stem}{{content:url(data:image/jpeg;base64,{base64.b64encode(p.read_bytes()).decode()})}}" for p in PICS) + "</style>"
S = []
card = lambda x, y, w, h, body, a, extra="": f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" {a}>{body}</div>'
tag = lambda x, y, t, a, cls="", size=27: f'<div class="tag {cls}" style="left:{x}px;top:{y}px;font-size:{size}px{"" if cls else ";background:#2c4268;color:#cfe0f5"}" {a}>{t}</div>'
P = "padding:22px 30px"


def phone(x, y, h, inner, a="", cls="", style=""):
    """A phone of our own drawing, h pixels high. inner fills the screen (the app's own shape, 720 x 1467)."""
    pad = round(h * .018); w = round((h - 2 * pad) * 720 / 1467) + 2 * pad
    return f'<div class="pf {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{h * .062:.0f}px;{style}" {a}><div class="sc" style="inset:{pad}px;border-radius:{h * .047:.0f}px">{inner}</div></div>'


shot = lambda n, a="": f'<img class="i-{n}" {a}>'


def home(w, mine=True, a="", name="Kharcha"):
    """A home screen, w pixels wide: empty app places and our icon."""
    s, gap = w * .19, w * .048; out = ""
    for i in range(12):
        x, y = gap + (i % 4) * (s + gap), w * .52 + (i // 4) * (s + w * .15)
        if i != 5: out += f'<div class="ap" style="left:{x:.0f}px;top:{y:.0f}px;width:{s:.0f}px;height:{s:.0f}px"></div>'
        elif mine: out += f'<div class="ico" style="position:absolute;inset:0" {a}><div class="me" style="left:{x:.0f}px;top:{y:.0f}px;width:{s:.0f}px;height:{s:.0f}px">{APPICON}</div><div class="nm" style="left:{x - gap:.0f}px;top:{y + s + w * .035:.0f}px;width:{s + 2 * gap:.0f}px;font-size:{w * .046:.0f}px">{name}</div></div>'
    return f'<div class="hs"><div class="nm" style="left:0;right:0;top:{w * .24:.0f}px;font-size:{w * .17:.0f}px;font-weight:300">10:30</div>{out}</div>'


def prog(on=None, done=()):
    names = ["1 Prompt", "2 Publish", "3 Test", "4 Fix", "5 Python check"]
    return '<div class="prog">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


# 1 ---- cold open: the laptop that is not there falls away, the phone stands up in its place
SW = round((860 - 30) * 720 / 1467)
S.append(f'''<section class="scene" data-scene="hook">{XCSS}{V2CSS}{HOOK_CSS}
<div class="hk" data-live="phook"><div class="st3"><div class="w3">
<div class="floor" style="transform:translate3d(0,470px,-300px) rotateX(90deg);left:-3200px;top:-1600px"></div>
<div class="gdeck"></div><div class="glap">💻<i style="position:absolute;left:50%;top:50%;width:560px;height:26px;margin:-13px 0 0 -280px;border-radius:13px;background:#ef4444;transform:rotate(-32deg)"></i></div>
<div class="pan chat" style="left:-330px;top:-270px;width:660px;height:540px"><div class="nt">Free AI chat</div><div style="margin:24px 28px;background:#ffd43b;color:#13213a;border-radius:22px 22px 6px 22px;padding:20px 24px;font:700 31px/1.4 Inter">Make a small expense app for my phone.</div><div style="margin:0 28px;background:#0a1222;border-radius:18px;padding:18px 24px;font:600 25px/1.65 JB;color:#a5d6ff">&lt;!DOCTYPE html&gt;<br>&lt;html lang="en"&gt;<br>&lt;title&gt;Kharcha…</div></div>
<div class="pan hub" style="left:-330px;top:-270px;width:660px;height:540px"><div class="nt" style="color:#e6edf3;display:flex;gap:14px;align-items:center">{icon("github", 44, "e6edf3")} GitHub</div><div style="margin:26px 28px 0;background:#0d1117;border-radius:18px;padding:22px 26px;font:600 28px/1.7 JB;color:#c9d1d9">📄 index.html<br>📄 sw.js<br>📄 icon.svg</div><div style="margin:24px 28px;font:800 32px Inter;color:#58c17c">✓ Your site is live</div></div>
<div class="hero3" style="position:absolute;left:0;top:0;transform-style:preserve-3d">{phone(-(SW + 30) // 2, -430, 860, home(SW) + f'<div class="appz" style="position:absolute;inset:0;overflow:hidden;background:#0f1115">{shot("v2_3")}</div><div class="pill air" style="left:50%;bottom:44px;margin-left:-150px;width:300px;font-size:27px;padding:10px 0">✈ No internet</div><div class="tapr" style="position:absolute;width:110px;height:110px;margin:-55px 0 0 -55px;border-radius:50%;border:8px solid #ffd43b"></div>')}</div>
</div></div><div class="vig"></div><div class="hcap"><b>01</b><span></span></div>
<div class="hchips"><div class="chip"><span class="ic">🤖</span>Free AI chat</div><div class="chip y"><span class="ic">{icon("github", 34, "13213a")}</span>Free GitHub</div><div class="chip"><span class="ic">🚫</span>No Play Store</div></div>
</div></section>''')
S.append(INTRO)

# 3 ---- plan
need = [("📱", "A phone", "any phone with a browser", "फ़ोन"), ("🤖", "An AI chat", "a free account", "एआई चैट"), ("🐙", "GitHub", "a free account", "गिटहब अकाउंट")]
parts = [("Prompt", "tell the AI clearly what you want", "सही बात"), ("Publish", "put the app online", "लाइव"), ("Test", "find what fails", "कमियाँ"), ("Fix", "let the AI repair it", "ठीक"), ("Python check", "20 tests, a bonus", "जाँच")]
S.append(f'''<section class="scene" data-scene="plan">{prog()}{ch("THE PLAN", "One phone, five parts")}
<div class="big" style="left:110px;top:230px;font-size:190px" {g(0, w="रुपया", fx="pop")}>₹0</div>
''' + "".join(card(110, 480 + i * 130, 590, 112, f'<div style="display:flex;gap:24px;align-items:center"><span style="font-size:50px">{e}</span><div><h3 style="font-size:32px">{t}</h3><p style="margin:0;font-size:24px">{p}</p></div></div>', g(0, w=w, fx="pop"), "padding:18px 28px") for i, (e, t, p, w) in enumerate(need))
         + f'<div class="lbl" style="left:120px;top:885px;font:600 25px JB" {g(0, w="डिस्क्रिप्शन")}>Full code: link in the description ↓</div>'
         + "".join(card(780, 246 + i * 124, 1070, 106, f'<div style="display:flex;align-items:center;gap:28px"><span class="num" style="margin:0">{i + 1}</span><h3 style="width:290px;font-size:36px">{t}</h3><p style="margin:0;font-size:28px">{p}</p></div>', g(1, w=w, fx="pop"), "padding:20px 30px") for i, (t, p, w) in enumerate(parts))
         + card(780, 885, 1070, 135, f'<p style="margin:0;font-size:30px;color:#eef3fb">We used <b style="color:#ffd43b">Claude</b>. Any AI chat can do this.</p><p style="margin-top:6px;font-size:25px" {g(2, w="अलग")}>Your code will look a little different, and that is fine.</p>', g(2, w="क्लॉड", fx="pop"), P) + "</section>")

# 4 ---- flow
M = '<defs><marker id="pa1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#ffd43b"/></marker></defs>'
bx = lambda x, y, w, h, e, t, sub, a, cls="": f'<div class="bx {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {a}><span class="e">{e}</span>{t}<small>{sub}</small></div>'
pth = lambda d, n, a: f'<path d="{d}" stroke="#ffd43b" stroke-width="6" fill="none" marker-end="url(#pa1)" stroke-dasharray="{n}" data-len="{n}" {a}/>'
S.append(f'''<section class="scene" data-scene="flow">{prog()}{ch("HOW IT WORKS", "The whole way in one picture")}
{bx(90, 330, 350, 240, "💬", "Your message", "typed on the phone", g(1, fx="pop"))}{bx(560, 330, 350, 240, "🤖", "AI chat", "writes the code", g(1, w="एआई", fx="pop"))}{bx(1030, 330, 350, 240, "🐙", "GitHub", "keeps the file", g(2, w="गिटहब पर", fx="pop"))}{bx(1500, 330, 350, 240, "🔗", "Your link", "GitHub Pages", g(2, w="लिंक", fx="pop"), "y")}
{tag(640, 600, "index.html", g(1, w="इंडेक्स", fx="pop"), "", 30)}{tag(1090, 600, "opens on any phone", g(2, w="किसी भी", fx="pop"), "g", 28)}
<svg class="arr">{M}{pth("M445 450H548", 105, g(1, w="एआई", fx="draw"))}{pth("M915 450H1018", 105, g(2, w="गिटहब पर", fx="draw"))}{pth("M1385 450H1488", 105, g(2, w="लिंक", fx="draw"))}</svg>
{card(90, 740, 860, 250, '<div style="display:flex;gap:30px;align-items:center"><span style="font-size:104px">📱</span><div><h3 style="font-size:42px">Your entries</h3><p style="font-size:30px;margin-top:8px">stay in the browser of your phone</p></div></div>', g(3, w="खर्चे", fx="pop"), "padding:58px 40px;box-shadow:inset 0 0 0 4px #58c17c")}
{card(990, 740, 860, 250, '<div style="display:flex;gap:30px;align-items:center"><span style="font-size:104px">🐙</span><div><h3 style="font-size:42px">On GitHub</h3><p style="font-size:30px;margin-top:8px">only the code, <b class="okk">no expenses</b></p></div></div>', g(3, w="नहीं जाते", fx="pop"), "padding:58px 40px")}</section>''')

# 5 ---- prompt
pl = [l.lstrip("> ").strip() for l in (PROJ / "prompts.md").read_text(encoding="utf-8").split("## Prompt 1")[1].split("## Prompt 2")[0].strip().splitlines()]
cue = {1: (1, "एक ही फ़ाइल"), 2: (2, "ऊपर"), 3: (2, "रक़म"), 5: (3, "सेव"), 6: (3, "बटन"), 7: (3, "सिर्फ़ कोड")}
short = [pl[0], "- One file: index.html. No libraries, no server.", "- Big total for this month on top. Today's total below it.", "- I type an amount, tap a category (Food, Travel, Bills,<br>&nbsp;&nbsp;Other), and it is saved.", "- Show a list of entries, each with a delete button.", "- Save everything on my phone, so it is still there<br>&nbsp;&nbsp;when I open the app again.", "- Big buttons, dark colours, Indian rupees.", pl[-1]]
assert [re.sub(r"<br>(&nbsp;)+", " ", x) for x in short] == pl, pl
S.append(f'''<section class="scene" data-scene="prompt">{prog(1)}{ch("PART 1", "Tell the AI clearly")}
{card(60, 250, 1080, 110, '<span style="font:700 34px Inter">❌ “Make me an expense app”</span><span style="font:600 27px Inter;color:#ff8f8f;margin-left:26px">it must guess the rest</span>', g(0, w="खर्चे का", fx="pop"), "padding:32px 32px;box-shadow:inset 0 0 0 3px #ef444488")}
<div class="win pr" style="left:60px;top:385px;width:1080px;height:640px" {g(1, fx="pop")}><div class="bar"><i></i><i></i><i></i><span class="nm">✅ our real message to the AI</span></div><div style="padding:20px 32px">{"".join(f'<div class="ln1">' + (f'<div class="mk" style="width:1010px;{"height:100px" if "<br>" in l else ""}" {g(cue[i][0], w=cue[i][1], fx="mark")}></div>' if i in cue else "") + f'<b>{l}</b></div>' for i, l in enumerate(short))}</div></div>
{phone(1290, 215, 820, shot("v1_empty") + "".join(shot(n, g(2, d=.0, w=w, fx="fade", dur=.01)) for n, w in (("v1_typed", "रक़म"), ("v1_1", "एंट्री सेव"))) + "".join(f'<div style="position:absolute;left:3%;right:3%;top:{t}%;height:{h}%;border:6px solid #ffd43b;border-radius:18px" {a}></div>' for t, h, a in ((3.5, 9.5, g(2, w="ऊपर", until=3)), (14, 6.5, g(2, w="नीचे", until=3)), (32, 18.5, g(3, w="बटन")))), g(1, w="फ़ोन से", fx="pop"))}
{tag(1720, 270, "month", g(2, w="ऊपर", fx="pop"), "", 28)}{tag(1720, 340, "today", g(2, w="नीचे", fx="pop"), "", 28)}{tag(1720, 500, "big", g(3, w="बटन", fx="pop"), "", 28)}{tag(1720, 270 + 340, "saved ✓", g(2, w="सेव", fx="pop"), "g", 28)}</section>''')

# 6 ---- code
S.append(f'''<section class="scene" data-scene="code">{prog(1)}{ch("PART 1", "The code the AI gave us")}
<div class="big" style="left:1500px;top:215px;font-size:170px" {g(0, w="एक सौ तीस", fx="pop")}>{LINES}</div><div class="lbl" style="left:1512px;top:400px;font-size:30px" {g(0, w="लाइन")}>lines, one file</div>
{editor(60, 250, 1370, 150, "index.html: saving", [("localStorage.setItem(KEY, JSON.stringify(next));", typed(1, w="लोकल", n=48))])}
{card(60, 420, 1370, 90, '<p style="margin:0;font-size:29px;color:#eef3fb">📱 kept in this phone’s browser, also after you close the app</p>', g(1, w="फ़ोन में", fx="pop"), "padding:26px 32px")}
{editor(60, 540, 1370, 150, "index.html: money", [("const paise = Math.round(parseFloat(amount) * 100);", typed(2, n=52))])}
{card(60, 710, 1370, 90, f'<p style="margin:0;font:700 34px JB"><span style="color:#ffd43b">₹45.50</span> × 100 = <span class="okk" {g(2, w="चार हज़ार")}>4550</span> <span style="font:600 27px Inter;color:#9fb3cf" {g(2, w="पूरे नंबर")}>&nbsp; paise, a whole number</span></p>', g(2, w="पैंतालीस", fx="pop"), "padding:22px 32px")}
{editor(60, 830, 1370, 150, "index.html: wrong amounts", [("if (!(paise > 0)) return;", typed(3, n=26))])}
{phone(1505, 470, 560, shot("v1_3") + f'<div style="position:absolute;inset:0" {g(3, w="माइनस", dur=.01)}>{shot("v1_minus")}</div>', g(1, w="एंट्रीज़", fx="pop"))}
{tag(1050, 905, "0 and −50: not saved ✓", g(3, w="सेव ही", fx="pop"), "g", 26)}
<div class="lbl" style="left:60px;top:1000px;font-size:22px" {g(1)}>Lines shortened a little for the screen</div></section>''')

# 7 ---- publish: four phone screens
ghp = lambda t, body: f'<div class="gp"><div class="top">{icon("github", 28, "e6edf3")} {t}</div><div class="in">{body}</div></div>'
sc1 = ghp("New repository", f'<label>Repository name</label><div class="f" {typed(0, w="खर्चा", n=16)}>kharcha</div><label>Visibility</label><div class="f" style="font-family:Inter" {g(0, w="पब्लिक")}>🌐 Public <span style="float:right;color:#58c17c">✓</span></div><div class="bt" {g(0, w="बनाइए", fx="pulse")}>Create repository</div>')
sc2 = ghp("kharcha / new file", f'<label>File name</label><div class="f" {typed(1, w="इंडेक्स", n=20)}>index.html</div><div class="f cd" style="height:235px;font-size:19px" {g(1, w="पेस्ट")}>&lt;!DOCTYPE html&gt;\n&lt;html lang="en"&gt;\n&lt;head&gt;\n&lt;meta charset="utf-8"&gt;\n&lt;title&gt;Kharcha&lt;/title&gt;\n…</div><div class="bt" {g(1, w="कमिट", fx="pulse")}>Commit changes</div>')
sc3 = ghp("Settings › Pages", f'<label>Source</label><div class="f" style="font:600 22px Inter" {g(2, w="डिप्लॉय")}>Deploy from a branch ▾</div><label>Branch</label><div style="display:flex;gap:12px"><div class="f" style="flex:1" {g(2, w="मेन")}>main ▾</div><div class="f" style="flex:1;font-size:21px;white-space:nowrap" {g(2, w="मेन", d=.5)}>/(root) ▾</div></div><div class="bt" style="background:#30363d" {g(2, w="सेव", fx="pulse")}>Save</div>')
sc4 = f'<div style="position:absolute;left:0;right:0;top:0;height:58px;background:#dfe6f1;color:#13213a;font:700 17px/58px JB;text-align:center">you.github.io/kharcha/</div><div style="position:absolute;left:0;right:0;top:58px;bottom:0;overflow:hidden" {g(3, w="तैयार")}>{shot("v1_empty")}</div>'
S.append(f'''<section class="scene" data-scene="publish">{prog(2, (1,))}{ch("PART 2", "Put the app online")}
''' + "".join(phone(70 + i * 460, 300, 700, s, g(k, w=w, fx="pop")) + f'<div class="lbl" style="left:{70 + i * 460}px;top:236px;width:360px;text-align:center;font:800 29px Inter;color:#ffd43b" {g(k, w=w)}>{t}</div>' for i, (s, t, k, w) in enumerate(((sc1, "1 Repository", 0, "रिपॉज़िटरी"), (sc2, "2 Paste the code", 1, None), (sc3, "3 Switch on Pages", 2, "पेजेस"), (sc4, "4 Open your link", 3, None))))
         + f'''{tag(530, 1022, "exactly this name: index.html", g(1, w="बिल्कुल", until=4, fx="pop"), "", 25)}{tag(1440, 1022, "wait a few minutes ⏳", g(3, until=4, fx="pop"), "", 25)}
<div class="card" style="left:300px;top:1012px;width:1320px;height:58px;padding:12px 24px;text-align:center" {g(4, fx="pop")}><p style="margin:0;font-size:26px;color:#eef3fb">A button is missing? <span {g(4, w="ब्राउज़र")}>Browser menu ⋮ → <b style="color:#ffd43b">Desktop site</b></span></p></div></section>''')

# 8 ---- mistake
bad = [("✈️", "No internet", "the app does not open", 1, "खुला ही"), ("🖼️", "No icon", "of its own on the home screen", 2, "आइकन"), ("🧹", "Browser data cleared", "all entries are gone", 2, "साफ़")]
dino = '<div style="position:absolute;inset:0;background:#202124;color:#9aa0a6;font-family:Inter;padding:150px 34px"><div style="font-size:70px">🦖</div><div style="font:600 38px Inter;color:#e8eaed;margin:26px 0 14px">No internet</div><div style="font:600 20px JB">ERR_INTERNET_DISCONNECTED</div></div>'
S.append(f'''<section class="scene" data-scene="mistake">{prog(3, (1, 2))}{ch("PART 3 · COMMON MISTAKE", "“It works, so it is ready”")}
{phone(110, 230, 810, shot("v1_3") + f'<div style="position:absolute;inset:0" {g(1, w="इंटरनेट", dur=.15)}>{dino}</div>', g(0, fx="pop"))}
{tag(180, 960, "✓ works with internet", g(0, d=.6, until=1, fx="pop"), "g", 27)}
{"".join(card(590, 246 + i * 152, 1260, 134, f'<div style="display:flex;align-items:center;gap:30px"><span style="font-size:60px">{e}</span><div><h3 style="font-size:38px">{t}</h3><p style="margin:0;font-size:28px">{p}</p></div><span class="xx" style="margin-left:auto;font:900 50px Inter">✗</span></div>', g(k, w=w, fx="pop"), P) for i, (e, t, p, k, w) in enumerate(bad))}
{card(590, 730, 610, 280, '<h3 style="font-size:34px" class="xx">Don’t</h3><p style="font-size:30px;margin-top:14px">search inside code that you did not write</p>', g(3, w="उलझिए", fx="pop"), "padding:34px 34px")}
{card(1240, 730, 610, 280, '<h3 style="font-size:34px" class="okk">Do</h3><p style="font-size:30px;margin-top:14px;color:#eef3fb">tell the AI <b style="color:#ffd43b">what you saw</b>, one problem at a time</p>', g(3, w="वही बताइए", fx="pop"), "padding:34px 34px;box-shadow:inset 0 0 0 4px #58c17c")}</section>''')

# 9 ---- fix
fl = [("index.html", "the app, now with Backup", "नया इंडेक्स"), ("sw.js", "opens it without internet", "बिना इंटरनेट"), ("manifest.webmanifest", "name and full screen", "मेनिफ़ेस्ट"), ("icon.svg", "the icon, also only text", "और आइकन")]
S.append(f'''<section class="scene" data-scene="fix">{prog(4, (1, 2, 3))}{ch("PART 4", "Let the AI fix it")}
<div class="win pr" style="left:60px;top:250px;width:930px;height:385px"  {g(0, fx="pop")}><div class="bar"><i></i><i></i><i></i><span class="nm">second message, same chat (shortened)</span></div><div style="padding:16px 32px">{"".join(f'<div class="ln1" style="font-size:27px">{m}<b>{l}</b></div>' for l, m in (("1. Without internet the app does not open.", ""), ("2. On my home screen it has no icon of its own.", ""), ("3. I want a Backup button.", ""), ("I am only on a phone, so give me text files only.", f'<div class="mk" style="width:850px;height:42px" {g(0, w="ज़रूरी शर्त", fx="mark")}></div>'), ("Give me every file complete, with its name.", f'<div class="mk" style="width:850px;height:42px" {g(0, w="हर फ़ाइल", fx="mark")}></div>')))}</div></div>
<div class="gh" style="left:1030px;top:250px;width:820px;height:385px" {g(1, fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} you / <b>kharcha</b></div>{"".join(f'<div class="row" style="font-size:25px;padding:19px 24px" {g(1, w=w)}><span>📄 {a}</span><span style="font-size:22px">{b}</span></div>' for a, b, w in fl)}</div>
{editor(60, 670, 1290, 270, "icon.svg (shortened)", [("<svg viewBox=\"0 0 512 512\">", typed(2, w="टेक्स्ट", n=28)), ("  <rect width=\"512\" height=\"512\" fill=\"#0f1115\"/>", typed(2, w="गहरे", n=50)), ("  <text x=\"256\" y=\"366\" fill=\"#7ee0a1\">₹</text>", typed(2, w="हरा", n=48)), ("</svg>", typed(2, w="हरा", d=1, n=8))])}
<div style="position:absolute;left:1470px;top:670px;width:270px;height:270px;border-radius:62px;overflow:hidden;box-shadow:0 0 0 4px #ffffff33,0 30px 60px #0008;background:#0f1115" {g(2, w="गहरे", fx="pop")}><div style="position:absolute;inset:0" {g(2, w="हरा")}>{APPICON}</div></div>
{card(60, 965, 880, 80, '<p style="margin:0;font-size:28px;color:#eef3fb"><b style="color:#ffd43b">index.html</b>: open → ✏️ → replace all the code</p>', g(3, w="पेंसिल", fx="pop"), "padding:21px 30px")}{card(970, 965, 880, 80, '<p style="margin:0;font-size:28px;color:#eef3fb">other three: <b style="color:#ffd43b">Add file</b>, with exactly these names</p>', g(3, w="बाक़ी तीन", fx="pop"), "padding:21px 30px")}</section>''')

# 10 ---- install
menu = lambda rows: '<div style="position:absolute;right:14px;top:70px;width:300px;background:#f4f7fb;color:#13213a;border-radius:18px;padding:12px 0;font:600 23px Inter;box-shadow:0 20px 50px #000a">' + "".join(f'<div style="padding:13px 20px;{"background:#ffe58a;font-weight:800" if on else "color:#5b6a80"}" {a}>{t}</div>' for t, on, a in rows) + "</div>"
S.append(f'''<section class="scene" data-scene="install">{prog(4, (1, 2, 3))}{ch("ON YOUR PHONE", "The app gets its own icon")}
{phone(90, 240, 790, shot("v2_3") + f'<div {g(0, w="क्रोम", fx="pop")}>' + menu((("New tab", 0, ""), ("Bookmarks", 0, ""), ("Add to Home screen", 1, g(0, w="ऐड टू")), ("Desktop site", 0, ""))) + '</div>' + f'<div style="position:absolute;left:24px;right:24px;bottom:60px;background:#f4f7fb;color:#13213a;border-radius:20px;padding:24px;font:700 25px Inter" {g(0, w="इंस्टॉल", fx="pop")}>Kharcha<div style="margin-top:16px;background:#1a73e8;color:#fff;border-radius:999px;text-align:center;padding:12px">Install</div></div>', g(0, fx="pop"))}
{card(520, 250, 620, 210, f'<h3 style="font-size:32px">🤖 Android, Chrome</h3><p style="font-size:27px;color:#eef3fb;margin-top:10px">⋮ → Add to Home screen → Install</p><p style="font-size:23px;margin-top:8px" {g(0, w="कुछ फ़ोन")}>or: Install app / Install and create shortcut</p>', g(0, w="एंड्रॉयड", fx="pop"), "padding:26px 30px")}
{card(520, 480, 620, 170, f'<h3 style="font-size:32px">🍎 iPhone, Safari</h3><p style="font-size:27px;color:#eef3fb;margin-top:10px" {g(0, w="शेयर")}>Share → Add to Home Screen</p><p style="font-size:23px;margin-top:6px" {g(0, w="ओपन")}>keep “Open as Web App” on</p>', g(0, w="आईफ़ोन", fx="pop"), "padding:28px 30px")}
{card(520, 670, 620, 360, '<h3 style="font-size:34px">👆 Always open the icon</h3>' + f'<p style="font-size:27px;margin-top:18px;color:#eef3fb" {g(1, w="सफ़ारी की")}>iPhone: entries from Safari do not come along</p><p style="font-size:27px;margin-top:18px;color:#ffd43b" {g(1, w="एक एंट्री")}>Test: add an entry, internet off, open the icon</p>', g(1, until=2, fx="pop"), "padding:34px 30px")}
{card(520, 670, 620, 170, '<h3 style="font-size:32px">💾 Backup</h3>' + f'<p style="font-size:26px;color:#eef3fb;margin-top:10px" {g(2, w="फ़ोन के बाहर")}>one file: keep it outside the phone too</p>', g(2, fx="pop"), "padding:28px 30px")}
{card(520, 860, 620, 170, '<h3 style="font-size:32px">↩ Restore</h3><p style="font-size:26px;color:#eef3fb;margin-top:10px">brings everything back</p>', g(2, w="रीस्टोर", fx="pop"), "padding:28px 30px")}
{phone(1310, 240, 790, home(374, a=g(0, w="शॉर्टकट", fx="pop")) + f'<div class="pill" style="left:67px;top:22px;width:240px;font-size:23px;padding:8px 0" {g(1, w="फ़्लाइट", until=2, fx="pop")}>✈ Flight mode</div><div style="position:absolute;inset:0" {g(1, w="ऐप खुलेगा", fx="pop")}>{shot("v2_3")}</div><div style="position:absolute;left:3%;width:46%;top:81.5%;height:7%;border:6px solid #ffd43b;border-radius:16px" {g(2)}></div>', g(0, w="ऐड टू", fx="pop"))}
{tag(1350, 1035, "opens without internet ✓", g(1, w="वहीं मिलेगी", fx="pop"), "g", 25)}</section>''')

# 11 ---- old copy
pth2 = lambda *a: pth(*a).replace("pa1", "pa2")
S.append(f'''<section class="scene" data-scene="oldcopy">{prog(4, (1, 2, 3))}{ch("DON’T WORRY", "New code, but the old app opens?")}
{phone(110, 235, 790, shot("v2_3") + f'<div class="pill" style="left:47px;bottom:34px;width:280px;font-size:23px;padding:8px 0;background:#ff8f8f">without your change</div>', g(0, w="पुराना", fx="pop"))}
{bx(640, 290, 300, 210, "📦", "Saved copy", "in the phone", g(1, w="कॉपी", fx="pop"))}{bx(640, 700, 300, 210, "🐙", "New copy", "from GitHub", g(1, w="नई", fx="pop"), "y")}
<svg class="arr">{M.replace("pa1", "pa2")}{pth2("M632 395H505", 130, g(1, w="खोलता", fx="draw"))}{pth2("M790 692V512", 185, g(1, w="पीछे से", fx="draw"))}{pth2("M948 395C1130 395 1150 560 1290 600", 430, g(2, w="एक बार और", fx="draw"))}</svg>
{tag(505, 325, "opens first", g(1, w="खोलता", fx="pop"), "", 25)}{tag(815, 585, "replaced quietly", g(1, w="पीछे से", fx="pop"), "", 25)}
{phone(1330, 235, 790, shot("v2_3") + f'<div class="pill" style="left:47px;bottom:34px;width:280px;font-size:23px;padding:8px 0;background:#58c17c">with your change ✓</div>', g(2, w="एक बार और", fx="pop"))}
{card(985, 760, 310, 200, '<p style="margin:0;font-size:29px;color:#eef3fb;line-height:1.4">Wait, open, close,<br><b style="color:#ffd43b">open once more.</b></p>', g(2, w="कमिट", fx="pop"), "padding:44px 26px")}</section>''')

# 12 ---- cinematic: straight ahead, through one phone screen after the other
N = {"msg": 0, "code": -2100, "hub": -4200, "home": -6300, "data": -8400}
PW = 470
real = (PROJ / "first-version/index.html").read_text(encoding="utf-8").splitlines()
esc = lambda t: t.replace("&", "&amp;").replace("<", "&lt;")


def gate(k, inner, sides):
    body = phone(-PW // 2, -470, 940, inner, cls="gate")
    return f'<div class="stop" data-stop="{k}" style="position:absolute;left:0;top:0;transform-style:preserve-3d;transform:translate3d(0,0,{N[k]}px)">{body}{"".join(f"<div class=fly style=left:{x}px;top:{y}px;transform:translateZ({z}px)>{t}</div>".replace("style=", chr(115) + "tyle=" + chr(34)).replace(")>", ")" + chr(34) + ">", 1) for x, y, z, t in sides)}</div>'


chatg = '<div style="position:absolute;inset:0;background:#0d1a2e;padding:110px 26px"><div style="background:#ffd43b;color:#13213a;border-radius:24px 24px 6px 24px;padding:26px;font:700 34px/1.42 Inter" class="msgt"></div><div style="position:absolute;left:26px;right:26px;bottom:40px;height:76px;border-radius:999px;border:3px solid #4f8dff88;font:600 25px/70px Inter;padding-left:28px;color:#9fb3cf">Message the AI…</div></div>'
codeg = f'<div style="position:absolute;inset:0;background:#0a1222;overflow:hidden"><div class="roll" style="padding:30px 22px;font:500 17px/1.62 JB;color:#a5d6ff;white-space:pre">{"<br>".join(esc(x) or "&nbsp;" for x in real)}</div></div>'
hubg = ghp("kharcha", '<div style="font:600 25px/2.1 JB">📄 index.html<br>📄 sw.js<br>📄 manifest.webmanifest<br>📄 icon.svg</div><div class="livel" style="margin-top:34px;border:3px solid #58c17c;border-radius:16px;padding:24px 18px;background:#12301f"><b style="font:800 29px Inter;color:#58c17c">✓ Your site is live</b><div style="font:700 23px JB;margin-top:12px;color:#fff">you.github.io/kharcha/</div></div>')
datag = shot("v2_3")
S.append(f'''<section class="scene" data-scene="demo">{V2CSS}{prog(None, (1, 2, 3, 4))}{ch("THE JOURNEY", "From one message to your own app")}
<div class="cine" data-live="pcine"><div class="st3"><div class="w3">
{"".join(f'<div class="hoop" data-z="{z}" style="position:absolute;left:-820px;top:-560px;width:1640px;height:1120px;border-radius:90px;border:4px solid #4f8dff;transform:translateZ({z}px)"></div>' for z in range(600, -9000, -350))}
{gate("msg", chatg, ((-960, -250, -200, "💬 typed on a phone"), (330, 120, 60, "no laptop")))}
{gate("code", codeg, ((-960, -120, 0, "🤖 the AI writes"), (340, -260, 80, f"{LINES} lines"), (340, 190, -160, "HTML + JavaScript")))}
{gate("hub", hubg, ((-930, -200, 60, "🐙 GitHub"), (340, 60, 0, "🔗 one link")))}
{gate("home", home(444), ((-930, 100, 0, "its own icon"), (340, -220, 60, "📱 home screen")))}
{gate("data", datag, ((-1010, -260, 0, "🤖 AI: no expenses here ✗"), (330, -260, 0, "🐙 GitHub: no expenses here ✗"), (330, 210, 60, "🔒 only on this phone")))}
<div class="orb"></div>{'<div class="ghost"></div>' * 7}</div></div><div class="vig"></div>
<svg class="grain" width="2020" height="1180"><defs><pattern id="gr6" width="512" height="512" patternUnits="userSpaceOnUse">{grain}</pattern></defs><rect class="grr" width="2020" height="1180" fill="url(#gr6)"/></svg>
<div class="bars"><i class="bt" style="top:0"></i><i class="bb" style="bottom:0"></i></div><div class="capt"><b>01</b><span></span></div></div></section>''')

# 13 ---- Python checks the app
tc = [('def test_opens_without_internet(app):', typed(0, w="प्लेराइट", n=38)), ('    page.fill("#amount", "120")', typed(1, w="जोड़ती", n=32)), ('    page.tap("[data-cat=Food]")', typed(1, w="जोड़ती", d=.8, n=32)), ("    context.set_offline(True)", typed(1, w="इंटरनेट", n=30)), ("    page.reload()", typed(1, w="इंटरनेट", d=.8, n=18)), ('    assert month(page) == "₹120.00"', typed(1, w="बैकअप", n=36))]
S.append(f'''<section class="scene" data-scene="pytests">{prog(5, (1, 2, 3, 4))}{ch("PART 5 · BONUS", "Python checks the app for you")}
{editor(60, 250, 1010, 400, "test_app.py (simplified)", tc)}
{card(60, 680, 1010, 130, '<h3 style="font-size:32px">🎭 Playwright</h3><p style="margin-top:4px;font-size:27px">a free Python library that uses a browser like a person</p>', g(0, w="लाइब्रेरी", fx="pop"), P)}
{phone(1130, 235, 600, shot("v2_empty") + shot("v2_1", g(1, w="जोड़ती", d=1, dur=.1)) + f'<div class="pill" style="left:32px;top:14px;width:216px;font-size:20px;padding:7px 0" {g(1, w="इंटरनेट", fx="pop")}>✈ No internet</div>', g(0, w="फ़ोन जितनी", fx="pop"))}
{phone(1500, 265, 540, shot("v2_empty") + shot("v2_1", g(1, w="जोड़ती", d=1.3, dur=.1)) + shot("v2_empty", g(1, w="मिटाती", dur=.1)) + shot("v2_1", g(1, w="वापस", dur=.1)), g(0, w="फ़ोन जितनी", d=.4, fx="pop"))}
<div class="lbl" style="left:1130px;top:845px;width:290px;text-align:center;font-size:23px" {g(0, w="फ़ोन जितनी")}>Android size</div><div class="lbl" style="left:1500px;top:815px;width:270px;text-align:center;font-size:23px" {g(0, w="फ़ोन जितनी", d=.4)}>iPhone size</div>
{card(60, 840, 500, 180, '<b style="font:900 92px/1 Inter Display,Inter;color:#58c17c">20 / 20</b><p style="margin-top:8px;font-size:25px">10 checks on 2 screen sizes</p>', g(2, w="बीस की बीस", fx="pop"), "padding:24px 30px")}
<div class="gh" style="left:590px;top:840px;width:480px;height:180px" {g(2, w="गिटहब", fx="pop")}><div class="hd">{icon("githubactions", 30)} Actions</div><div class="row" style="font-family:Inter;font-size:25px" {g(2, w="कमिट")}><span><span style="color:#3fb950">✓</span> Test the app</span></div><div style="padding:12px 24px;font:500 21px Inter;color:#7d8590" {g(2, w="कमिट")}>after every commit</div></div>
{tag(1130, 960, "phone-size screens in Chrome, not a real phone", g(0, w="असली फ़ोन", fx="pop"), "", 25)}</section>''')

# 14 ---- limits
row = lambda i, e, t, b1, w1, b2, w2: f'<div class="card" style="left:110px;top:{255 + i * 262}px;width:1700px;height:236px;display:flex;gap:40px;align-items:center" {g(i, fx="pop")}><div style="font-size:92px">{e}</div><div style="flex:1"><h3 style="font-size:42px">{t}</h3><p style="font-size:31px;margin-top:12px" {g(i, w=w1)}>{b1}</p><p style="font-size:31px;margin-top:8px;color:#ffd43b" {g(i, w=w2)}>{b2}</p></div></div>'
S.append(f'''<section class="scene" data-scene="limits">{prog(None, (1, 2, 3, 4, 5))}{ch("GOOD TO KNOW", "Three honest points")}
{row(0, "🌐", "Your code is public", "Everybody can read a public repository", "पब्लिक", "Never write a password or private data in it", "पासवर्ड")}
{row(1, "📱", "Your entries are only on this phone", "Phone lost or browser data cleared: entries gone", "खो जाए", "Tap Backup now and then", "बैकअप")}
{row(2, "🤖", "AI can make mistakes", "Our tests passed, but your code will be different", "ग़लती", "Add up a few entries yourself and compare", "मिलाकर")}</section>''')

# 15 + 16 ---- challenge, outro
S.append(f'''<section class="scene" data-scene="challenge">{prog(None, (1, 2, 3, 4, 5))}{ch("YOUR TURN", "The challenge")}
{card(130, 280, 800, 330, '<span class="num">1</span><h3>A limit for the month</h3><p style="font-size:28px">the total turns red after ₹5,000</p><div style="margin-top:26px;height:30px;border-radius:15px;background:#0a1222"><div style="width:86%;height:30px;border-radius:15px;background:linear-gradient(90deg,#58c17c,#ffd43b 70%,#ef4444)"></div></div>', g(0, w="लिमिट", fx="pop"))}
{card(990, 280, 800, 330, '<span class="num">2</span><h3>A total for each category</h3><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:26px">' + "".join(f'<div style="border-radius:14px;background:{c};padding:20px 0;text-align:center;font:800 25px Inter;color:#fff">{t}</div>' for t, c in (("Food", "#b45309"), ("Travel", "#1d4ed8"), ("Bills", "#6d28d9"), ("Other", "#475569"))) + "</div>", g(0, w="कैटेगरी", fx="pop"))}
{card(130, 660, 1660, 150, '<p style="margin:0">Tell the AI in your own words</p><h3 style="font-size:32px">“Add a limit for the month. Show the total in red above it.”</h3>', g(0, w="फ़ीचर", fx="pop"), "padding:28px 34px")}
<div class="card" style="left:130px;top:850px;width:1660px;padding:24px 34px" {g(1, w="लिंक", fx="pop")}><p style="margin:0;font:600 26px Inter;color:#9fb3cf">💬 Comment</p><h3 style="font:600 32px JB;margin-top:10px">My app → https://&lt;you&gt;.github.io/kharcha/</h3></div></section>''')
S.append(f'''<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:290px;width:1660px;font-size:70px" {g(0)}>“Don’t wait until <span {g(0, w="इंतज़ार")}>you have everything.</span></div><div class="quote" style="left:130px;top:440px;width:1660px;color:#ffd43b;font-size:70px" {g(0, w="जो आपके")}>Start with what is in your hand.”</div>
{card(130, 770, 1000, 150, '<p style="margin:0">Ideas for later</p><h3>Spot UPI scams with Python</h3>', g(1, w="यूपीआई", fx="pop"), "padding:22px 30px")}<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div></section>''')

JS = """
(function(){
const cl=(x)=>Math.max(0,Math.min(1,x)),eo=(x)=>1-Math.pow(1-cl(x),3),io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},sm=(a,b,x)=>cl((x-a)/(b-a));
const back=(x)=>{x=cl(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const cam=(K,t)=>{let c=K[0][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];c={};for(const k in A)c[k]=A[k]+(B[k]-A[k])*u;}if(t>=K[K.length-1][0])c=K[K.length-1][1];return c;};
const place=(w,c,t)=>{const q=Math.sin(t*.8)*.8;w.style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+q*.3}deg) rotateY(${c.yaw+q}deg) rotateZ(${c.roll||0}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;};
const cap=(e,list,at,t,on)=>{let i=0;at.forEach((x,k)=>{if(t>=x)i=k});e.querySelector('b').textContent='0'+(i+1);e.querySelector('span').textContent=list[i];const q=t-at[i];e.style.opacity=on*cl(q/.35);e.style.transform=`translateX(${(1-eo(q/.5))*-30}px)`;};
const V=(d,yaw,pitch,roll,x,y,z)=>({x:x||0,y:y||0,z:z||0,d,yaw,pitch,roll:roll||0});
window.LIVE.phook=function(el,t,s){
 const st=s.steps,L=s.lens,f=st[0]+L[0]*.30,q=(x)=>el.querySelector(x),b=st[2]-.3;
 // low beside the laptop outline, it folds back and falls through the floor, the phone stands up; then around the phone and away
 place(q('.w3'),cam([[0,V(330,34,-9,-5,0,60)],[f,V(230,20,-7,-2,0,50)],[f+1.5,V(40,-10,-3,0)],[st[1],V(-60,-16,-3,1)],[st[1]+L[1]*.34,V(-190,-6,-2,0,0,-40)],[st[1]+L[1]*.62,V(-240,9,-2,0,0,-60)],[b,V(-150,17,-3,0)],[b+1.4,V(300,0,-5,0,0,40)],[s.dur+1,V(390,-4,-4,0,0,50)]],t),t);
 const g=sm(f,f+1.1,t),lp=q('.glap'),dk=q('.gdeck');
 lp.style.transform=`translate3d(0,${900*g*g}px,${-700*g}px) rotateX(${-70*io(g)}deg) rotateZ(${9*g}deg)`;lp.style.opacity=.95*(1-sm(.55,1,g));
 dk.style.transform=`translate3d(0,${500*g*g}px,0) rotateX(${78+18*g}deg)`;dk.style.opacity=.95*(1-sm(.35,.9,g));
 const u=back(sm(f+.75,f+1.75,t));q('.hero3').style.transform=`translate3d(0,${(1-u)*560}px,${(1-u)*60}px) rotateX(${(1-u)*82}deg)`;q('.hero3').style.opacity=sm(f+.7,f+.95,t);
 const W=el.querySelector('.hero3 .sc').clientWidth,H=el.querySelector('.hero3 .sc').clientHeight,ix=W*(.048+.238+.095),iy=W*(.52+.34+.095);
 const a=st[1]+L[1]*.22,bb=st[1]+L[1]*.66,sh=t<a?1:t<bb?1-io(sm(a,a+.5,t)):io(sm(bb,bb+.5,t)),z=q('.appz'),k=.19+.81*sh;
 z.style.transformOrigin='0 0';z.style.transform=`translate(${(ix-W*.095)*(1-sh)}px,${(iy-W*.095)*(1-sh)}px) scale(${k},${(W*.19/H)*(1-sh)+sh})`;z.style.opacity=sm(.02,.2,sh);z.style.borderRadius=(1-sh)*90+'px';
 const ic=q('.ico .me'),pu=Math.max(0,Math.sin(Math.PI*sm(a+.6,a+1.3,t)));ic.style.transform=`scale(${1+.18*pu})`;ic.style.boxShadow=`0 0 0 ${7*pu}px #ffd43b,0 8px 22px #0008`;
 const p=q('.air'),pp=back(sm(st[1]+L[1]*.5,st[1]+L[1]*.5+.4,t));p.style.opacity=sm(st[1]+L[1]*.5,st[1]+L[1]*.5+.15,t)*(1-sm(b,b+.4,t));p.style.transform=`scale(${.6+.4*pp})`;
 const r=q('.tapr'),ru=sm(bb-.3,bb+.2,t);r.style.left=ix+'px';r.style.top=iy+'px';r.style.opacity=ru>0&&ru<1?1-ru:0;r.style.transform=`scale(${.4+1.2*ru})`;
 [['.chat',-760,16,.04],['.hub',760,-16,.3]].forEach(([c,x,ry,w])=>{const e=q(c),m=back(sm(st[2]+L[2]*w,st[2]+L[2]*w+.9,t));e.style.opacity=sm(st[2]+L[2]*w,st[2]+L[2]*w+.3,t);e.style.transform=`translate3d(${x*m}px,${(1-m)*120}px,${-120}px) rotateY(${ry*m}deg) scale(${.5+.5*m})`;});
 q('.st3').style.filter=`blur(${(3*Math.max(0,1-Math.abs(t-b-.6)/.5)).toFixed(2)}px)`;
 cap(q('.hcap'),['No laptop','An app with its own icon','No internet, and it still opens','AI writes it, GitHub puts it online'],[.3,st[1],st[1]+L[1]*.5,b+.4],t,1-sm(st[2]+L[2]*.48,st[2]+L[2]*.53,t));
 el.querySelectorAll('.hchips .chip').forEach((c,i)=>{const at=st[2]+L[2]*[.56,.62,.7][i],q=back(sm(at,at+.4,t));c.style.opacity=sm(at,at+.2,t);c.style.transform=`translateY(${(1-q)*40}px)`;});
};
const MSG='Make a small expense app for my phone. Big total for this month on top. Save everything on my phone.';
window.LIVE.pcine=function(el,t,s){
 const N=""" + json.dumps(N) + """,O=['msg','code','hub','home','data'],st=s.steps,L=s.lens,on=sm(.05,.8,t);el.style.opacity=on;
 el.querySelectorAll('.bars i').forEach(b=>b.style.height=100*io(sm(.2,1.2,t))+'px');
 // straight ahead: each screen is a gate, and the camera flies through it into the next one
 const K=[[0,V(1150,-22,8,-3,0,0,0)],[st[0]+1.5,V(300,-7,2,0,0,0,0)]];
 for(let i=1;i<5;i++){const y=i%2?1:-1;K.push([st[i]-.45,V(170,-3*y,1,0,0,0,N[O[i-1]])]);K.push([st[i]+.95,V(330,8*y,2,0,0,0,N[O[i]])]);}
 K.push([st[4]+L[4]+.6,V(230,0,0,0,0,0,N.data)]);
 const c=cam(K,t),fr=c.z+c.d;place(el.querySelector('.w3'),c,t);
 el.querySelectorAll('.stop').forEach(n=>{const d=fr-N[n.dataset.stop];n.style.opacity=sm(-520,-120,d)*(1-.92*sm(900,2300,d));n.style.visibility=d<-520?'hidden':'visible';n.style.filter=`blur(${Math.min(7,Math.max(0,d-700)/220).toFixed(2)}px)`;});
 el.querySelectorAll('.hoop').forEach(n=>{const d=fr-n.dataset.z;n.style.visibility=d<-650||d>3600?'hidden':'visible';n.style.opacity=.5*sm(-650,-200,d)*(1-sm(1500,3600,d));});
 el.querySelector('.msgt').textContent=MSG.slice(0,Math.round(MSG.length*sm(st[0]+.5,st[0]+L[0]*.8,t)));
 el.querySelector('.roll').style.transform=`translateY(${-1500*sm(st[1]+.3,st[2]+.6,t)}px)`;
 const lv=el.querySelector('.livel'),lu=back(sm(st[2]+L[2]*.55,st[2]+L[2]*.55+.45,t));lv.style.opacity=sm(st[2]+L[2]*.55,st[2]+L[2]*.55+.2,t);lv.style.transform=`scale(${.8+.2*lu})`;
 const ic=el.querySelector('[data-stop=home] .ico'),iu=back(sm(st[3]+L[3]*.4,st[3]+L[3]*.4+.5,t));ic.style.opacity=sm(st[3]+L[3]*.4,st[3]+L[3]*.4+.2,t);ic.style.transformOrigin='38% 47%';ic.style.transform=`scale(${1.8-.8*iu})`;
 const F=el.querySelectorAll('[data-stop=data] .fly');[.15,.4,.72].forEach((w,i)=>{F[i].style.opacity=sm(st[4]+L[4]*w,st[4]+L[4]*w+.35,t);});
 const pos=(x)=>{for(let i=1;i<5;i++){const a=st[i]-.75,b=st[i]+.75;if(x>=a&&x<=b){const u=io(sm(a,b,x)),z0=N[O[i-1]],z1=N[O[i]];return [Math.sin(Math.PI*2*u)*150*(i%2?1:-1),-Math.sin(Math.PI*u)*120,z0+(z1-z0)*u+90];}}return null;};
 const put=(e,o,op)=>{const d=o?fr-o[2]:0;e.style.opacity=o&&d>-300?op:0;if(o)e.style.transform=`translate3d(${o[0]}px,${o[1]}px,${o[2]}px)`;};
 put(el.querySelector('.orb'),pos(t),1);el.querySelectorAll('.ghost').forEach((g,i)=>put(g,pos(t-(i+1)*.04),.6-i*.08));
 cap(el.querySelector('.capt'),['One message, typed on a phone','The AI turns it into code','GitHub turns the code into a link','The link becomes an app with its own icon','Your expenses never left this phone'],[.3,st[1],st[2],st[3],st[4]],t,on);
 const f=Math.floor(t*25);el.querySelector('.grr').setAttribute('transform',`translate(${-(f*137)%512} ${-(f*91)%512})`);
};})();
"""

for part in S:                                                             # every cue word must really be spoken in its line
    k = re.search(r'data-scene="(\w+)"', part)[1]
    for t in re.findall(r"<[^>]*data-s=[^>]*>", part):
        s, w = re.search(r'data-s="(\d+)"', t)[1], re.search(r'data-w="([^"]+)"', t)
        if k != "intro" and (int(s) >= len(SAY[k]) or (w and w[1] not in val(SAY[k][int(s)]))): raise SystemExit(f"{k} line {s}: '{w and w[1]}' is not spoken")
page = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}.ed .body,.term .body,.json,.card h3{{font-variant-ligatures:none;font-feature-settings:"calt" 0,"liga" 0}}</style></head><body><div class="bgfx"></div>
<div class="brand"><img src="../../assets/brand/logo_v2.png" style="height:56px">Python for <i>AI</i></div>
{"".join(S)}<script>{LIVEJS}{JS}</script></body></html>'''
(HERE / "templates" / "pfa_phone_app.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S))
