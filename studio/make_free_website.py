#!/usr/bin/env python3
"""Builds templates/pfa_free_website.html: three prompts, one check, GitHub Pages. World: a website that comes apart into its three layers at dusk, then a climb up a radio mast.
The radio website on the screen is the real one from projects/evening-website/site: its own HTML, CSS and dial.js run here inside a shadow root, and the dial is really turned."""
import base64
import html
import json
import math
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, ch, g, typed, icon = (NS[k] for k in ("CSS", "ch", "g", "typed", "icon"))
INTRO, V2CSS, LIVEJS, HOOK_CSS, grain = (NS[k] for k in ("INTRO", "V2CSS", "LIVEJS", "HOOK_CSS", "grain_dots"))
SPEC = json.loads((HERE / "specs/pfa_free_website.json").read_text(encoding="utf-8"))
SAY = {s["id"]: s["say"] for s in SPEC["scenes"]}
val = lambda x: x if isinstance(x, str) else next(iter(x.values()))
b64 = lambda p: base64.b64encode(Path(p).read_bytes()).decode()
PIC = {n: "data:image/jpeg;base64," + b64(HERE / f"assets/free_website/{n}.jpg") for n in ("first-try", "with-facts")}

# ---- the real website, prepared for a shadow root: the viewport units become units of its own box
SITE = HERE.parent / "projects/evening-website/site"
body = re.search(r"<body>(.*)</body>", (SITE / "index.html").read_text(encoding="utf-8"), re.S)[1].replace('<script src="dial.js"></script>', "")
css = re.sub(r"@font-face\{[^}]*\}", "", (SITE / "style.css").read_text(encoding="utf-8")).replace(":root{", ":host{").replace("Jost,", "Jost7,").replace("transition:filter .2s", "")
css = re.sub(r"([\d.]+)vw", r"\1cqw", css).replace("min-height:100vh", "min-height:100%")
css = re.sub(r"([\d.]+)vh", lambda m: f"{float(m[1]) * 8:g}px", css)
css = re.sub(r"(^|\})body\{", r"\1.page{", css, flags=re.M).replace(".tuned section", ".page.tuned section")
assert ".page{font" in css and "vw" not in css
dialjs = (SITE / "dial.js").read_text(encoding="utf-8")
RAD = f"""
const R7={json.dumps(dict(body=body, css=css, js=dialjs), ensure_ascii=False).replace("</", "<\\/")};
document.querySelectorAll('[data-rad]').forEach(h=>{{
 const k=h.dataset.rad,sh=h.attachShadow({{mode:'open'}});let b=R7.body;
 if(k==='eight')b=b.replace('Seven of them','<mark style="background:#ffcf6b;color:#17231f;border-radius:6px;padding:0 6px">Eight</mark> of them');
 if(k==='extra')b=b.replace('<section data-fm="103"','<section data-fm="100.5" data-name="Lamp"><h2>Night lamp</h2><p>A new section, and the dial has a new station.</p></section><section data-fm="103"');
 const plain='.page{{font:19px/1.35 Times New Roman,serif;background:#fff;color:#000;padding:20px;height:100%}}h1{{font-size:44px;margin:0 0 8px}}h2{{font-size:29px;margin:18px 0 6px}}p{{margin:0}}.dial{{display:none}}*{{box-sizing:border-box}}';
 sh.innerHTML='<style>:host{{display:block;overflow:hidden;container-type:inline-size}}'+(k==='html'?plain:R7.css)+'</style><div class="page">'+b+'</div>';
 if(k==='html')return;
 const page=sh.querySelector('.page'),doc={{querySelectorAll:q=>sh.querySelectorAll(q),getElementById:i=>sh.getElementById(i),createElement:t=>document.createElement(t),body:page}};
 if(k==='css')return;
 h.turn=new Function('document',R7.js+';return fm=>{{tune.value=fm;show();}}')(doc);
}});
"""
rad = lambda kind, w, h, k, extra="", fm=88: f'<div data-rad="{kind}" data-fm0="{fm}" style="width:{w}px;height:{h}px;transform:scale({k});transform-origin:0 0;{extra}"></div>'
turn = lambda *k: "data-live=\"cturn\" data-k='" + json.dumps(k) + "'"                  # (line, part of the line, station)
browser = lambda x, y, w, h, url, inner, a, extra="": f'<div class="br7" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" {a}><div class="bb7"><i></i><i></i><i></i><span>{url}</span></div><div class="bo7">{inner}</div></div>'

XCSS = f"""<style>
@font-face{{font-family:Jost7;src:url(data:font/woff2;base64,{b64(SITE / 'jost.woff2')}) format('woff2');font-weight:100 900}}
.br7{{position:absolute;border-radius:18px;overflow:hidden;background:#fff;box-shadow:0 30px 80px #0009,0 0 0 3px #35507e}}
.bb7{{height:50px;background:#1b2f52;display:flex;align-items:center;gap:9px;padding:0 18px;position:relative;z-index:2}}.bb7 i{{width:13px;height:13px;border-radius:50%;background:#ef6a5b}}.bb7 i:nth-child(2){{background:#f2c14e}}.bb7 i:nth-child(3){{background:#58c17c}}
.bb7 span{{margin-left:16px;flex:1;height:34px;border-radius:17px;background:#0f1f3a;color:#cfe0f5;font:600 20px/34px JB;padding:0 18px;white-space:nowrap;overflow:hidden}}
.bo7{{position:relative;overflow:hidden}}.bo7 img{{display:block;width:100%}}
.n7{{position:absolute;transform-style:preserve-3d;font-family:Inter}}
.sh7{{position:absolute;left:-640px;top:-400px;width:1280px;height:800px;border-radius:20px;overflow:hidden;box-shadow:0 0 0 5px #ffffff33,0 60px 140px #0007}}
.lb7{{position:absolute;left:-640px;top:-505px;font:900 60px 'Inter Display',Inter;letter-spacing:-2px;color:#fff;white-space:nowrap}}.lb7 small{{font:600 34px JB;letter-spacing:0;color:#ffd43b;margin-left:18px}}
.ph7{{position:absolute;border-radius:56px;background:#05080f;padding:14px;box-shadow:0 0 0 4px #46618f,0 40px 100px #000b}}.ph7>div{{border-radius:42px;overflow:hidden;width:100%;height:100%}}
.ring7{{position:absolute;border-radius:50%;left:-300px;top:-300px;width:600px;height:600px;box-shadow:inset 0 0 0 9px #ffd43b;opacity:0}}
.pn7{{position:absolute;left:-400px;top:-270px;width:800px;height:540px;border-radius:30px;background:linear-gradient(160deg,#17434a,#0c2b31);box-shadow:0 0 0 4px #7fd6c455,0 50px 120px #000a;color:#fff;padding:34px 44px;backface-visibility:hidden;overflow:hidden;font-family:Inter}}.pn7 h4{{font:800 50px 'Inter Display',Inter;letter-spacing:-1px;margin-bottom:22px;color:#ffd43b}}.pn7 p{{font:600 42px/1.6 Inter;color:#e7f5f0}}
.chat7{{padding:30px 38px;font:600 30px/1.45 Inter;color:#23272f}}
.fd7{{height:70px;border-radius:12px;background:#0f1f3a;box-shadow:inset 0 0 0 2px #35507e;color:#eef3fb;font:600 27px/70px JB;padding:0 22px;white-space:nowrap;overflow:hidden}}
.hcap,.capt{{background:#071527d9;border-radius:14px;padding:9px 20px 9px 12px;margin-left:-12px}}
</style>"""
S = []
card = lambda x, y, w, h, body, a, extra="": f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" {a}>{body}</div>'
tag = lambda x, y, t, a, cls="", size=27: f'<div class="tag {cls}" style="left:{x}px;top:{y}px;font-size:{size}px" {a}>{t}</div>'
two = lambda t, p, c="", q=28: f'<h3 style="font-size:38px;{c}">{t}</h3><p style="font-size:{q}px;margin-top:8px;color:#dbe6f5">{p}</p>'
win = lambda x, y, w, h, name, inner, a, extra="": f'<div class="win" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" {a}><div class="bar"><i></i><i></i><i></i><span class="nm">{name}</span></div>{inner}</div>'
chat = lambda x, y, w, h, inner, a, name="Chat with Claude (our drawing)": win(x, y, w, h, name, f'<div class="chat7">{inner}</div>', a, "background:#f7f5ef;color:#23272f")
term = lambda x, y, w, h, name, lines, a, size=27: f'<div class="win term" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {a}><div class="bar"><i></i><i></i><i></i><span class="nm">{name}</span></div><div class="body" style="font-size:{size}px;line-height:1.6">{"".join(lines)}</div></div>'
tl = lambda t, a, c="": f'<span class="cl {c}" {a}>{t}</span>'
PS = '<span class="ps">$</span> '


