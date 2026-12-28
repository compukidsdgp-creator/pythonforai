#!/usr/bin/env python3
"""Builds templates/pfa_jarvis.html: Jarvis in Hindi, in the locked Python for AI standard. Own camera moves and our own ring of light."""
import json
import math
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import clips as C
import render
src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, ch, g, typed, editor, icon, hi = (NS[k] for k in ("CSS", "ch", "g", "typed", "editor", "icon", "hi"))
INTRO, V2CSS, LIVEJS, HOOK_CSS, grain = (NS[k] for k in ("INTRO", "V2CSS", "LIVEJS", "HOOK_CSS", "grain_dots"))
PROJ = HERE.parent / "projects/jarvis-hindi"
SPEC = json.loads((HERE / "specs/pfa_jarvis.json").read_text(encoding="utf-8"))
TALK = json.loads((PROJ / "tests/real_talk.json").read_text(encoding="utf-8"))["talk"]
SAY = {s["id"]: s["say"] for s in SPEC["scenes"]}
val = lambda x: x if isinstance(x, str) else next(iter(x.values()))
TIME, NOTE, PY, MOON, EASY = (TALK[i] for i in (0, 1, 5, 6, 7))

XCSS = """<style>
.jr{position:absolute}.jr svg{width:100%;height:100%;display:block;overflow:visible}.jr line{stroke-width:7;stroke-linecap:round}.jr circle{fill:#0f1d36cc;stroke-width:5}.jr text{font:800 23px Inter;fill:#fff;text-anchor:middle}
.lap{position:absolute;left:-620px;top:-400px;width:1240px;height:775px;border-radius:30px;background:#0a1222;box-shadow:0 0 0 3px #40598a,0 0 90px #22d3ff33}
.lap .sc{position:absolute;inset:22px;border-radius:14px;overflow:hidden;background:radial-gradient(700px 480px at 50% 42%,#1d3560,#13213a 72%)}
.lap .wt{position:absolute;left:0;right:0;top:0;height:46px;background:#182a47;font:700 21px/46px Inter;padding-left:22px;color:#cfe0f5}
.lap .words{position:absolute;left:60px;right:60px;bottom:34px;text-align:center;font:700 33px/1.35 Inter,'Noto Sans Devanagari';color:#fff}
.deck{position:absolute;left:-700px;top:375px;width:1400px;height:820px;transform-origin:50% 0;transform:rotateX(82deg);border-radius:0 0 50px 50px;background:linear-gradient(#22304c,#111b30);box-shadow:inset 0 0 0 3px #3b5078}
.deck i{position:absolute;left:90px;right:90px;top:60px;height:380px;background:repeating-linear-gradient(90deg,#0b1424 0 78px,transparent 78px 88px),#22304c;-webkit-mask:repeating-linear-gradient(#000 0 66px,transparent 66px 78px)}
.bub{position:absolute;border-radius:26px;padding:20px 28px;font:700 34px/1.35 Inter,'Noto Sans Devanagari'}.bub small{display:block;font:700 20px Inter;opacity:.75;margin-bottom:4px}
.bub.u{background:#ffd43b;color:#13213a;border-bottom-left-radius:6px}.bub.j{background:#1f8a57;color:#fff;border-bottom-right-radius:6px}
.prt{position:absolute;width:560px;height:330px;margin:-165px 0 0 -280px;border-radius:28px;background:linear-gradient(160deg,#16305aee,#0b1832);box-shadow:0 0 0 3px #4f8dff77,0 40px 90px #000a;text-align:center;padding-top:34px}
.prt b{display:block;font:900 58px 'Inter Display',Inter;letter-spacing:-1.5px}.prt span{display:block;font:600 29px Inter;color:#9fc3ff;margin-top:6px}.prt em{font-style:normal;font-size:82px;line-height:1.1;display:block}
.dots{display:grid;grid-template-columns:repeat(8,1fr);gap:14px}.dots i{height:50px;border-radius:12px;background:#3a2230;box-shadow:inset 0 0 0 3px #ef4444;position:relative}.dots i b{position:absolute;inset:0;border-radius:12px;background:#58c17c;color:#0c2a17;font:900 30px/50px Inter;text-align:center;font-style:normal}
.sm .bub{font-size:28px;padding:14px 24px}.sm .bub small{font-size:18px}
.hin{font-family:Inter,'Noto Sans Devanagari'}
</style>"""
S = []
card = lambda x, y, w, h, body, a, extra="": f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" {a}>{body}</div>'
tag = lambda x, y, t, a, cls="", size=27: f'<div class="tag {cls}" style="left:{x}px;top:{y}px;font-size:{size}px{"" if cls else ";background:#2c4268;color:#cfe0f5"}" {a}>{t}</div>'
bub = lambda x, y, w, who, text, a, me=True: f'<div class="bub {"u" if me else "j"}" style="left:{x}px;top:{y}px;width:{w}px" {a}><small>{who}</small>{text}</div>'


def ring(x, y, size, plan="", fixed="", attrs=""):
    """Our ring of light. plan: [[line, state], …] follows the recordings; fixed: one state all the time."""
    lines = "".join('<line/>' for _ in range(48))
    live = f"data-live='jring' data-plan='{json.dumps(plan)}'" if plan else f"data-live='jring' data-fixed='{fixed}'"
    return f'<div class="jr" style="left:{x}px;top:{y}px;width:{size}px;height:{size}px" {attrs}><div {live} style="width:100%;height:100%"><svg viewBox="-200 -200 400 400">{lines}<circle r="94"/><text y="8"></text></svg></div></div>'


def prog(on=None, done=()):
    names = ["1 Ears", "2 Skills", "3 Brain", "4 Voice", "5 GitHub"]
    return '<div class="prog">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


def envelope(voice, text, fps=25):
    """The loudness of a recording, 25 times a second: the ring really moves with the voice."""
    a, sr = render._clip(HERE / "voice/pfa_jarvis", C.key(voice, text))
    if a is None: return []
    a = render.trim(render.resample(a, sr)); n = render.SR // fps
    e = np.array([np.sqrt(np.mean(a[i:i + n] ** 2)) for i in range(0, len(a), n)]); return [round(float(v), 2) for v in np.clip(e / max(1e-6, np.percentile(e, 95)), 0, 1)]


ENV = {}
for sid, say in SAY.items():
    for i, x in enumerate(say):
        if isinstance(x, dict) and "jarvis" in x: ENV[f"{sid}{i}"] = envelope("jarvis", x["jarvis"])
        elif isinstance(x, str) and x.startswith("जार्विस, ") and x in [t["said"] for t in TALK]: ENV[f"{sid}{i}"] = envelope("rohit", x)