def code(x, y, w, h, name, lines, a, size=27):
    """HTML code; lines: (text, attrs, highlighted)"""
    col = lambda t: re.sub(r"(&quot;.*?&quot;)", r'<b style="color:#ffd43b;font-weight:600">\1</b>', re.sub(r"(&lt;/?\w+)", r'<b style="color:#7fb0ff;font-weight:600">\1</b>', html.escape(t)))
    rows = "".join(f'<div style="{"background:#ffd43b22;box-shadow:inset 6px 0 0 #ffd43b;" if hl else ""}padding:0 26px" {at}>{col(t) or "&nbsp;"}</div>' for t, at, hl in lines)
    return win(x, y, w, h, name, f'<div style="padding:22px 0;font:500 {size}px/1.62 JB;color:#dbe6f5;white-space:pre">{rows}</div>', a)


def prog(on=None, done=()):
    names = ["1 Claude", "2 Check", "3 GitHub", "4 Live"]
    return '<div class="prog">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


stars = "".join(f'<circle cx="{(i * 613) % 5000}" cy="{(i * 397) % 1300}" r="{1.6 + (i * 7 % 5) * .7:.1f}" fill="#fff" opacity="{.35 + (i * 11 % 6) / 10:.2f}"/>' for i in range(130))
hills = '<svg width="9000" height="900" viewBox="0 0 9000 900"><path d="M0 300Q900 40 1900 260T3900 200 5700 280 7400 160 9000 280V900H0z" fill="#12353c"/></svg>'

# 1 ---- cold open
S.append(f'''<section class="scene" data-scene="hook">{XCSS}{V2CSS}{HOOK_CSS}
<div class="hk" data-live="chook"><div class="dusk7" style="position:absolute;inset:0;background:linear-gradient(#2b2350,#8a3f63 45%,#f08a4b 78%,#ffd08a)"></div><div class="night7" style="position:absolute;inset:0;background:linear-gradient(#071527,#0d2f3d 60%,#1b5a5e)"></div>
<div class="hl7" style="position:absolute;left:-3000px;bottom:-330px">{hills}</div>
<div class="st3"><div class="w3"><div class="n7 str7" style="transform:translate3d(-3900px,-2100px,-1900px)"><svg width="7800" height="2100" viewBox="0 0 5000 1300">{stars}</svg></div>
<div class="n7 rg7" style="transform:translate3d(0,-60px,-300px) scale(2.6)">{'<div class="ring7"></div>' * 4}</div>
<div class="n7 ly7" data-i="0"><div class="sh7" style="background:#fff">{rad("html", 1280, 800, 1)}</div><div class="lb7">Structure<small>index.html</small></div></div>
<div class="n7 ly7" data-i="1"><div class="sh7">{rad("css", 1280, 800, 1)}</div><div class="lb7">Colours<small>style.css</small></div></div>
<div class="n7 ly7" data-i="2"><div class="sh7">{rad("full", 1280, 800, 1)}</div><div class="lb7">Movement<small>dial.js</small></div></div>
<div class="n7 hp7"><div class="ph7" style="left:0;top:0;width:418px;height:872px"><div>{rad("full", 390, 844, 1)}</div></div></div>
</div></div><div class="vig"></div><div class="hcap"><b>01</b><span></span></div>
<div class="hchips"><div class="chip y"><span class="ic">✎</span>Claude writes the code</div><div class="chip"><span class="ic">{icon("github", 34, "ffffff")}</span>GitHub Pages shows it</div><div class="chip y"><span class="ic">0</span>No server, no cost</div></div>
</div></section>''')
S.append(INTRO)

# 3 ---- plan
TARA = '<svg viewBox="0 0 200 200" style="width:210px;height:210px;flex:none"><circle cx="100" cy="100" r="98" fill="#ffcf6b"/><path d="M40 190c2-42 26-58 60-58s58 16 60 58z" fill="#0e6b5e"/><rect x="86" y="112" width="28" height="32" rx="12" fill="#c98d63"/><path d="M52 98c-8-46 14-72 48-72s56 26 48 72l6 34h-24V84H70v48H46z" fill="#2a1d18"/><ellipse cx="100" cy="88" rx="33" ry="38" fill="#dca377"/><path d="M66 82c4-26 22-32 38-32 20 0 28 14 30 32-24 0-36-8-44-18-4 10-12 16-24 18z" fill="#2a1d18"/><circle cx="87" cy="92" r="4" fill="#2a1d18"/><circle cx="113" cy="92" r="4" fill="#2a1d18"/><path d="M88 107q12 10 24 0" stroke="#7a3f2a" stroke-width="4" fill="none" stroke-linecap="round"/></svg>'
S.append(f'''<section class="scene" data-scene="plan">{prog()}{ch("WHAT WE BUILD", "One evening, one real website")}
{card(110, 250, 1700, 270, f'<div style="display:flex;gap:44px;align-items:center">{TARA}<div><h3 style="font-size:56px">Tara Sen</h3><p style="font-size:33px;margin-top:10px;color:#eef3fb"><span {g(0, w="रेडियो")}>📻 repairs old radios</span> <span {g(0, w="प्रोग्राम")}>&nbsp;&nbsp;💻 writes small programs</span></p><p style="font-size:28px;margin-top:14px;color:#ffd43b" {g(0, w="काल्पनिक")}>Tara is invented. The website is real.</p></div></div>', g(0, w="तारा", fx="pop"), "padding:28px 44px")}
{"".join(card(110 + i * 431, 560, 407, 220, f'<span class="num">{i + 1}</span><h3 style="font-size:40px">{t}</h3><p style="font-size:27px;margin-top:6px">{p}</p>', g(1, w=w, fx="pop"), "padding:28px 30px") for i, (t, p, w) in enumerate((("Claude", "writes the website", "क्लॉड"), ("Check", "a small Python program", "जाँच"), ("GitHub", "upload the files", "गिटहब"), ("Live", "your own address", "लाइव"))))}
{card(110, 820, 1090, 180, f'<div style="display:flex;align-items:center;gap:36px"><b style="font:900 88px/1 Inter Display,Inter;color:#58c17c;letter-spacing:-3px">Free</b><div style="font:600 31px/1.5 Inter;color:#eef3fb"><span {g(2, w="फ़्री चैट")}>Claude free chat <span style="color:#9fb3cf">(has a limit)</span></span><br><span {g(2, w="गिटहब पेजेस")}>GitHub Pages, for public repositories</span></div></div>', g(2, w="फ़्री चैट", fx="pop"), "padding:36px 44px")}
{card(1230, 820, 580, 180, two("🛒 Not for a shop", "GitHub does not allow it", "color:#ff8f8f"), g(2, w="दुकान", fx="pop"), "padding:40px 36px;box-shadow:inset 0 0 0 4px #ef444488")}</section>''')