# 1 ---- cold open: out of the ring, then the laptop comes apart
S.append(f'''<section class="scene" data-scene="hook">{XCSS}{V2CSS}{HOOK_CSS}
<div class="hk" data-live="jhook"><div class="st3"><div class="w3">
<div class="floor" style="transform:translate3d(0,620px,-300px) rotateX(90deg);left:-3200px;top:-1600px"></div>
<div class="deck"><i></i></div>
<div class="lap"><div class="sc"><div class="wt">My Jarvis</div>{ring(318, 40, 560, [[1, "listen"], [2, "speak"]])}<div class="words w1">{TIME["said"]}</div><div class="words w2" style="color:#8ff0b6">{TIME["answer"]}</div></div></div>
<div class="prt p1"><em>👂</em><b>Hears</b><span>Hindi speech to text</span></div><div class="prt p2"><em>🧠</em><b>Thinks</b><span>an AI model, no internet</span></div><div class="prt p3"><em>🔊</em><b>Speaks</b><span>a Hindi voice</span></div>
</div></div><div class="vig"></div><div class="hcap"><b>01</b><span></span></div>
<div class="tag cutn" style="right:70px;left:auto;top:120px;font-size:24px;background:#2c4268;color:#cfe0f5;opacity:0">⏩ the wait of a few seconds is cut</div>
<div class="hchips"><div class="chip"><span class="ic">🔑</span>No API key</div><div class="chip y"><span class="ic">∞</span>No daily limit</div><div class="chip"><span class="ic">💻</span>On your laptop</div></div>
</div></section>''')
S.append(INTRO)

# 3 ---- plan
parts = [("👂", "Ears", "hear Hindi", "कान"), ("⚙️", "Skills", "time, notes, weather: always exact", "स्किल्स"), ("🧠", "Brain", "thinks about everything else", "दिमाग़"), ("🔊", "Voice", "talks back in Hindi", "आवाज़"), ("🐙", "GitHub", "your code, safe and tested", "गिटहब")]
S.append(f'''<section class="scene" data-scene="plan">{prog()}{ch("THE PLAN", "What we will build")}
<div class="big" style="left:110px;top:250px" {g(0, fx="pop")}>₹0</div><div class="lbl" style="left:120px;top:470px;font-size:30px" {g(0, 1.0)}>All tools are free</div>
<div class="chip" style="left:110px;top:545px" {g(0, w="कोड", fx="pop")}><span class="ic">⌥</span>Full code on GitHub</div><div class="lbl" style="left:120px;top:645px;font:600 24px JB" {g(0, w="डिस्क्रिप्शन")}>link in the description ↓</div>
''' + "".join(f'<div class="card" style="left:760px;top:{246 + i * 113}px;width:1090px;height:98px;padding:0 30px;display:flex;align-items:center;gap:28px" {g(1, w=w, fx="pop")}><span class="num" style="margin:0">{i + 1}</span><span style="font-size:46px">{e}</span><h3 style="width:180px">{t}</h3><p style="margin:0;font-size:28px">{p}</p></div>' for i, (e, t, p, w) in enumerate(parts))
         + card(110, 850, 560, 170, '<p style="margin:0">Laptop memory</p><b style="font:900 54px Inter Display,Inter;color:#ffd43b">8 GB, better 16</b>', g(2, fx="pop"), "padding:24px 30px") + card(700, 850, 560, 170, '<p style="margin:0">Download, only once</p><b style="font:900 58px Inter Display,Inter;color:#ffd43b">4 to 5 GB</b>', g(2, w="चार से", fx="pop"), "padding:24px 30px") + card(1290, 850, 560, 170, '<p style="margin:0">Internet after that</p><b style="font:900 46px Inter Display,Inter;color:#58c17c">only for weather</b>', g(2, w="मौसम", fx="pop"), "padding:24px 30px") + "</section>")

# 4 ---- flow
M = '<defs><marker id="ja1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#ffd43b"/></marker></defs>'
bx = lambda x, y, w, h, e, t, sub, a, cls="": f'<div class="bx {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {a}><span class="e">{e}</span>{t}<small>{sub}</small></div>'
pth = lambda d, n, a: f'<path d="{d}" stroke="#ffd43b" stroke-width="5" fill="none" marker-end="url(#ja1)" stroke-dasharray="{n}" data-len="{n}" {a}/>'
S.append(f'''<section class="scene" data-scene="flow">{prog()}{ch("HOW IT WORKS", "Jarvis in one picture")}
<div class="lbl" style="left:70px;top:290px;font-size:30px" {g(0, w="रास्ता")}>From your voice to its voice →</div>
{bx(70, 480, 240, 210, "🎤", "Your voice", "the microphone", g(1, fx="pop"))}{bx(400, 480, 280, 210, "👂", "Whisper", "Hindi text", g(1, w="व्हिस्पर", fx="pop"))}{bx(770, 480, 260, 210, "🙋", "“जार्विस”?", "is the name there?", g(1, w="क्या शुरू", fx="pop"), "y")}
{bx(1140, 300, 300, 200, "⚙️", "Skills", "Python: time, notes", g(2, w="समय", fx="pop"))}{bx(1140, 670, 300, 200, "🧠", "Gemma", "everything else", g(2, w="एआई", fx="pop"))}{bx(1570, 480, 280, 210, "🔊", "Kokoro", "speaks Hindi", g(3, w="कोकोरो", fx="pop"))}
{tag(775, 730, "no name → stay quiet", g(1, w="कहा गया", fx="pop"), "", 24)}
<svg class="arr">{M}{pth("M312 585H390", 80, g(1, w="व्हिस्पर", fx="draw"))}{pth("M682 585H760", 80, g(1, w="क्या शुरू", fx="draw"))}{pth("M1032 550C1090 540 1080 420 1130 410", 190, g(2, w="समय", fx="draw"))}{pth("M1032 620C1090 630 1080 760 1130 765", 190, g(2, w="एआई", fx="draw"))}{pth("M1442 400C1510 410 1500 540 1560 550", 200, g(3, fx="draw"))}{pth("M1442 770C1510 760 1500 630 1560 620", 200, g(3, fx="draw"))}</svg>
{card(400, 920, 1450, 100, '<p style="margin:0;font:600 28px Inter;color:#eef3fb">💻 Hearing, thinking and talking: all on your laptop</p>', g(3, w="हिंदी में", fx="pop"), "padding:30px 34px")}</section>''')

# 5 ---- install
S.append(f'''<section class="scene" data-scene="install">{prog()}{ch("SETUP", "Install, then try it by typing")}
<div class="win term" style="left:80px;top:260px;width:1090px;height:690px"><div class="bar"><i></i><i></i><i></i><span class="nm">Terminal: jarvis-hindi</span></div><div class="body" style="font-size:28px;line-height:1.7"><span class="cl" {typed(0, w="रिक्वायरमेंट्स", n=34)}><span class="ps">$</span> pip install -r requirements.txt</span><span class="cl mut" {g(0, w="इंस्टॉल")}>Successfully installed faster-whisper kokoro-onnx …</span><span class="cl" {g(2)}>&nbsp;</span><span class="cl" {typed(2, w="ओलामा पुल", n=25)}><span class="ps">$</span> ollama pull gemma3:4b</span><span class="cl mut" {g(2, w="तीन दशमलव")}>pulling manifest … 3.3 GB</span><span class="cl" {g(3)}>&nbsp;</span><span class="cl" {typed(3, w="जार्विस डॉट", n=28)}><span class="ps">$</span> python jarvis.py --type</span><span class="cl hin" {typed(3, w="सवाल", n=22)}>You: समय बताओ</span><span class="cl ok hin" {g(3, w="पूछिए")}>Jarvis: {TIME["answer"]}</span></div></div>
{card(1220, 260, 630, 200, '<div style="font-size:52px">🦙</div><h3>Ollama</h3><p>free app for Windows, Mac and Linux</p>', g(1, fx="pop"), "padding:22px 30px")}{card(1220, 485, 630, 130, '<p style="margin:0;font:700 30px JB;color:#ffd43b">ollama.com/download</p><p style="margin-top:6px">runs AI models on your own laptop</p>', g(1, w="लैपटॉप", fx="pop"), "padding:22px 30px")}
{card(1220, 640, 630, 150, '<p style="margin:0">The brain</p><b style="font:900 46px Inter Display,Inter">Gemma 3, size 4B</b>', g(2, w="जेम्मा", fx="pop"), "padding:22px 30px")}{tag(1220, 815, "✓ no microphone needed for this test", g(3, w="बिना माइक", fx="pop"), "g", 28)}</section>''')

# 6 ---- ears
wv = ENV["hook1"] or [abs(math.sin(i * .5)) for i in range(60)]
bars = [.05, .07, .04, .06, .05, .08, .05, .06] + wv + [.05, .06, .04, .07, .05, .06, .05, .04, .06, .05]
bw = 800 / len(bars)
wave = "".join(f'<rect x="{i * bw:.1f}" y="{110 - max(4, v * 95):.0f}" width="{bw * .62:.1f}" height="{2 * max(4, v * 95):.0f}" rx="3" fill="{"#22d3ff" if 8 <= i < 8 + len(wv) else "#5b77a6"}"/>' for i, v in enumerate(bars))
x0, x1 = 8 * bw, (8 + len(wv)) * bw
ec = [("blocks = microphone(rate=16000)", typed(0, w="माइक", n=32)), ("room = loudness(blocks, seconds=0.5)", typed(1, n=37)), ("", g(1)), ("sound = cut(blocks, room, silence=1.0)", typed(1, w="रिकॉर्डिंग", n=39)), ("", g(2)), ('model = WhisperModel("small", device="cpu")', typed(2, w="स्मॉल", n=43)), ("parts, _ = model.transcribe(sound,", typed(2, w="टेक्स्ट", n=35)), ('                            language="hi")', typed(2, w="लैंग्वेज", n=42))]
S.append(f'''<section class="scene" data-scene="ears">{prog(1)}{ch("PART 1", "Ears that hear Hindi")}
{editor(60, 260, 900, 480, "ears.py (simplified)", ec)}
<div class="card" style="left:1000px;top:260px;width:860px;height:330px;padding:22px 30px" {g(1, fx="pop")}><p style="margin:0">A real recording: “{TIME["said"]}”</p><svg viewBox="0 0 800 220" style="width:800px;height:220px;margin-top:8px">{wave}<rect x="{x0:.0f}" y="2" width="{x1 - x0:.0f}" height="216" rx="10" fill="none" stroke="#ffd43b" stroke-width="4" {g(1, w="रिकॉर्डिंग", fx="fade")}/></svg></div>
{tag(1000, 610, "room noise", g(1, w="शोर", fx="pop"), "", 24)}{tag(1180, 610, "● start", g(1, w="रिकॉर्डिंग", fx="pop"), "r", 24)}{tag(1560, 610, "1 second quiet → stop", g(1, w="चुप्पी", fx="pop"), "", 24)}
{tag(700, 760, 'language="hi"', g(2, w="लैंग्वेज", fx="pop"), "", 28)}
<div class="card" style="left:60px;top:830px;width:900px;height:200px;padding:20px 28px" {g(3, fx="pop")}><p style="margin:0;font-size:26px" class="hin">Said: अब मौसम देखने का काम पाइथन करेगा।</p><p style="margin-top:12px;font-size:26px" {g(3, w="टाइनी")}><b style="color:#ff8f8f">tiny:</b> Abu, mo sum dek neka gampai tankare ga</p><p style="margin-top:12px;font-size:26px" class="hin" {g(3, w="लिख दिया")}><b style="color:#58c17c">small:</b> अब मोसम देखने का काम पाइतन करेगा</p></div>
{bub(1000, 700, 860, "Has the name", "जार्विस, अभी समय क्या हुआ है? &nbsp;<span style='color:#1b7a43'>✓ answer</span>", g(4, fx="pop"))}
<div class="bub" style="left:1000px;top:860px;width:860px;background:#2c4268;color:#cfe0f5" {g(4, w="तभी", fx="pop")}><small>No name</small>मम्मी, खाना कब बनेगा? &nbsp;<span style="color:#ff8f8f">✗ stay quiet</span></div></section>''')