# 4 ---- first try (real screenshot)
S.append(f'''<section class="scene" data-scene="first">{prog(1)}{ch("PROMPT 1", "The lazy prompt")}
{chat(70, 250, 800, 260, '<div style="background:#fff;border-radius:18px;padding:26px 30px;box-shadow:0 0 0 3px #d9a26b;font-size:36px;min-height:92px"><span ' + g(0, w="पोर्टफ़ोलियो", fx="pop") + ' style="display:inline-block">Make me a portfolio website.</span></div>', g(0, fx="pop"))}
{browser(1010, 240, 760, 790, "first-try/index.html", f'<img src="{PIC["first-try"]}">', g(1, w="बन गई", fx="pop"))}
<div style="position:absolute;left:1160px;top:374px;width:460px;height:72px;border:7px solid #ff5a5a;border-radius:16px" {g(1, w="योर नेम", fx="pop")}></div>{tag(900, 300, "Who is this?", g(1, w="योर नेम", fx="pop"), "r", 34)}
<div style="position:absolute;left:1052px;top:762px;width:234px;height:136px;border:7px solid #ff5a5a;border-radius:16px" {g(1, w="प्रोजेक्ट वन", fx="pop")}></div>{tag(1060, 912, "Which project?", g(1, w="प्रोजेक्ट वन", fx="pop"), "r", 34)}
{card(70, 550, 800, 180, two("A website for nobody", "[Your Name] · Project One · a purple gradient", "color:#ff8f8f", 30), g(1, w="किसकी", fx="pop"), "padding:42px 40px")}
{card(70, 770, 720, 180, two("Not Claude’s mistake", "We told it nothing.", "color:#ffd43b", 32), g(2, fx="pop"), "padding:40px 40px;box-shadow:inset 0 0 0 4px #ffd43b99")}</section>''')

# 5 ---- facts
pl = lambda t, l, w, extra="": f'<div style="margin-bottom:12px;{extra}" {g(l, w=w)}>{t}</div>'
S.append(f'''<section class="scene" data-scene="facts">{prog(1)}{ch("PROMPT 2", "First the facts, then the design")}
{chat(70, 250, 900, 640, pl("Write the page again, only with these facts.", 0, "पहले बातें") + pl("<b>Who:</b> Tara Sen. I repair old radios and write small programs. Second-year electronics student.", 0, "आप कौन") + pl("<b>What I made:</b> a Morse trainer, a rain log, a small game about a broken wire. <span style=color:#7a8090>(with details)</span>", 0, "क्या-क्या") + pl("<b>At the end:</b> write to me on GitHub.", 0, "अंत में") + pl("<b>Do not invent anything that I did not tell you.</b>", 1, "ख़ुद से", "background:#ffe58a;border-radius:14px;padding:18px 22px;margin:30px -14px 0;font-size:35px"), g(0, fx="pop")).replace("600 30px/1.45", "600 34px/1.5").replace("margin-bottom:12px", "margin-bottom:22px")}
{browser(1010, 250, 840, 620, "with-facts/index.html", f'<img src="{PIC["with-facts"]}" style="margin:-20px 0 0 -100px;width:1040px">', g(2, fx="pop"))}
{tag(1010, 895, "✓ every sentence is her own", g(2, w="उसकी अपनी", fx="pop"), "g", 34)}{tag(1010, 965, "plain for now", g(2, w="सादी", fx="pop"), "", 30)}
{card(1010, 250, 840, 290, '<p style="margin:0;font-size:30px">Three questions before every website</p><div style="font:700 38px/1.65 Inter;color:#eef3fb;margin-top:10px">' + f'<span {g(0, w="आप कौन")}>1 · Who are you?</span><br><span {g(0, w="क्या-क्या")}>2 · What did you make?</span><br><span {g(0, w="अंत में")}>3 · What should the reader do?</span></div>', g(0, w="आप कौन", fx="pop", until=2), "padding:26px 40px")}</section>''')

# 6 ---- look
sw = lambda x, c, t, w: f'<div style="position:absolute;left:{x}px;top:270px;width:300px;height:420px;border-radius:26px;background:{c};box-shadow:0 30px 70px #0008" {g(1, w=w, fx="pop", until=2)}><div style="position:absolute;left:24px;bottom:20px;font:800 34px/1.2 Inter;color:#fff;text-shadow:0 2px 8px #000a">{t}</div></div>'
S.append(f'''<section class="scene" data-scene="look">{prog(1)}{ch("PROMPT 3", "One real thing from your work")}
{card(70, 250, 640, 200, f'<p style="margin:0;font-size:28px">Do not write only this</p><h3 style="font-size:44px;margin-top:14px;color:#ff8f8f;text-decoration:line-through">“modern and beautiful”</h3>', g(0, w="मॉडर्न", fx="pop"), "padding:40px 38px;box-shadow:inset 0 0 0 4px #ef444488")}
{tag(100, 432, "often a plain, ordinary page", g(0, w="आम-सी", fx="pop"), "r", 28)}
{chat(70, 520, 640, 500, pl("Give it a look that fits my work: <b>an old radio</b>.", 1, "रेडियो") + pl("Green cabinet,", 1, "हरा") + pl("lit amber glass,", 1, "पीली") + pl("red needle.", 1, "लाल") + pl("The visitor turns the dial. Each station shows one project.", 2, "डायल"), g(1, w="अपने काम", fx="pop"))}
{sw(790, "linear-gradient(160deg,#1a5b52,#0a2b28)", "Cabinet", "हरा")}{sw(1130, "radial-gradient(circle at 50% 110%,#fff1c4,#ffcf6b 55%,#e6a23a)", "Glass", "पीली")}{sw(1470, "linear-gradient(90deg,#e6a23a 47%,#d8281c 47% 53%,#e6a23a 53%)", "Needle", "लाल")}
{browser(750, 250, 1100, 740, "site/index.html", rad("full", 1280, 803, .8594), g(2, fx="pop") + " " + turn([2, 0, 88], [2, .22, 88], [2, .42, 95.3], [2, .62, 95.3], [2, .78, 98], [2, 1, 98]), "background:#0e3b36")}
{tag(1420, 880, "noise between two stations", g(2, w="धुँधला", fx="pop", until=3), "", 30)}{tag(1420, 935, "✓ station found", g(2, w="सब साफ़", fx="pop"), "g", 32)}</section>''')

# 7 ---- files
fc = lambda y, n, t, w, c: card(70, y, 520, 150, f'<div style="display:flex;gap:26px;align-items:center"><span style="width:76px;height:92px;border-radius:12px;background:{c};flex:none"></span><div>{two(n, t, "font-family:JB;font-size:34px")}</div></div>', g(0, w=w, fx="pop"), "padding:28px 32px")
S.append(f'''<section class="scene" data-scene="files">{prog(1)}{ch("INSIDE", "Three files, and that is all")}
{fc(250, "index.html", "the words", "एच-टी-एम-एल", "#f08a4b")}{fc(420, "style.css", "the colours", "सी-एस-एस", "#58c17c")}{fc(590, "dial.js", "the movement", "जावास्क्रिप्ट", "#ffd43b")}{tag(70, 762, "📁 save all three in one folder", g(0, w="फ़ोल्डर", fx="pop"), "", 30)}
{code(630, 250, 1220, 270, "index.html (shorter)", [('<section data-fm="100.5" data-name="Lamp">', g(1, w="नया सेक्शन"), True), ("  <h2>Night lamp</h2>", g(1, w="नया सेक्शन"), True), ("  <p>A new section, and the dial has a new station.</p>", g(1, w="नया सेक्शन"), True)], g(1, fx="pop"), 28)}
{browser(630, 545, 1220, 275, "the dial finds the new station by itself", rad("extra", 1280, 803, .953, "margin-top:-222px"), g(1, w="डायल", fx="pop") + " " + turn([1, 0, 98], [1, .62, 98], [1, .85, 100.5]), "background:#0e3b36")}
{card(70, 850, 1780, 170, f'<div style="display:flex;align-items:center;gap:40px"><b style="font:900 92px/1 Inter Display,Inter;color:#58c17c;letter-spacing:-3px;white-space:nowrap">37 KB</b><div style="flex:1"><div style="width:14px;height:34px;background:#58c17c;border-radius:4px" ></div><div style="height:34px;margin-top:14px;background:#ef4444aa;border-radius:4px;transform-origin:0 50%" {g(2, w="फ़ोटो", fx="grow", dur=1.4)}></div></div><div style="font:600 28px/1.7 Inter;color:#eef3fb;width:460px;white-space:nowrap">the whole website<br><span {g(2, w="फ़ोटो")}>one phone photo, often 2 MB+</span></div></div>', g(2, fx="pop"), "padding:30px 44px")}</section>''')

# 8 ---- phone
S.append(f'''<section class="scene" data-scene="phone">{prog(1)}{ch("ON A PHONE", "Many people will open it there")}
<div {turn([0, 0, 88], [0, .2, 88], [0, .34, 93], [0, .5, 93], [0, .62, 103], [0, .8, 103], [0, .92, 108])}><div class="ph7" style="left:190px;top:236px;width:394px;height:800px;padding:13px" {g(0, w="फ़ोन", fx="pop")}><div>{rad("full", 390, 819, .944)}</div></div>
<div class="br7" style="left:660px;top:250px;width:560px;height:400px;background:#0e3b36" {g(0, w="फ़ोन", fx="pop")}><div class="bb7"><i></i><i></i><i></i><span>the same page</span></div><div class="bo7">{rad("full", 1280, 803, .4375)}</div></div></div>
{chat(1260, 250, 590, 400, pl("It must work on a phone that is 390 pixels wide,", 0, "छोटी स्क्रीन") + pl("with buttons big enough for a thumb,", 0, "अँगूठे") + pl("and with the keyboard.", 0, "अँगूठे"), g(0, w="प्रॉम्प्ट", fx="pop"))}
{card(660, 700, 1190, 300, '<p style="margin:0;font-size:29px">We measured it</p><div style="display:flex;gap:60px;margin-top:22px">' + "".join(f'<div {g(0, w=w)}><b style="font:900 76px/1 Inter Display,Inter;color:#58c17c;letter-spacing:-2px">{n}</b><p style="font-size:28px;margin-top:12px;color:#eef3fb">{t}</p></div>' for n, t, w in (("48 px", "every button is this high", "बटन"), ("0 px", "nothing sticks out at the side", "छोटी स्क्रीन"), ("5 of 5", "texts, even without JavaScript", "अँगूठे"))) + '</div>', g(0, w="साफ़ लिखिए", fx="pop"), "padding:36px 44px")}</section>''')

# 9 ---- check
chk = lambda i, t, l, w: f'<div class="x g" style="left:{1180 + 0 * i}px;top:{300 + i * 78}px;font-size:32px" {g(l, w=w, fx="pop")}><span class="c">✓</span>{t}</div>'
S.append(f'''<section class="scene" data-scene="check">{prog(2, (1,))}{ch("STEP 2", "A small Python program looks first")}
{term(70, 250, 1040, 235, "Your folder", [tl(PS + "python check_site.py site", typed(0, w="पाइथन", n=26)), tl("Ready to publish: 37 KB.", typed(0, w="फ़ोल्डर", n=24), "ok")], g(0, fx="pop"), 31)}
{term(70, 515, 1040, 255, "The first website", [tl(PS + "python check_site.py first-try", typed(1, d=.1, n=31)), tl("STOP index.html: “YourName” is still there", typed(1, w="रुको", n=42), "red"), tl("1 thing(s) to fix before you publish.", typed(1, w="योर नेम", n=38), "red")], g(1, fx="pop"), 31)}
{card(1140, 250, 710, 520, "", g(0, w="पूरे फ़ोल्डर", fx="pop"))}{chk(0, "index.html is there", 0, "फ़ोल्डर")}{chk(1, "no file is missing", 0, "फ़ोल्डर")}{chk(2, "big and small letters", 0, "देखता")}{chk(3, "no “Your Name” left", 1, "योर नेम")}{chk(4, "no phone number, no birth date", 2, "फ़ोन नंबर")}{chk(5, "no secret key", 2, "जन्मतिथि")}
{card(70, 805, 1780, 210, '<div style="display:flex;gap:40px;align-items:center"><span style="font-size:96px">🌍</span><div>' + two("The whole world can read it", "No phone number, no address, no date of birth. The repository is public too.", "font-size:48px;color:#ffd43b", 33) + '</div></div>', g(2, w="पूरी दुनिया", fx="pop"), "padding:44px 44px;box-shadow:inset 0 0 0 4px #ffd43b99")}</section>''')