# 7 ---- mistake
r = SequenceMatcher(None, "टाइम", "ताइम").ratio()
dot = lambda i: f'<i>{f"<b {g(1, w=chr(0x091A) + chr(0x093E) + chr(0x0930), fx=chr(112) + chr(111) + chr(112))}>✓</b>" if i < 4 else f"<b {g(2, 0, fx=chr(112) + chr(111) + chr(112))} data-w=\"दस\">✓</b>" if i < 10 else f"<b {g(4, 0, fx=chr(112) + chr(111) + chr(112))} data-w=\"सोलह के सोलह\">✓</b>"}</i>'
S.append(f'''<section class="scene" data-scene="mistake">{prog(2, (1,))}{ch("COMMON MISTAKE", "Looking for the exact word")}
{card(60, 260, 420, 230, '<p style="margin:0">I said</p><div class="hin" style="font-weight:900;font-size:104px;line-height:1.35;color:#58c17c">समय</div>', g(0, w="समय", fx="pop"), "text-align:center;padding:22px")}{card(510, 260, 420, 230, '<p style="margin:0">Whisper wrote</p><div class="hin" style="font-weight:900;font-size:104px;line-height:1.35;color:#ff8f8f">समें</div>', g(0, w="समें", fx="pop"), "text-align:center;padding:22px;box-shadow:inset 0 0 0 4px #ef4444")}
{editor(60, 520, 870, 155, "the first version", [('if "समय" in heard:   # never true for "समें"', typed(1, w="ढूँढ", n=42))])}
<div class="card" style="left:980px;top:260px;width:880px;height:415px;padding:24px 32px" {g(1, w="आठ कमांड", fx="pop")}><p style="margin:0 0 18px">8 commands × 2 voices: how many reached the right job?</p><div class="dots">{"".join(dot(i) for i in range(16))}</div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);margin:20px 0 6px">{"".join(f'<div {g(l, w=w, fx="pop")}><b style="font:900 104px/1 Inter Display,Inter;color:{c}">{n}</b><p style="margin:4px 0 0;font-size:25px">{t}</p></div>' for n, t, c, l, w in ((4, "exact word", "#ff8f8f", 1, "चार"), (10, "+ word list", "#ffd43b", 2, "दस"), (16, "+ one letter forgiven", "#58c17c", 4, "सोलह के सोलह")))}</div><p style="margin:0;font-size:22px">Two computer voices, 28 December 2026</p></div>
{editor(60, 705, 870, 205, "fix 1: tell Whisper the words", [('WORDS = "समय क्या हुआ है? मौसम, टाइम। नोट करो। …"', typed(2, w="बता", n=46)), ("model.transcribe(sound, initial_prompt=WORDS)", typed(2, w="शब्द", n=46))])}
{editor(980, 705, 880, 205, "fix 2: forgive one letter", [("ratio = SequenceMatcher(None, a, b).ratio()", typed(3, w="डिफ़-लिब", n=45)), ("same = ratio >= 0.74", typed(3, w="समानता", n=22))])}
<div class="card" style="left:980px;top:935px;width:880px;height:96px;padding:0 30px;display:flex;align-items:center;gap:24px" {g(3, w="एक अक्षर", fx="pop")}><b class="hin" style="font-size:40px;color:#ff8f8f">ताइम</b><span style="font-size:32px">≈</span><b class="hin" style="font-size:40px;color:#58c17c">टाइम</b><span style="font:700 30px JB;color:#ffd43b" {g(4, w="टाइम समझता")}>{r:.2f} → same word ✓</span></div></section>''')

# 8 ---- skills
sk = [("def tell_time(text):", typed(1, w="पाइथन घड़ी", n=20)), ("    now = datetime.now()", typed(1, w="देखकर", n=24)), ('    return f"अभी {now.hour} बजकर {now.minute} मिनट"', typed(1, w="सही समय", n=48)), ("", g(2)), ("SKILLS = [", typed(2, w="लिस्ट", n=10)), ('    (("समय", "हुआ"), tell_time),', typed(2, w="लिस्ट", d=.4, n=32)), ('    (("मौसम",), weather),', typed(2, w="एक लाइन", n=26)), ('    (("नोट", "करो"), save_note),', typed(2, w="नोट", n=32)), ("]", g(2, w="नोट"))]
ics = [("🕙", "Time", "समय"), ("📅", "Date", "तारीख़"), ("🌤️", "Weather", "मौसम"), ("📝", "Notes", "नोट"), ("🌐", "Open a site", "वेबसाइट")]
S.append(f'''<section class="scene" data-scene="skills">{prog(2, (1,))}{ch("PART 2", "Skills that are always exact")}
''' + "".join(f'<div class="chip" style="left:{60 + i * 362}px;top:250px;width:342px;font-size:28px" {g(0, w=w, fx="pop")}><span class="ic">{e}</span>{t}</div>' for i, (e, t, w) in enumerate(ics)) + f'''
{editor(60, 360, 960, 520, "skills.py (simplified)", sk)}
{card(1060, 360, 390, 180, '<p style="margin:0">The AI model</p><b style="font:800 34px Inter;color:#ff8f8f">🚫 has no clock</b><p style="font-size:23px">it can only guess the time</p>', g(1, w="मॉडल", fx="pop"), "padding:22px 26px")}{card(1470, 360, 390, 180, '<p style="margin:0">Python</p><b style="font:800 34px Inter;color:#58c17c">🕙 reads the clock</b><p style="font-size:23px">exact, every time</p>', g(1, w="पाइथन", fx="pop"), "padding:22px 26px")}
{ring(1055, 560, 330, [[3, "listen"], [4, "speak"]], attrs=g(2, w="जैसे", fx="fade"))}
{bub(1400, 580, 460, "You", NOTE["said"], g(3, fx="pop"))}{bub(1560, 770, 300, "Jarvis", NOTE["answer"], g(4, fx="pop"), False)}
<div class="win" style="left:60px;top:910px;width:1800px;height:120px;background:#f7f9fc;color:#1d2838" {g(5, fx="pop")}><div style="padding:14px 28px"><small style="font:700 21px Inter;color:#5b6a80">notes.txt</small><div class="hin" style="font-weight:600;font-size:34px;margin-top:6px">28-12-2026 11:43 &nbsp; कल फीज जमा करनी है <span style="font:600 22px Inter;color:#5b6a80" {g(5, w="फ़ाइल")}>&nbsp; ← exactly as Whisper heard it</span></div></div></div></section>''')