# 10 ---- mistake
FACE = '<div style="height:210px;border-radius:16px;background:linear-gradient(#a9dcf0,#e8f6ff);overflow:hidden;position:relative"><div style="position:absolute;left:0;right:0;bottom:0;height:80px;background:#4fa06a"></div><div style="position:absolute;left:50%;top:14px;margin-left:-98px;transform:scale(.93)">' + TARA + '</div></div>'
gone = '<div style="height:210px;border-radius:16px;background:#e9edf4;box-shadow:inset 0 0 0 3px #b9c4d6;display:flex;align-items:center;justify-content:center;font:800 44px Inter;color:#c23a3a">🖼️ ✗ &nbsp;404</div>'
S.append(f'''<section class="scene" data-scene="mistake">{prog(2, (1,))}{ch("COMMON MISTAKE", "Fine on your laptop, broken online")}
{card(70, 250, 870, 150, f'<p style="margin:0;font-size:26px">In the code</p><div style="font:700 38px JB;margin-top:10px;color:#eef3fb">&lt;img src="<span style="color:#ffd43b">photo.jpg</span>"&gt;</div>', g(0, w="कोड में", fx="pop"), "padding:30px 40px")}{card(980, 250, 870, 150, f'<p style="margin:0;font-size:26px">The real file</p><div style="font:700 38px JB;margin-top:10px;color:#ff8f8f">📄 Photo.JPG</div>', g(0, w="असली फ़ाइल", fx="pop"), "padding:30px 40px")}
{browser(70, 430, 870, 350, "Windows laptop", f'<div style="padding:26px 34px;background:#fff;height:300px">{FACE}</div>', g(1, w="विंडोज़", fx="pop"))}{tag(100, 730, "✓ the photo is there", g(1, w="दिखती", fx="pop"), "g", 32)}
{browser(980, 430, 870, 350, "GitHub (our drawing)", f'<div style="padding:26px 34px;background:#fff;height:300px">{gone}</div>', g(1, w="गिटहब", fx="pop"))}{tag(1010, 730, "✗ p and P are not the same", g(1, w="अलग", fx="pop"), "r", 32)}
{term(70, 815, 1140, 205, "check_site.py", [tl("STOP index.html: photo.jpg is missing.", typed(2, d=.2, n=38), "red"), tl("Did you mean Photo.JPG? Big and small letters count", typed(2, w="पकड़", n=52), "red")], g(2, fx="pop"), 31)}
{card(1250, 815, 600, 205, two("index.html", "always this name, all small", "font-family:JB;font-size:44px;color:#ffd43b", 30), g(2, w="इंडेक्स", fx="pop"), "padding:52px 40px;box-shadow:inset 0 0 0 4px #ffd43b99")}</section>''')

# 11 ---- upload
S.append(f'''<section class="scene" data-scene="upload">{prog(3, (1, 2))}{ch("STEP 3", "Upload to GitHub")}
<div class="gh" style="left:70px;top:250px;width:860px;height:560px" {g(0, w="अकाउंट", fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} Create a new repository (our drawing)</div><div style="padding:30px 36px"><p style="font:600 25px Inter;color:#9da7b3">Repository name</p><div class="fd7" style="margin-top:12px;height:84px;line-height:84px;font-size:33px;color:#ffd43b" {g(0, w="यूज़रनेम", fx="grow", dur=1.4)}>tara-radio.github.io</div>
<div style="display:flex;align-items:center;gap:20px;margin-top:36px;font:700 34px Inter" {g(0, w="पब्लिक")}><span style="width:34px;height:34px;border-radius:50%;border:10px solid #2f81f7"></span>Public</div><p style="font:500 26px Inter;color:#9da7b3;margin:8px 0 0 54px" {g(0, w="पब्लिक")}>everybody can read all the files</p><div class="btn" style="margin-top:34px;font-size:27px;padding:16px 28px" {g(0, w="छोटे", fx="pop")}>Create repository</div></div></div>
{card(70, 840, 860, 175, f'<div style="font:700 36px JB;color:#ffd43b">your-username<span style="color:#eef3fb">.github.io</span></div><p style="font-size:29px;margin-top:12px;color:#dbe6f5">your own username, all small letters</p>', g(0, w="छोटे", fx="pop"), "padding:40px 40px")}
<div class="gh" style="left:980px;top:250px;width:870px;height:560px" {g(1, fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} Add file → Upload files</div><div style="margin:28px 36px;height:308px;border-radius:16px;border:4px dashed #3d5f9f;padding:18px 28px">{"".join(f'<div style="font:600 29px/1.86 JB;color:#e6edf3" {g(1, w=w, fx="pop")}>📄 {n}</div>' for n, w in (("index.html", "अंदर"), ("style.css", "अंदर"), ("dial.js", "फ़ाइलें डालिए"), ("jost.woff2", "फ़ाइलें डालिए"), ("icon.svg", "फ़ाइलें डालिए")))}</div><div class="btn" style="margin-left:36px;font-size:27px;padding:16px 28px" {g(1, w="कमिट", fx="pop")}>Commit changes</div></div>
{card(980, 840, 870, 175, f'<div style="display:flex;gap:50px;font:800 38px/1.2 Inter;padding-top:6px"><span style="color:#58c17c">✓ the files<br><span style="font:600 27px Inter;color:#dbe6f5">inside the folder</span></span><span style="color:#ff8f8f" {g(1, w="पूरा फ़ोल्डर")}>✗ the folder “site”<br><span style="font:600 27px Inter;color:#dbe6f5">then the start page is not found</span></span></div>', g(1, w="अंदर", fx="pop"), "padding:38px 40px")}</section>''')

# 12 ---- live
row = lambda n, v, w: f'<div style="display:flex;align-items:center;gap:26px;margin-top:20px" {g(0, w=w, fx="pop")}><span style="width:190px;font:600 28px Inter;color:#9da7b3">{n}</span><span style="flex:1;height:78px;border-radius:12px;background:#21262d;box-shadow:inset 0 0 0 2px #3d444d;font:700 30px/78px Inter;padding:0 26px;color:#e6edf3">{v} <span style="float:right;color:#9da7b3">▾</span></span></div>'
S.append(f'''<section class="scene" data-scene="live">{prog(4, (1, 2, 3))}{ch("STEP 4", "Settings, Pages, Save")}
<div class="gh" style="left:70px;top:250px;width:800px;height:560px" {g(0, fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} Settings → Pages (our drawing)</div><div style="padding:14px 36px">{row("Source", "Deploy from a branch", "डिप्लॉय")}{row("Branch", "main", "मेन")}{row("Folder", "/ (root)", "मेन")}<div class="btn" style="margin-top:32px;font-size:29px;padding:16px 40px" {g(0, w="सेव", fx="pop")}>Save</div></div></div>
{card(70, 840, 800, 175, two("⏳ Up to 10 minutes", "for the first time and for every change", "font-size:42px;color:#ffd43b", 30), g(1, w="दस मिनट", fx="pop"), "padding:38px 40px")}
{browser(920, 250, 930, 632, "https://your-username.github.io", rad("full", 1280, 803, .7266), g(1, w="पता", fx="pop") + " " + turn([1, 0, 88], [1, .72, 88], [1, 1, 93]), "background:#0e3b36")}
{tag(920, 915, "● LIVE", g(1, w="लाइव", fx="pop"), "g", 52)}{tag(1140, 926, "https is included", g(1, w="लाइव", fx="pop"), "", 34)}</section>''')