# 9 ---- brain
bc = [('URL = "http://localhost:11434/api/chat"', typed(1, w="पता", n=40)), ("", g(1)), ('RULES = "आसान हिंदी। दो छोटे वाक्य। कोई निशान नहीं।"', typed(2, w="आसान", n=48)), ("", g(3)), ("messages = [rules, *memory[-6:], question]", typed(5, n=42)), ('r = requests.post(URL, json={"model": "gemma3:4b",', typed(1, w="भेजते", n=50)), ('                             "messages": messages})', typed(1, w="भेजते", d=1.0, n=51))]
S.append(f'''<section class="scene" data-scene="brain">{prog(3, (1, 2))}{ch("PART 3", "A brain on your own laptop")}
{editor(60, 260, 1010, 440, "brain.py (simplified)", bc)}
{card(60, 730, 490, 150, '<p style="margin:0">No skill for this question?</p><b style="font:900 42px Inter Display,Inter;color:#ffd43b">Ask Gemma</b>', g(0, w="जेम्मा", fx="pop"), "padding:22px 28px")}{card(580, 730, 490, 150, '<p style="margin:0">Address on this laptop only</p><b style="font:800 38px JB;color:#58c17c">localhost</b>', g(1, w="लोकलहोस्ट", fx="pop"), "padding:22px 28px")}
<div class="card" style="left:60px;top:905px;width:1010px;height:120px;padding:20px 28px" {g(5, w="पिछली", fx="pop")}><p style="margin:0;font-size:27px;color:#eef3fb"><b style="color:#ffd43b">memory[-6:]</b> &nbsp;3 questions + 3 answers go along</p><p style="margin-top:6px;font-size:23px">That is why “make it easier” works</p></div>
{tag(1190, 560, "no stars, no lists: the answer is spoken", g(2, w="कोई निशान", until=3, fx="pop"), "", 26)}{ring(1350, 215, 275, [[3, "listen"], [4, "speak"], [6, "listen"], [7, "speak"]])}
<div class="sm">{bub(1110, 505, 660, "You", MOON["said"], g(3, fx="pop"))}{bub(1200, 624, 660, "Jarvis", MOON["answer"], g(4, fx="pop"), False)}{bub(1110, 782, 660, "You", EASY["said"], g(6, fx="pop"))}{bub(1200, 901, 660, "Jarvis", EASY["answer"], g(7, fx="pop"), False)}</div>
</section>''')

# 10 ---- voice
vc = [('voice = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")', typed(0, w="फ़ाइलें", n=54)), ("", g(1)), ("sound, rate = voice.create(text,", typed(1, w="टेक्स्ट", n=33)), ('                           voice="hm_omega",', typed(1, w="नाम", n=44)), ('                           lang="hi")', typed(1, w="लैंग्वेज", n=37)), ("sd.play(sound, rate)", typed(2, n=20)), ("sd.wait()      # finish talking, then listen", typed(2, w="एस-डी", n=44))]
vs = [("hm_omega", "man"), ("hm_psi", "man"), ("hf_alpha", "woman"), ("hf_beta", "woman")]
S.append(f'''<section class="scene" data-scene="voice">{prog(4, (1, 2, 3))}{ch("PART 4", "Voice and face")}
{editor(60, 260, 1040, 440, "mouth.py (simplified)", vc)}
{card(1140, 260, 720, 130, '<b style="font:900 42px Inter Display,Inter">Kokoro</b><p style="margin-top:4px">an open voice model, about 340 MB</p>', g(0, w="कोकोरो", fx="pop"), "padding:20px 30px")}
''' + "".join(card(1140 + (i % 2) * 365, 415 + (i // 2) * 135, 355, 120, f'<b style="font:700 32px JB;color:#ffd43b">{n}</b><p style="margin-top:2px">{w}</p>', g(1, w="दो पुरुष" if i < 2 else "दो महिला", d=.2 * (i % 2), fx="pop"), "padding:20px 26px") for i, (n, w) in enumerate(vs)) + f'''
<div class="mk" style="left:122px;top:595px;width:178px;height:46px;--m:0;opacity:var(--m)" {g(2, w="एस-डी", fx="mark")}></div>
{card(60, 730, 1040, 110, '<p style="margin:0;font-size:29px;color:#eef3fb">🔁 Without <b style="color:#ffd43b">wait()</b>, Jarvis starts to hear his own voice</p>', g(2, w="अपनी ही", fx="pop"), "padding:34px 30px")}
{"".join(ring(x, 735, 245, fixed=s, attrs=g(3, w=w, fx="fade")) for x, s, w in ((1125, "listen", "नीला"), (1378, "think", "पीला"), (1631, "speak", "हरा")))}
{card(60, 865, 1040, 160, '<p style="margin:0">The window</p><b style="font:700 32px JB">tkinter</b><p style="margin-top:4px;font-size:24px">comes with Python on Windows and Mac. The ring is our own drawing.</p>', g(3, w="टी-किंटर", fx="pop"), "padding:20px 30px")}</section>''')

# 11 ---- limits
row = lambda i, s, e, t, body: f'<div class="card" style="left:110px;top:{262 + i * 262}px;width:1700px;height:236px;display:flex;gap:36px;align-items:center" {g(s, fx="pop")}><div style="font-size:84px">{e}</div><div style="flex:1"><h3 style="font-size:40px">{t}</h3>{body}</div></div>'
bar = lambda lab, a, b, col, at: f'<div style="display:grid;grid-template-columns:190px 1fr;align-items:center;margin-top:12px;font:600 27px Inter" {at}><span>{lab}</span><div style="position:relative;height:36px"><i style="position:absolute;left:0;top:4px;height:28px;border-radius:8px;width:{b * 62}px;background:{col}55"></i><i style="position:absolute;left:0;top:4px;height:28px;border-radius:8px;width:{a * 62}px;background:{col}"></i><b style="position:absolute;left:{b * 62 + 18}px;top:0;font:800 28px/36px Inter">{a} to {b} s</b></div></div>'
S.append(f'''<section class="scene" data-scene="limits">{prog(None, (1, 2, 3, 4))}{ch("GOOD TO KNOW", "The honest part")}
{row(0, 0, "⏳", "It needs a moment", bar("Tell the time", 5, 7, "#58c17c", g(0, w="समय बताने")) + bar("AI answer", 9, 17, "#ffd43b", g(0, w="सोचने")) + f'<p style="font-size:22px" {g(0, w="चार कोर")}>Two runs on a 4-core computer, counted from when you stop talking</p>')}
{row(1, 1, "👂", "It can hear and answer wrongly", f'<p class="hin" style="font-size:30px" {g(1, w="आसमान")}>Said: <b style="color:#58c17c">आसमान</b> नीला क्यों दिखता है? &nbsp; Heard: <b style="color:#ff8f8f">आस्माल</b> …</p><p class="hin" style="font-size:30px" {g(1, w="जवाब")}>Its real answer began: “आस की नीली रंगत …”</p>')}
{row(2, 2, "🎤", "The microphone stays open", f'<p style="font-size:30px" {g(2, w="सेव")}>Sound stays on the laptop and is not saved. Tell your family.</p><p style="font-size:30px;color:#ffd43b" {g(2, w="विंडो")}>Not using it? Close the window.</p>')}
{tag(110, 1042, "“Jarvis” is only the nickname of this project. Pick any name you like.", g(2, w="काम न हो"), "", 21)}</section>''')

# 12 ---- cinematic: down a spiral
N = {"mic": (0, 0, 0), "ear": (900, 420, -700), "brain": (0, 840, -1400), "voice": (-900, 1260, -700), "you": (0, 1680, 0)}


def node(k, w, h, inner, title):
    x, y, z = N[k]
    return f'<div class="node" data-node="{k}" style="left:{-w // 2}px;top:{-h // 2}px;width:{w}px;height:{h}px;transform:translate3d({x}px,{y}px,{z}px)"><div class="nt">{title}</div>{inner}</div>'


words = lambda t, cls: "".join(f'<span class="{cls}" style="display:inline-block;margin:0 .14em">{w}</span>' for w in t.split())
S.append(f'''<section class="scene" data-scene="demo">{V2CSS}{prog(None, (1, 2, 3, 4))}{ch("INSIDE JARVIS", "One question, from the inside")}
<div class="cine" data-live="jcine"><div class="st3"><div class="w3">
{"".join(f'<div class="lvl" style="position:absolute;left:-1700px;top:-1700px;width:3400px;height:3400px;border-radius:50%;border:3px solid #3d7dff33;transform:translate3d(0,{y}px,-700px) rotateX(90deg);background:radial-gradient(circle,transparent 60%,#3d7dff14 70%)"></div>' for y in (330, 750, 1170, 1590, 2010))}
{node("mic", 620, 520, '<div style="position:absolute;top:70px;width:100%;text-align:center;font-size:150px">🎤</div><div class="wavb" style="position:absolute;left:40px;right:40px;bottom:40px;height:170px;display:flex;align-items:center;justify-content:center;gap:9px">' + "<i style='width:11px;border-radius:6px;background:#22d3ff;height:10px'></i>" * 27 + "</div>", "<b>01</b>YOUR VOICE")}
{node("ear", 760, 440, f'<div class="hin" style="position:absolute;left:40px;right:40px;top:90px;font-weight:700;font-size:50px;line-height:1.5;text-align:center">{words(PY["heard"], "hw")}</div><div class="nm1" style="position:absolute;bottom:96px;width:100%;text-align:center;font:700 29px Inter;color:#58c17c">name found ✓</div><div class="nm2" style="position:absolute;bottom:40px;width:100%;text-align:center;font:700 29px Inter;color:#ffd43b">no skill for this → brain</div>', "<b>02</b>HEAR AND CHECK")}
{node("brain", 820, 560, f'<div style="position:absolute;top:62px;width:100%;text-align:center;font-size:110px">🧠</div><div class="hin" style="position:absolute;left:50px;right:50px;top:225px;font-weight:700;font-size:40px;line-height:1.5;text-align:center">{words(PY["answer"], "aw")}</div><div style="position:absolute;bottom:26px;width:100%;text-align:center;font:700 25px JB;color:#9fc3ff">gemma3:4b on this laptop</div>', "<b>03</b>THINK")}
{node("voice", 640, 480, '<div style="position:absolute;top:80px;width:100%;text-align:center;font-size:130px">🔊</div><div style="position:absolute;bottom:60px;width:100%;text-align:center;font:800 38px Inter">Kokoro<br><span style="font:600 26px JB;color:#9fc3ff">voice: hm_omega</span></div>', "<b>04</b>MAKE THE VOICE")}
{node("you", 900, 760, ring(210, 60, 480, [[4, "speak"]]) + f'<div class="hin" style="position:absolute;left:50px;right:50px;bottom:34px;text-align:center;font-weight:700;font-size:34px;line-height:1.45;color:#8ff0b6">{PY["answer"]}</div>', "<b>05</b>ANSWER")}
<div class="orb"></div>{'<div class="ghost"></div>' * 7}</div></div><div class="vig"></div>
<svg class="grain" width="2020" height="1180"><defs><pattern id="gr5" width="512" height="512" patternUnits="userSpaceOnUse">{grain}</pattern></defs><rect class="grr" width="2020" height="1180" fill="url(#gr5)"/></svg>
<div class="bars"><i class="bt" style="top:0"></i><i class="bb" style="bottom:0"></i></div><div class="capt"><b>01</b><span></span></div></div></section>''')

# 13 ---- repo
cmds = (("git init", "गिट इनिट"), ("git add .", "गिट ऐड"), ('git commit -m "My Jarvis v1"', "गिट कमिट"), ("git branch -M main", "ब्रांच"), ("git remote add origin &lt;repo URL&gt;", "लिंक"), ("git push -u origin main", "गिट पुश"))
S.append(f'''<section class="scene" data-scene="repo">{prog(5, (1, 2, 3, 4))}{ch("PART 5", "Put it on GitHub")}
{editor(70, 260, 800, 230, ".gitignore", [("models/       # too big for GitHub", typed(0, w="मॉडल्स", n=34)), ("notes.txt     # your own notes", typed(0, w="नोट्स", n=30))])}
{tag(640, 200, "each model is over GitHub’s 100 MB file limit", g(0, w="बहुत बड़े", fx="pop"), "", 24)}<div class="win term" style="left:70px;top:525px;width:900px;height:420px"><div class="bar"><i></i><i></i><i></i><span class="nm">Terminal</span></div><div class="body" style="font-size:26px;line-height:1.6">{"".join(f'<span class="cl" {typed(1, w=w, n=len(c))}><span class="ps">$</span> {c}</span>' for c, w in cmds)}</div></div>
<div class="gh" style="left:1010px;top:260px;width:840px;height:330px" {g(1, w="ख़ाली", fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} you / <b>jarvis-hindi</b></div>{"".join(f'<div class="row" {g(1, w="गिट पुश", d=.15 * i)}><span>📄 {a}</span><span>{b}</span></div>' for i, (a, b) in enumerate((("ears.py", "hears Hindi"), ("skills.py", "exact jobs"), ("brain.py", "local AI"), ("mouth.py", "Hindi voice"))))}</div>
{card(1010, 625, 840, 120, '<b style="font:800 36px Inter">🔑 No key, no password</b><p style="margin-top:2px">so nothing to hide in Secrets this time</p>', g(2, w="सीक्रेट्स", fx="pop"), "padding:20px 30px")}
<div class="gh" style="left:1010px;top:780px;width:840px;height:165px" {g(3, fx="pop")}><div class="hd">{icon("githubactions", 30)} Actions</div><div class="row" style="font-family:Inter" {g(3, w="टेस्ट")}><span><span style="color:#3fb950">✓</span> 42 tests passed</span><span>Linux and Windows</span></div></div>
{tag(1010, 970, "the tests include 24 sentences that Whisper really wrote", g(3, w="असली", fx="pop"), "", 26)}</section>''')

# 14 + 15 ---- challenge, outro
S.append(f'''<section class="scene" data-scene="challenge">{prog(None, (1, 2, 3, 4, 5))}{ch("YOUR TURN", "The challenge")}
{card(130, 300, 800, 280, '<span class="num">1</span><h3>An alarm skill</h3><p class="hin">“जार्विस, दस मिनट बाद याद दिलाओ।”</p>', g(0, w="अलार्म", fx="pop"))}{card(990, 300, 800, 280, '<span class="num">2</span><h3>Your timetable</h3><p class="hin">“जार्विस, आज पहली क्लास किसकी है?”</p>', g(0, w="टाइम-टेबल", fx="pop"))}
{tag(160, 512, "＋ add your line at the top of SKILLS", g(0, w="सबसे ऊपर", fx="pop"), "", 26)}
<div class="win ed" style="left:130px;top:630px;width:1660px;height:150px" {g(1, w="नाम", fx="pop")}><div class="bar"><i></i><i></i><i></i><span class="nm">jarvis.py</span></div><div class="json" style="font-size:32px;padding:20px 34px">NAME = <span class="st hin">"मीरा"</span> &nbsp;<span class="cm"># call it anything you like</span></div></div>
<div class="card" style="left:130px;top:830px;width:1660px;padding:24px 30px" {g(1, w="गिटहब लिंक", fx="pop")}><p style="margin:0;font:600 26px Inter;color:#9fb3cf">💬 Comment</p><h3 style="font:600 30px JB;margin-top:10px">Here's my version → github.com/&lt;you&gt;/jarvis-hindi</h3></div></section>''')
S.append(f'''<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:290px;width:1660px;font-size:66px" {g(0)}>“Ask AI only what <span {g(0, w="जाँच")}>you can check.</span></div><div class="quote" style="left:130px;top:430px;width:1660px;color:#ffd43b;font-size:66px" {g(0, w="जो काम")}>When a job must be exact, give it to Python.”</div>
{card(130, 770, 1000, 150, '<p style="margin:0">Ideas for later</p><h3>Jarvis that controls the laptop</h3>', g(1, w="लैपटॉप", fx="pop"), "padding:22px 30px")}<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div></section>''')

JS = """
window.ENV=""" + json.dumps(ENV) + """;
(function(){
const cl=(x)=>Math.max(0,Math.min(1,x)),eo=(x)=>1-Math.pow(1-cl(x),3),io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},sm=(a,b,x)=>cl((x-a)/(b-a));
const back=(x)=>{x=cl(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const LOOK={sleep:['#5b83c4','Say: Jarvis'],listen:['#22d3ff','Listening'],think:['#ffd43b','Thinking'],speak:['#58c17c','Speaking']};
const mix=(a,b,u)=>'rgb('+[1,3,5].map(i=>Math.round(parseInt(a.substr(i,2),16)*(1-u)+parseInt(b.substr(i,2),16)*u)).join(',')+')';
window.LIVE.jring=function(el,t,s){
 let st='sleep',was='sleep',from=-9,e=.25+.2*Math.abs(Math.sin(t*2));
 if(el.dataset.fixed){st=was=el.dataset.fixed;e=st==='think'?0:.35+.55*Math.abs(Math.sin(t*3.1)*Math.sin(t*1.7+1));}
 else JSON.parse(el.dataset.plan).forEach(([k,name],i,P)=>{const a=s.steps[k],b=a+s.lens[k];
  if(t>=a-.12){was=i?'think':'sleep';st=name;from=a-.12;const E=window.ENV[s.id+k]||[],j=(t-a)*25;e=t<b?(E.length?(E[Math.max(0,Math.min(E.length-1,Math.floor(j)))]||0):.4+.4*Math.abs(Math.sin(t*9))):.05;
   if(t>b){was=name;from=b;st=name==='listen'?'think':'sleep';e=.2;}}});
 const u=cl((t-from)/.22),col=mix(LOOK[was][0],LOOK[st][0],u);
 el.querySelectorAll('line').forEach((l,i)=>{const a=i*Math.PI/24,x=Math.cos(a),y=Math.sin(a);let n;
  if(st==='think')n=12+44*((((i/48-t*.9)%1)+1)%1);else n=12+58*e*(.35+.65*Math.abs(Math.sin(i*.9+t*(st==='speak'?7:4))));
  l.setAttribute('x1',118*x);l.setAttribute('y1',118*y);l.setAttribute('x2',(118+n)*x);l.setAttribute('y2',(118+n)*y);l.setAttribute('stroke',col);});
 const c=el.querySelector('circle');c.setAttribute('stroke',col);c.setAttribute('r',90+7*e);el.querySelector('text').textContent=LOOK[st][1];
};
const cam=(K,t)=>{let c=K[0][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];c={};for(const k in A)c[k]=A[k]+(B[k]-A[k])*u;}if(t>=K[K.length-1][0])c=K[K.length-1][1];return c;};
const place=(w,c,t)=>{const q=Math.sin(t*.7)*.7;w.style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+q*.3}deg) rotateY(${c.yaw+q}deg) rotateZ(${c.roll||0}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;};
const cap=(e,list,at,t,on)=>{let i=0;at.forEach((x,k)=>{if(t>=x)i=k});e.querySelector('b').textContent='0'+(i+1);e.querySelector('span').textContent=list[i];const q=t-at[i];e.style.opacity=on*cl(q/.35);e.style.transform=`translateX(${(1-eo(q/.5))*-30}px)`;};
window.LIVE.jhook=function(el,t,s){
 const st=s.steps,L=s.lens,V=(d,yaw,pitch,roll,x,y)=>({x:x||0,y:y||0,z:0,d,yaw,pitch,roll:roll||0}),b=st[3]-.35;
 // out of the ring's middle with a slow turn, a half circle around the laptop, then up as it comes apart
 place(el.querySelector('.w3'),cam([[0,V(-560,0,0,-46,0,-60)],[2.5,V(190,-7,-3,0,0,10)],[st[1],V(150,-12,-3,0)],[st[1]+L[1],V(60,-17,-2,0,-40,20)],[st[2]+.7,V(50,15,-2,0,40,20)],[b,V(90,19,-3,0)],[b+1.5,V(1020,0,-13,0,0,-130)],[s.dur+1,V(1130,-5,-11,0,0,-120)]],t),t);
 const w=el.querySelectorAll('.words');w[0].style.opacity=sm(st[1],st[1]+.3,t)*(1-sm(st[2]-.25,st[2]-.05,t));w[1].style.opacity=sm(st[2],st[2]+.3,t);
 [['.p1',-1080,-60,330],['.p2',0,-760,120],['.p3',1080,-60,330]].forEach(([q,x,y,z],i)=>{const e=el.querySelector(q),p=back(sm(b+.25+i*.55,b+1.15+i*.55,t));e.style.opacity=sm(b+.25+i*.55,b+.5+i*.55,t);e.style.transform=`translate3d(${x*p}px,${y*p}px,${-30+z*p}px) rotateY(${-x/1080*24*p}deg) scale(${.45+.55*p})`;});
 el.querySelector('.cutn').style.opacity=sm(st[2]-.3,st[2],t)*(1-sm(st[2]+L[2],st[2]+L[2]+.3,t));
 el.querySelector('.st3').style.filter=`blur(${(3*Math.max(0,1-Math.abs(t-b-.6)/.5)).toFixed(2)}px)`;
 cap(el.querySelector('.hcap'),['My own Jarvis, in Hindi','I ask a question','It answers in its own voice','Everything happens on this laptop'],[.4,st[1],st[2],b+.3],t,1-sm(st[3]+L[3]*.44,st[3]+L[3]*.49,t));
 el.querySelectorAll('.hchips .chip').forEach((c,i)=>{const at=st[3]+[L[3]*.05,L[3]*.22,L[3]*.75][i],q=back(sm(at,at+.4,t)),on=sm(st[3]+L[3]*.52,st[3]+L[3]*.58,t);c.style.opacity=on*(i<2?1:sm(at,at+.2,t));c.style.transform=`translateY(${(1-q)*40}px)`;});
};
window.LIVE.jcine=function(el,t,s){
 const N=""" + json.dumps(N) + """,st=s.steps,L=s.lens,on=sm(.05,.8,t);el.style.opacity=on;
 el.querySelectorAll('.bars i').forEach(b=>b.style.height=118*io(sm(.2,1.2,t))+'px');
 const P=(k,d,yaw,pitch,roll,dy)=>({x:N[k][0],y:N[k][1]+(dy||0),z:N[k][2],d,yaw,pitch,roll:roll||0}),mid=st[3]+L[3]*.5;
 const c=cam([[0,P('mic',1700,0,-34,0,500)],[st[1]-.1,P('mic',90,8,-6)],[st[2]-.35,P('mic',-30,-4,-3)],[st[2]+.75,P('ear',90,-16,-5,1.5)],[st[3]-.35,P('ear',0,-6,-3)],[st[3]+.75,P('brain',150,10,-6,-1.5)],[mid,P('brain',50,2,-3)],[mid+1,P('voice',100,18,-5,1.5)],[st[4]-.35,P('voice',30,10,-3)],[st[4]+.75,P('you',310,-8,-4)],[st[4]+L[4]+.6,P('you',80,0,-2)]],t);
 place(el.querySelector('.w3'),c,t);
 el.querySelectorAll('.node').forEach(n=>{const p=N[n.dataset.node],d=Math.hypot(p[0]-c.x,p[1]-c.y,p[2]-c.z);n.style.filter=`blur(${Math.min(8,Math.max(0,d-260)/150).toFixed(2)}px)`;n.style.opacity=1-.55*sm(700,1500,d);});
 const q=(k)=>el.querySelector(`[data-node=${k}]`),E=window.ENV.demo1||[],j=Math.floor((t-st[1])*25);
 q('mic').querySelectorAll('.wavb i').forEach((b,i)=>{const v=E[j-Math.abs(i-13)]||0;b.style.height=10+150*v*(1-Math.abs(i-13)/18)+'px';});
 const H=q('ear').querySelectorAll('.hw');H.forEach((w,i)=>w.style.opacity=sm(st[2]+.5+i*.28,st[2]+.7+i*.28,t));
 q('ear').querySelector('.nm1').style.opacity=sm(st[2]+L[2]*.38,st[2]+L[2]*.44,t);q('ear').querySelector('.nm2').style.opacity=sm(st[2]+L[2]*.62,st[2]+L[2]*.68,t);
 const A=q('brain').querySelectorAll('.aw'),T=(mid-st[3]-1)/A.length;A.forEach((w,i)=>w.style.opacity=sm(st[3]+.7+i*T,st[3]+.8+i*T,t));
 const legs=[['mic','ear',st[2]-.35,st[2]+.65],['ear','brain',st[3]-.35,st[3]+.65],['brain','voice',mid,mid+.9],['voice','you',st[4]-.35,st[4]+.65]];
 const pos=(x)=>{for(const [a,b,t0,t1] of legs)if(x>=t0&&x<=t1){const u=io(sm(t0,t1,x)),p=N[a],r=N[b];return [p[0]+(r[0]-p[0])*u,p[1]+(r[1]-p[1])*u,p[2]+(r[2]-p[2])*u+120+Math.sin(Math.PI*u)*200];}return null;};
 const put=(e,o,op)=>{e.style.opacity=o?op:0;if(o)e.style.transform=`translate3d(${o[0]}px,${o[1]}px,${o[2]}px)`;};
 put(el.querySelector('.orb'),pos(t),1);el.querySelectorAll('.ghost').forEach((g,i)=>put(g,pos(t-(i+1)*.045),.6-i*.08));
 cap(el.querySelector('.capt'),['A question goes in','Whisper writes it, the code checks the name','Gemma thinks on this laptop','Kokoro makes the voice','Jarvis answers'],[.3,st[2],st[3],mid+.3,st[4]],t,on);
 const f=Math.floor(t*25);el.querySelector('.grr').setAttribute('transform',`translate(${-(f*137)%512} ${-(f*91)%512})`);
};})();
"""

for part in S:                                                             # every cue word must really be spoken in its line
    k = re.search(r'data-scene="(\w+)"', part)[1]
    for tagx in re.findall(r"<[^>]*data-s=[^>]*>", part):
        s, w = re.search(r'data-s="(\d+)"', tagx)[1], re.search(r'data-w="([^"]+)"', tagx)
        if k != "intro" and (int(s) >= len(SAY[k]) or (w and w[1] not in val(SAY[k][int(s)]))): raise SystemExit(f"{k} line {s}: '{w and w[1]}' is not spoken")
page = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}.ed .body,.term .body,.json,.card h3{{font-variant-ligatures:none;font-feature-settings:"calt" 0,"liga" 0}}.ed .body,.term .body{{font-family:JB,'Noto Sans Devanagari'}}</style></head><body><div class="bgfx"></div>
<div class="brand"><img src="../../assets/brand/logo_v2.png" style="height:56px">Python for <i>AI</i></div>
{"".join(S)}<script>{LIVEJS}{JS}</script></body></html>'''
(HERE / "templates" / "pfa_jarvis.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S), "recordings", sum(bool(v) for v in ENV.values()), "of", len(ENV))