# 13 ---- change
S.append(f'''<section class="scene" data-scene="change">{prog(4, (1, 2, 3))}{ch("ANY TIME", "Change one word")}
{code(70, 250, 900, 330, "index.html on GitHub &nbsp;✏️", [("<h2>This is Tara</h2>", "", False), ("<p>Second-year electronics student.", "", False), ("My grandfather left me a box of", "", False), ("eleven broken radios.", "", False)], g(0, w="इंडेक्स", fx="pop"), 29)}
<div style="position:absolute;left:96px;top:512px;font:600 31px JB;color:#ff8f8f" {g(0, w="इंडेक्स")}>- <s>Seven</s> of them play again.</div>
<div class="tag g" style="left:70px;top:610px;font:700 36px JB;padding:16px 26px" {g(0, w="आठ", fx="pop")}>+ Eight of them play again.</div>
<div class="gh" style="left:70px;top:730px;width:900px;height:285px" {g(1, w="हिसाब", fx="pop")}><div class="hd">Commits: every change is kept</div>{"".join(f'<div class="row" style="font-size:28px;padding:18px 28px"><span>{a}</span><span style="color:#9da7b3">{b}</span></div>' for a, b in (("Radio number eight plays", "today"), ("New look: old radio", "yesterday"), ("First version", "yesterday")))}</div>
{browser(1010, 250, 840, 574, "https://your-username.github.io", '<div style="position:relative">' + rad("full", 1280, 803, .65625) + f'<div style="position:absolute;inset:0" {g(1, w="बदल")}>' + rad("eight", 1280, 803, .65625) + "</div></div>", g(0, fx="pop"), "background:#0e3b36")}
{tag(1010, 860, "a few minutes later, by itself", g(1, w="अपने-आप", fx="pop"), "g", 34)}{tag(1010, 935, "↩ going back is easy", g(1, w="लौटना", fx="pop"), "", 34)}</section>''')

# 14 ---- cinematic: a climb up a radio mast
H = 6000
lat = "".join(f'<path d="M20 {y}L180 {y + 200}M180 {y}L20 {y + 200}M20 {y}H180"/>' for y in range(0, H, 200))
face = lambda r: f'<div style="position:absolute;transform:rotateY({r}deg) translateZ(100px)"><svg viewBox="0 0 200 {H}" style="position:absolute;left:-100px;top:{-H}px;width:200px;height:{H}px" fill="none" stroke="{"#ff8a5c" if r % 180 == 0 else "#c95b3a"}" stroke-width="13"><path d="M20 0V{H}M180 0V{H}" stroke-width="20"/>{lat}</svg></div>'
pn = lambda i, t, body: f'<div class="n7 pp7" data-i="{i}"><div class="pn7">{f"<h4>{t}</h4>" if t else ""}{body}</div></div>'
S.append(f'''<section class="scene" data-scene="demo">{V2CSS}{prog(None, (1, 2, 3, 4))}{ch("THE WHOLE EVENING", "From a fact to the whole world")}
<div class="cine" data-live="ccine"><div style="position:absolute;inset:0;background:linear-gradient(#071527,#0d2f3d 55%,#2b6a66)"></div><div class="duskc" style="position:absolute;inset:0;background:linear-gradient(#2b2350,#8a3f63 45%,#f08a4b 80%,#ffd08a)"></div><svg class="sky7" viewBox="0 0 5000 1300" style="position:absolute;left:-600px;top:-300px;width:5000px;height:1300px">{stars}</svg>
<div class="st3"><div class="w3">
<div class="n7" style="transform:translateY(60px) rotateX(90deg)"><div style="position:absolute;left:-4000px;top:-4000px;width:8000px;height:8000px;border-radius:50%;background:radial-gradient(#2a6a5e,#12353c 45%,#0b222c 70%)"></div></div>
{"".join(f'<div class="n7" style="transform:rotateY({a}deg) translate3d(-60px,{60 - h}px,-{r}px)"><div style="width:{w}px;height:{h}px;background:#0d2a33"></div>' + "".join(f'<i style="position:absolute;left:{20 + (k * 47) % max(30, w - 50)}px;top:{26 + (k * 61) % max(40, h - 60)}px;width:20px;height:26px;background:#ffcf6b"></i>' for k in range(4)) + '</div>' for a, r, w, h in [(i * 24, 1500 + (i * 397) % 900, 160 + (i * 71) % 140, 150 + (i * 113) % 240) for i in range(15)])}
{"".join(face(r) for r in (0, 90, 180, 270))}
</div></div><div class="st3"><div class="w3 w3b">
{pn(0, "Your true facts", '<p>📻 repairs old radios</p><p>💻 Morse, rain log, a game</p><p>🎓 second-year student</p><p style="color:#ffd43b;margin-top:18px">Nothing invented.</p>')}
{pn(1, "", f'<div style="position:absolute;inset:0">{rad("full", 1280, 864, .625)}</div>')}
{pn(2, "Three files", "".join(f'<div class="fl7" style="display:flex;align-items:center;gap:26px;height:104px;border-radius:18px;background:#0a2329;margin-bottom:16px;padding:0 30px;font:700 40px JB"><span style="width:44px;height:56px;border-radius:8px;background:{c}"></span>{n}</div>' for n, c in (("index.html", "#f08a4b"), ("style.css", "#58c17c"), ("dial.js", "#ffd43b"))))}
{pn(3, "Python looks first", '<div style="font:600 40px/1.9 JB;background:#06141a;border-radius:18px;padding:26px 30px"><div>$ python check_site.py site</div><div class="ok7" style="color:#58e08a">Ready to publish: 37 KB.</div></div><p style="margin-top:24px">Files, letters, private details</p>')}
{pn(4, "GitHub Pages", f'<div style="display:flex;gap:34px;align-items:center;margin-top:20px"><span style="width:150px;height:150px;flex:none">{icon("github", 150, "ffffff")}</span><p style="font-size:42px">public repository<br>Settings → Pages<br><span style="color:#58e08a">● live</span></p></div><div class="fd7" style="margin-top:34px;height:84px;line-height:84px;font-size:34px">https://you.github.io</div>')}
</div></div><div class="st3"><div class="w3">
<div class="n7 top7" style="transform-style:flat;left:-900px;top:-1340px;width:1800px;height:1800px;transform-origin:900px 1340px"><div><div style="position:absolute;left:888px;top:920px;width:24px;height:420px;background:#ff8a5c"></div><div style="position:absolute;left:900px;top:900px">{'<div class="ring7"></div>' * 4}</div><div class="bc7" style="position:absolute;left:854px;top:854px;width:92px;height:92px;border-radius:50%;background:radial-gradient(circle,#fff,#ffd43b 45%,#ff5a3c);box-shadow:0 0 140px 50px #ffb03c"></div></div></div>
</div></div><div class="you7" style="position:absolute;left:150px;top:430px;font:900 120px/1.05 'Inter Display',Inter;letter-spacing:-4px;color:#fff;z-index:31;opacity:0">You<br>are live.</div><div class="vig"></div>
<svg class="grain" width="2020" height="1180"><defs><pattern id="gr9" width="512" height="512" patternUnits="userSpaceOnUse">{grain}</pattern></defs><rect class="grr" width="2020" height="1180" fill="url(#gr9)"/></svg>
<div class="bars"><i class="bt" style="top:0"></i><i class="bb" style="bottom:0"></i></div><div class="capt"><b>01</b><span></span></div></div></section>''')

# 15 ---- repo
S.append(f'''<section class="scene" data-scene="repo">{prog(None, (1, 2, 3, 4))}{ch("THE CODE", "Free on GitHub")}
<div class="gh" style="left:70px;top:250px;width:860px;height:440px" {g(0, fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} projects / <b>evening-website</b></div>{"".join(f'<div class="row" style="font-size:27px;padding:17px 28px" {g(0, w=w) if w else ""}><span>📄 {a}</span><span>{b}</span></div>' for a, b, w in (("site/", "the radio website", None), ("PROMPTS.md", "the three prompts", "प्रॉम्प्ट"), ("check_site.py", "the check", None), ("first-try/ · with-facts/", "prompts 1 and 2", None), ("README.md", "every step again", None)))}</div>
{browser(970, 250, 880, 440, "take it, make it yours", rad("full", 1280, 803, .6875), g(0, w="रेडियो वाली", fx="pop") + " " + turn([0, 0, 88], [0, .6, 88], [0, .8, 103], [0, 1, 103]), "background:#0e3b36")}
{term(70, 725, 1180, 290, "In the project folder", [tl(PS + "python check_site.py site", typed(1, w="स्क्रीन", n=26)), tl("Ready to publish: 37 KB.", typed(1, w="चला", n=24), "ok")], g(1, fx="pop"), 38)}
{card(1290, 725, 560, 290, f'<b style="font:900 110px/1 Inter Display,Inter;color:#58c17c;letter-spacing:-4px">37</b><p style="font-size:32px;margin-top:14px;color:#eef3fb">tests passed<br>on Windows and Linux</p>', g(0, w="सैंतीस", fx="pop"), "padding:44px 44px")}</section>''')

# 16 + 17 ---- challenge, outro
idea = lambda x, e, t, p, w, bg: card(x, 260, 540, 440, f'<div style="height:190px;border-radius:20px;background:{bg};display:flex;align-items:center;justify-content:center;font-size:110px">{e}</div><h3 style="font-size:42px;margin-top:26px">{t}</h3><p style="font-size:29px;margin-top:8px">{p}</p>', g(0, w=w, fx="pop"), "padding:30px 34px")
S.append(f'''<section class="scene" data-scene="challenge">{prog(None, (1, 2, 3, 4))}{ch("YOUR TURN", "Which thing is yours?")}
{tag(1290, 190, "one thing you love", g(0, w="शौक़", fx="pop"), "", 34)}
{idea(110, "📷", "A camera", "turn the lens, see the photos", "कैमरा", "linear-gradient(160deg,#4b5568,#1a202c)")}{idea(690, "📚", "A book", "turn the page, next project", "किताब", "linear-gradient(160deg,#a8553a,#5a2418)")}{idea(1270, "🌶️", "A spice box", "seven bowls, seven stories", "मसालेदानी", "radial-gradient(#f2c14e,#b5531c)")}
<div class="card" style="left:110px;top:750px;width:1700px;padding:46px 50px" {g(1, fx="pop")}><p style="margin:0;font:600 28px Inter;color:#9fb3cf">💬 Comment when it is live</p><h3 style="font:600 42px JB;margin-top:16px">https://&lt;your-username&gt;.github.io</h3></div></section>''')
S.append(f'''<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:280px;width:1660px;font-size:68px" {g(0, w="परफ़ेक्ट")}>“Do not wait until it is perfect.</div><div class="quote" style="left:130px;top:400px;width:1660px;color:#ffd43b;font-size:68px" {g(0, w="छोटी वेबसाइट")}>Put a small website online today, <span {g(0, w="हर हफ़्ते")}>and make it a little better every week.”</span></div>
{card(130, 770, 1000, 150, '<p style="margin:0">Ideas for later</p><h3>A research agent</h3>', g(1, w="रिसर्च", fx="pop"), "padding:22px 30px")}<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div></section>''')

JS = RAD + """
(function(){
const cl=(x)=>Math.max(0,Math.min(1,x)),eo=(x)=>1-Math.pow(1-cl(x),3),io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},sm=(a,b,x)=>cl((x-a)/(b-a));
const back=(x)=>{x=cl(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const cam=(K,t)=>{let c=K[0][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];c={};for(const k in A)c[k]=A[k]+(B[k]-A[k])*u;}if(t>=K[K.length-1][0])c=K[K.length-1][1];return c;};
const place=(w,c,t)=>{const q=Math.sin(t*.7)*.5;w.style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+q*.3}deg) rotateY(${c.yaw+q}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;};
const cap=(e,list,at,t,on)=>{let i=0;at.forEach((x,k)=>{if(t>=x)i=k});e.querySelector('b').textContent='0'+(i+1);e.querySelector('span').textContent=list[i];const q=t-at[i];e.style.opacity=on*cl(q/.35);e.style.transform=`translateX(${(1-eo(q/.5))*-30}px)`;};
const V=(x,y,z,d,yaw,pitch)=>({x,y,z,d,yaw,pitch});
const path=(K,t)=>cam(K.map(k=>[k[0],{f:k[1]}]),t).f;
const rings=(el,t,on)=>el.querySelectorAll('.ring7').forEach((w,i)=>{const u=((t*.33+i*.25)%1+1)%1;w.style.opacity=on*Math.sin(u*Math.PI)*.75;w.style.transform=`scale(${.2+u*2.6})`;});
window.LIVE.cturn=function(el,t,s){const K=JSON.parse(el.dataset.k).map(k=>[s.steps[k[0]]+s.lens[k[0]]*k[1],k[2]]);const f=Math.round(path(K,t)*10)/10;el.querySelectorAll('[data-rad]').forEach(r=>r.turn&&r.turn(f));};
window.LIVE.chook=function(el,t,s){
 const st=s.steps,L=s.lens,q=(x)=>el.querySelector(x),a=st[1],e=st[2];
 q('.night7').style.opacity=.12+.88*sm(1,a+L[1]*.8,t);q('.str7').style.opacity=sm(a,a+L[1]*.8,t);
 const f=path([[0,88],[.5,88],[1.3,93],[1.9,93],[2.7,98],[a+.6,98],[e+.6,98],[e+2,103],[e+3.4,103],[e+4.4,108],[s.dur,108]],t);
 el.querySelectorAll('[data-rad]').forEach(r=>r.turn&&r.turn(Math.round(f*10)/10));
 // the website comes apart, the camera walks round it, and the three layers slam together again
 const out=io(sm(a-.3,a+1.1,t)),inn=io(sm(a+L[1]*.66,a+L[1]*.66+.55,t)),k=out*(1-inn),hit=a+L[1]*.66+.5,sh=t>hit?Math.sin((t-hit)*46)*Math.exp(-(t-hit)*7)*15:0;
 const w=[.14,.24,.33].map(x=>a+L[1]*x);
 el.querySelectorAll('.ly7').forEach((d,i)=>{const z=(i-2)*620*k,now=t>=w[i]&&(i===2?t<w[2]+1.4:t<w[i+1])?1:0;d.style.transform=`translate3d(${(i-1)*640*k+sh}px,${-(1-i)*40*k}px,${z-.8*(2-i)}px)`;d.querySelector('.sh7').style.boxShadow=now&&k>.5?'0 0 0 12px #ffd43b,0 0 120px 20px #ffd43b66':'0 0 0 5px #ffffff33,0 60px 140px #0007';d.querySelector('.lb7').style.opacity=k*sm(w[i]-.1,w[i]+.2,t);});
 const p=back(sm(e+.2,e+1.1,t));const h=q('.hp7');h.style.opacity=sm(e+.2,e+.5,t);h.style.transform=`translate3d(${560+(1-p)*900}px,-370px,330px) rotateY(${-14-(1-p)*40}deg)`;
 rings(el,t,sm(e+.3,e+1,t));q('.hl7').style.transform=`translateX(${Math.sin(t*.16)*420}px)`;
 place(q('.w3'),cam([[0,V(-190,-150,0,-560,-16,5)],[1.7,V(30,-60,0,-230,12,3)],[a-.4,V(0,0,0,130,0,0)],[a+1.1,V(-40,-60,-620,900,34,-6)],[a+L[1]*.34,V(0,-60,-620,820,26,-5)],[a+L[1]*.62,V(60,-60,-560,860,12,-4)],[a+L[1]*.8,V(0,0,0,240,0,0)],[e+.1,V(0,0,0,300,3,-1)],[e+2,V(170,30,0,720,11,-4)],[s.dur+1,V(170,30,0,620,-7,-3)]],t),t);
 cap(q('.hcap'),['A website, made this evening','Three layers','One website','On GitHub Pages'],[a-1.3,a+.3,hit,e+.2],t,1-sm(e+L[2]*.25,e+L[2]*.33,t));
 el.querySelectorAll('.hchips .chip').forEach((c,i)=>{const at=e+L[2]*[.34,.46,.68][i],v=back(sm(at,at+.4,t));c.style.opacity=sm(at,at+.2,t);c.style.transform=`translateY(${(1-v)*40}px)`;});
};
window.LIVE.ccine=function(el,t,s){
 const st=s.steps,L=s.lens,on=sm(.05,.8,t),q=(x)=>el.querySelector(x),H=6000,Y=[-700,-1900,-3000,-4100,-5100],A=[0,75,150,235,310],rad=Math.PI/180,R=330;el.style.opacity=on;
 el.querySelectorAll('.bars i').forEach(b=>b.style.height=100*io(sm(.2,1.2,t))+'px');
 const at=[st[1]-.1,st[2]-.7,st[2]+1.25,st[3]+.4,st[3]+L[3]*.76],top=st[4]+.4,P=(a,y,d,p)=>({a,y,d,p});
 // the camera climbs the mast in a spiral, looks into every panel, and at the top it flies back
 const K=[[0,P(-110,-900,3000,-10)],[at[0]+.3,P(0,Y[0],230,0)]];
 for(let i=1;i<5;i++){K.push([at[i]-.15,P(A[i-1]+5,Y[i-1]-24,200,1)]);K.push([at[i]+.55,P(A[i],Y[i],230,0)]);}
 K.push([top-.1,P(A[4]+5,Y[4]-24,200,1)]);K.push([top+1.4,P(400,-H-330,900,4)]);K.push([s.dur+.8,P(440,-H-300,1250,-2)]);
 const c=cam(K,t);el.querySelectorAll('.w3').forEach(w=>place(w,{x:0,y:c.y,z:0,d:c.d,yaw:-c.a,pitch:c.p},t));
 const up=cl(-c.y/H);q('.duskc').style.opacity=1-sm(.05,.7,up);q('.sky7').style.opacity=sm(.25,.9,up);q('.sky7').style.transform=`translate(${-((c.a+110)*5)%1500}px,${up*420}px)`;
 el.querySelectorAll('.pp7').forEach((d,i)=>{const u=back(sm(at[i]-.35,at[i]+.45,t));d.style.transform=`translateY(${Y[i]}px) rotateY(${A[i]}deg) translateZ(${R}px) scale(${.6+.4*u})`;d.style.opacity=sm(at[i]-.35,at[i]+.05,t);d.style.display=t>at[i]-.4&&t<(i<4?at[i+1]+.6:top+1.1)?'block':'none';});
 const f=path([[0,88],[at[1]+.5,88],[at[1]+1.3,98],[s.dur,98]],t);el.querySelectorAll('[data-rad]').forEach(r=>r.turn&&r.turn(Math.round(f*10)/10));
 el.querySelectorAll('.fl7').forEach((e,i)=>{const a=at[2]+.3+i*.25;e.style.opacity=.15+.85*sm(a,a+.2,t);e.style.transform=`translateX(${(1-eo(sm(a,a+.4,t)))*-40}px)`;});q('.ok7').style.opacity=sm(at[3]+.8,at[3]+1,t);
 rings(q('.top7'),t,sm(top+.5,top+1,t));q('.top7').style.transform=`translateY(${-H}px) rotateY(${c.a}deg)`;q('.bc7').style.transform=`scale(${1+.14*Math.sin(t*6)})`;
 const y=back(sm(st[4]+L[4]*.42,st[4]+L[4]*.42+.5,t));q('.you7').style.opacity=sm(st[4]+L[4]*.42,st[4]+L[4]*.42+.2,t);q('.you7').style.transformOrigin='0 50%';q('.you7').style.transform=`scale(${.7+.3*y})`;
 cap(q('.capt'),['One evening','Your facts','The look and the files','The check, then GitHub','The whole world can see it'],[.3,st[1],st[2],st[3],st[4]],t,on);
 const n=Math.floor(t*25);q('.grr').setAttribute('transform',`translate(${-(n*137)%512} ${-(n*91)%512})`);
};})();
"""

for part_ in S:                                                            # every cue word must really be spoken in its line
    k = re.search(r'data-scene="(\w+)"', part_)[1]
    for t in re.findall(r"<[^>]*data-s=[^>]*>", part_):
        s, w = re.search(r'data-s="(\d+)"', t)[1], re.search(r'data-w="([^"]+)"', t)
        if k != "intro" and (int(s) >= len(SAY[k]) or (w and w[1] not in val(SAY[k][int(s)]))): raise SystemExit(f"{k} line {s}: '{w and w[1]}' is not spoken")
page = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}.ed .body,.term .body,.win,.card h3{{font-variant-ligatures:none;font-feature-settings:"calt" 0,"liga" 0}}</style></head><body><div class="bgfx"></div>
<div class="brand"><img src="../../assets/brand/logo_v2.png" style="height:56px">Python for <i>AI</i></div>
{"".join(S)}<script>{LIVEJS}{JS}</script></body></html>'''
(HERE / "templates" / "pfa_free_website.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S))
