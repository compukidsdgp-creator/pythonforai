#!/usr/bin/env python3
"""Builds templates/pfa_jarvis_control.html: Jarvis gets hands. World: a kathputli puppet stage inside a laptop. Jarvis is a ring of light above it, and every string is something that he may do. There is no string to the bin.
What is shown comes from projects/jarvis-control: tests/windows_run.json (typed commands on a real Windows computer), tests/real_talk.json (our narrator's recorded commands) and hands.py itself."""
import html
import json
import re
import sys
from pathlib import Path

from stage import STAGECSS, STAGEJS, bin_, puppet, ring, theatre

from screens import SCRCSS, SCRJS, Player

HERE = Path(__file__).resolve().parent
PRO = HERE.parent / "projects/jarvis-control"
sys.path.insert(0, str(PRO))
from sounds import skeleton  # noqa: E402

src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, ch, g, typed, icon = (NS[k] for k in ("CSS", "ch", "g", "typed", "icon"))
editor = lambda x, y, w, h, name, lines, size=27: NS["editor"](x, y, w, h, name, lines).replace('class="body"', f'class="body" style="font-size:{size}px;line-height:1.62"')
INTRO, V2CSS, LIVEJS, HOOK_CSS = (NS[k] for k in ("INTRO", "V2CSS", "LIVEJS", "HOOK_CSS"))
SPEC = json.loads((HERE / "specs/pfa_jarvis_control.json").read_text(encoding="utf-8"))
SAY = {s["id"]: s["say"] for s in SPEC["scenes"]}
val = lambda x: x if isinstance(x, str) else next(iter(x.values()))
WIN = json.loads((PRO / "tests/windows_run.json").read_text(encoding="utf-8"))
f = PRO / "tests/real_talk.json"
TALK = json.loads(f.read_text(encoding="utf-8"))["talk"] if f.exists() else []
assert skeleton("रिज़्यूमे") == skeleton("resume") == "rsm" and skeleton("कार्ड") == skeleton("खरीदो") == "krd"

card = lambda x, y, w, h, body, a, extra="": f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}" {a}>{body}</div>'
tag = lambda x, y, t, a, cls="", size=27: f'<div class="tag {cls}" style="left:{x}px;top:{y}px;font-size:{size}px" {a}>{t}</div>'
two = lambda t, p, c="", q=28: f'<h3 style="font-size:38px;{c}">{t}</h3><p style="font-size:{q}px;margin-top:8px;color:#dbe6f5">{p}</p>'
term = lambda x, y, w, h, name, lines, a, size=27: f'<div class="win term" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" {a}><div class="bar"><i></i><i></i><i></i><span class="nm">{name}</span></div><div class="body" style="font-size:{size}px;line-height:1.6">{"".join(lines)}</div></div>'
tl = lambda t, a, c="": f'<span class="cl {c}" {a}>{t}</span>'
PS = '<span class="ps">$</span> '
RED, GRN, YEL = "#ff8f8f", "#58c17c", "#ffd43b"


def bubble(x, y, hindi, english, a, jarvis=False, size=54):
    return f'<div class="bub{" j" if jarvis else ""}" style="left:{x}px;top:{y}px;font-size:{size}px" {a}>{hindi}<small>{english}</small></div>'


ringbox = lambda x, y, k, live="jring", extra="": f'<div data-live="{live}" style="position:absolute;left:{x}px;top:{y}px;{extra}">{ring(k)}</div>'
pup = lambda x, y, kind, k, a: f'<div style="position:absolute;left:{x}px;top:{y}px" {a}><div data-live="jpup"><i class="str" style="left:{-124 * k:.0f}px;top:-268px;height:{268 - 134 * k:.0f}px"></i><i class="str" style="left:{124 * k:.0f}px;top:-268px;height:{268 - 134 * k:.0f}px"></i>{puppet(kind, k)}</div></div>'
S = []


def prog(on=None, done=()):
    names = ["1 Apps", "2 Files", "3 Songs", "4 Join"]
    return '<div class="prog">' + "".join(f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


NIGHT = '<div style="position:absolute;inset:0;background:radial-gradient(1400px 900px at 50% 10%,#2b4b8f,#1b1f5a 45%,#0a0c26 80%)"></div>' + "".join(f'<i style="position:absolute;left:{(i * 313) % 1900}px;top:{(i * 197) % 900}px;width:{30 + i % 4 * 22}px;height:{30 + i % 4 * 22}px;border-radius:50%;background:{("#ffb36b", "#22d3ff", "#ff7aa8", "#ffd43b")[i % 4]};opacity:.10;filter:blur(3px)"></i>' for i in range(22))
WORLD = lambda extra="": f'''{theatre()}<div class="n10" style="transform:translate3d(-1400px,-1500px,-262px)"><svg class="strs" width="2800" height="2400" viewBox="-1400 -1500 2800 2400" style="position:absolute;overflow:visible"></svg></div>
<div class="n10 pp" data-k="file">{puppet("file", 1.25)}</div><div class="n10 pp" data-k="app">{puppet("app", 1.25)}</div><div class="n10 pp" data-k="song">{puppet("song", 1.25)}</div>{"".join(f'<div class="n10 nt" data-i="{i}"><b style="position:absolute;font:900 90px Inter;color:{("#ffd43b", "#ff9ec4", "#7ee7ff")[i % 3]}">{"♪♫"[i % 2]}</b></div>' for i in range(6))}
<div class="n10 rr">{ring(1.5)}</div>{extra}'''

# 1 ---- cold open
CMD = [("मेरा रिज़्यूमे खोलो", "Open my resume"), ("बारिश वाला गाना चलाओ", "Play the rain song")]
REP = [("मिल गई। फ़ाइल खोल रहा हूँ।", "Found it. Opening the file"), ("गाना चला रहा हूँ।", "Playing the song")]
S.append(f"""<section class="scene" data-scene="hook">{STAGECSS}{V2CSS}{HOOK_CSS}
<div class="hk" data-live="jhook">{NIGHT}<div class="st3"><div class="w3">{WORLD()}</div></div><div class="vig"></div>
{bubble(70, 120, "🎙️ " + CMD[0][0], CMD[0][1], g(0, .3, fx="pop", until=2))}{bubble(1040, 120, REP[0][0], "Jarvis: " + REP[0][1], g(1, .1, fx="pop", until=2), True, 48)}
{bubble(70, 120, "🎙️ " + CMD[1][0], CMD[1][1], g(2, .1, fx="pop", until=4))}{bubble(1190, 120, REP[1][0], "Jarvis: " + REP[1][1], g(3, .1, fx="pop", until=4), True, 48)}
<div class="hcap"><b>01</b><span></span></div><div class="hchips"><div class="chip y"><span class="ic">🐍</span>Python</div><div class="chip"><span class="ic">0</span>Free</div><div class="chip y"><span class="ic">🔒</span>It only opens, never deletes</div></div></div></section>""")
S.append(INTRO)

P = Player("pfa_jarvis_control", {k: [val(x) for x in v] for k, v in SAY.items()})
STEP = {s["name"]: s for s in P.log["steps"]}
assert STEP["calc"]["new"] == ["Calculator"] and STEP["song"]["playing"] and not STEP["delete"]["new"] and "Python" in STEP["chrome"]["new"][0] and "resume.pdf" in STEP["resume"]["new"][0]
DW = (1920, 1080)
W_ = dict(x=70, y=235, w=1170, h=700)
side = lambda y, h, t, p, a, c=YEL, q=33: card(1290, y, 560, h, f'<h3 style="font-size:44px;line-height:1.2;color:{c}">{t}</h3><p style="font-size:{q}px;line-height:1.3;margin-top:12px">{p}</p>', a, "padding:28px 38px")
D0, WT = [0, 0, 1750], "Windows · the commands were typed"
say_ = lambda y, h, e, a: f'<div class="bub" style="left:1290px;top:{y}px;font-size:42px;padding:20px 32px" {a}>⌨️ {h}<small>{e}</small></div>'

S.append(f"""<section class="scene" data-scene="live">{SCRCSS}{ch("THE REAL PROGRAM", "See it work on Windows")}
{P.show("live", **W_, keys=[(0, None, 0, "desktop", D0, None), (0, "और वो", 0, "calc", None, None), (0, "सच में", 0, "calc", [60, 60, 560], None), (0, "टाइम टेबल", -.3, "desktop", D0, None), (0, "फ़ोटो", 0, "timetable", None, None), (1, None, .1, "desktop", None, None), (1, "फिर भी", 0, "resume", None, None), (1, "मिल गई", .3, "resume", [0, 0, 960], None), (1, "अंग्रेज़ी नाम", 0, "documents", [400, 180, 800], None)], a=g(0, .05, fx="pop"), title=WT, wide=DW)}
{say_(235, "कैलकुलेटर खोलो", "Open the calculator", g(0, w="कैलकुलेटर", fx="pop"))}{say_(420, "टाइम टेबल दिखाओ", "Show the timetable", g(0, w="टाइम टेबल", fx="pop"))}{say_(605, "मेरा रिज़्यूमे खोलो", "Open my resume", g(1, w="रेज़्यूमे", fx="pop"))}
{tag(1300, 800, "→ resume.pdf", g(1, w="अंग्रेज़ी में", fx="pop"), "b", 46)}{tag(90, 955, "🤔 A Hindi word found an English name. How?", g(1, w="कैसे", fx="pop"), "", 40)}</section>""")

cmd = lambda x, y, w, n, c, t, a, size=36: f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px" {a}><div style="position:absolute;left:-14px;top:-22px;width:74px;height:74px;border-radius:50%;background:{YEL};color:#10253f;font:900 42px/74px Inter;text-align:center;z-index:9">{n}</div><div class="win term" style="position:relative;left:0;top:0;width:{w}px;height:112px"><div class="body" style="font-size:{size}px;line-height:1.5;padding:28px 12px 0 84px;white-space:nowrap">{PS}{c}</div></div><div style="font:600 31px Inter;color:#cfe0f5;margin:8px 0 0 24px">{t}</div></div>'
S.append(f"""<section class="scene" data-scene="install">{ch("TRY IT NOW", "Three commands, no microphone")}
{card(70, 240, 560, 190, two("🐍 Python 3.10 to 3.13", "python.org · free", "font-size:40px", 34), g(0, w="पाइथन", fx="pop"), "padding:46px 40px")}
<div class="gh" style="left:660px;top:240px;width:1190px;height:190px" {g(0, w="गिटहब", fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} pythonforai / projects / <b>jarvis-control</b></div><div style="display:flex;gap:24px;align-items:center;padding:28px 26px;font:700 29px Inter;color:#e6edf3;white-space:nowrap"><span style="background:#238636;border-radius:10px;padding:12px 24px">Code ▾ Download ZIP</span><span {g(0, w="खोलिए", fx="pop")}>→ unzip → <b style="color:{YEL}">projects / jarvis-control</b> → terminal</span></div></div>
{cmd(84, 490, 900, 1, "pip install -r requirements.txt", "one library, for the songs", g(1, w="पहली", fx="pop"))}{cmd(84, 680, 900, 2, "python sample_files.py", "6 practice files, 2 tunes. Yours stay as they are", g(1, w="दूसरी", fx="pop"))}{cmd(84, 870, 900, 3, "python hands.py", "now type a command", g(1, w="तीसरी", fx="pop"))}
{P.show("install", 1040, 490, 810, 340, [(1, "दूसरी", .4, "documents", [400, 180, 800], None)], g(1, w="छह फ़ाइलें", fx="pop"), title="Documents", wide=DW)}
{term(1040, 860, 810, 170, "terminal", [tl('You: <span class="hi">मेरा रिज़्यूमे खोलो</span>', g(1, w="लिखिए"), "ok")], g(1, w="चलाकर", fx="pop"), 38)}</section>""")

why = lambda i, s, ic, t, p, bad, w, w2, c: card(70 + i * 455, 250, 415, 640, f'<div style="display:flex;justify-content:space-between;align-items:center"><div style="width:86px;height:86px;border-radius:50%;background:{c};color:#10253f;font:900 50px/86px Inter;text-align:center">{i + 1}</div><span style="font-size:76px">{ic}</span></div><h3 style="font-size:46px;line-height:1.15;margin-top:26px">{t}</h3><p style="font-size:34px;line-height:1.35;margin-top:16px;color:#dbe6f5">{p}</p><div style="position:absolute;left:30px;right:30px;bottom:34px;border-radius:14px;background:#17304f;color:#eef3fb;font:600 30px/1.35 Inter;padding:22px 24px;box-shadow:inset 0 0 0 2px {c}" {g(s, w=w2, fx="pop")}><b>Why:</b> {bad}</div>', g(s, w=w, fx="pop"), "padding:40px 34px")
S.append(f"""<section class="scene" data-scene="way">{ch("THE WORKFLOW", "Four steps, and why")}
{why(0, 0, "⛔", "Forbidden word?", "delete, send, buy …", "it stops here, before anything else", "पहला", "डिलीट", RED)}{why(1, 0, "✋", "Which hand?", "app, file or song", "each hand knows only its own job", "दूसरा", "किस हाथ", "#7ee7ff")}{why(2, 1, "🔎", "Look it up", "in our own list and folders", "your words never become a command", "तीसरा", "ही ढूँढो", YEL)}{why(3, 1, "✅", "Open, and say so", "or say: not found", "a wrong file is worse", "चौथा", "ग़लत फ़ाइल", GRN)}
{tag(70, 935, "This is the order inside hands.py", g(1, w="क्योंकि", fx="pop"), "b", 38)}</section>""")

S.append(f"""<section class="scene" data-scene="safe">{ch("ONE RULE FIRST", "Jarvis only opens things")}
{card(70, 250, 560, 380, f'<h3 style="font-size:50px;color:{GRN}">✓ He may</h3><p style="font-size:37px;line-height:1.62;margin-top:20px;color:#eef3fb">open an app<br>open a file or folder<br>play a song</p>', g(0, w="खोलेगा", fx="pop"), f"padding:44px 48px;box-shadow:inset 0 0 0 4px {GRN}88")}
{card(660, 250, 560, 380, f'<h3 style="font-size:50px;color:{RED}">✗ He never</h3><p style="font-size:37px;line-height:1.62;margin-top:20px;color:#eef3fb"><span {g(0, w="डिलीट")}>deletes</span><br><span {g(0, w="भेजेगा")}>sends or pays</span><br><span {g(0, w="बंद")}>switches off</span></p>', g(0, w="न कुछ", fx="pop"), "padding:44px 48px;box-shadow:inset 0 0 0 4px #ef444488")}
<div style="position:absolute;left:1545px;top:525px" {g(0, w="डिलीट", fx="pop")}>{bin_(1.6)}</div>{tag(1410, 560, "no string to the bin", g(0, w="बंद करेगा", fx="pop"), "r", 32)}
{card(70, 660, 860, 150, two("👂 He can hear a word wrongly", "Hindi, a cheap microphone, a fan in the room", "font-size:42px", 30), g(1, w="ग़लत सुन", fx="pop"), "padding:28px 40px")}{card(960, 660, 890, 150, two("📺 Somebody on TV can say his name", "and Jarvis would listen to it", "font-size:42px", 30), g(1, w="टीवी", fx="pop"), "padding:28px 40px")}
{bubble(70, 845, "🎙️ पुरानी फ़ाइलें डिलीट करो", "Delete the old files", g(2, .1, fx="pop"), size=44)}{bubble(840, 845, "यह काम मैं आवाज़ से नहीं करता।", "Jarvis: I do not do this by voice", g(3, .1, fx="pop"), True, 44).replace('class="bub j" style="', 'class="bub j" style="box-shadow:0 0 0 5px #ff5a5a,0 30px 80px #000a;')}</section>""")


# 5 ---- apps

S.append(f"""<section class="scene" data-scene="apps">{prog(1)}{ch("HAND 1", "A short list of apps")}
{editor(70, 250, 1200, 380, "hands.py", [("APPS = {                # Windows", g(0, w="लिस्ट")), ('    "कैलकुलेटर": ["calc.exe"],', g(0, w="बाईं")), ('    "नोटपैड":    ["notepad.exe"],', g(0, w="दाईं")), ('    "पेंट":       ["mspaint.exe"],', g(0, w="कमांड")), ("}", g(0, w="कमांड")), ("subprocess.Popen(APPS[app])", g(0, w="चला सकता"))], 28)}
{tag(1300, 262, "left: what you say", g(0, w="बाईं", fx="pop"), "", 34)}{tag(1300, 336, "right: the command", g(0, w="दाईं", fx="pop"), "b", 34)}{card(1300, 420, 550, 210, two("Only these apps", "Mac, Linux: also in the file", f"font-size:46px;color:{YEL}", 31), g(0, w="सिर्फ़ इसी", fx="pop"), "padding:52px 40px")}
<div class="card" style="left:70px;top:660px;width:1200px;height:170px" {g(1, fx="pop")}><div style="position:absolute;left:40px;top:44px;display:flex;align-items:center;gap:26px;font:800 40px Inter;white-space:nowrap"><span style="background:#fff;color:#10253f;border-radius:18px;padding:16px 26px">what you say</span><span style="color:{YEL}" {g(1, w="चुनती")}>chooses →</span><span style="background:{YEL};color:#10253f;border-radius:18px;padding:16px 26px" {g(1, w="लिस्ट", fx="pop")}>a line of the list</span><span {g(1, w="एक ऐप", fx="pop")}>→ app</span></div></div>{tag(110, 806, "Your words are never run as a command", g(1, w="कभी कमांड", fx="pop"), "r", 32)}
{bubble(70, 886, "🎙️ कैलकुलेटर खोलो", "Open the calculator", g(2, .1, fx="pop"), size=44)}{bubble(620, 886, "कैलकुलेटर खोल रहा हूँ।", "Jarvis: opening it", g(3, .1, fx="pop"), True, 44)}{P.show("apps", 1300, 660, 550, 360, [(3, None, 0, "desktop", [60, 60, 700], None), (3, "खोल रहा", 0, "calc", None, None)], g(3, .05, fx="pop"), title="Windows", wide=DW)}</section>""")


# 6 ---- files

S.append(f"""<section class="scene" data-scene="files">{prog(2, (1,))}{ch("HAND 2", "Where he looks, what he opens")}
{"".join(card(70 + i * 300, 250, 280, 250, f'<div style="font-size:104px;line-height:1">📁</div><h3 style="font-size:35px;margin-top:22px">{t}</h3>', g(0, w=w, fx="pop"), "text-align:center;padding:36px 10px") for i, (t, w) in enumerate((("Desktop", "डेस्कटॉप"), ("Documents", "डॉक्यूमेंट्स"), ("Downloads", "डाउनलोड्स"))))}
{card(990, 250, 860, 250, f'<div style="display:flex;gap:16px;flex-wrap:wrap;font:800 38px JB">{"".join(f"<span style=\'background:#58c17c;color:#0c2a17;border-radius:12px;padding:12px 20px\'>{e}</span>" for e in (".pdf", ".jpg", ".xlsx", ".docx", ".txt"))}</div><div style="display:flex;gap:16px;margin-top:22px;font:800 38px JB" {g(0, w="कोई प्रोग्राम", fx="pop")}>{"".join(f"<span style=\'background:#ef4444;color:#fff;border-radius:12px;padding:12px 20px;text-decoration:line-through\'>{e}</span>" for e in (".exe", ".bat", ".py"))}<span style="font:700 32px Inter;color:#dbe6f5;padding:14px 6px">no programs</span></div>', g(0, w="पीडीएफ़", fx="pop"), "padding:36px 40px")}
<div class="card" style="left:70px;top:545px;width:860px;height:300px;text-align:center" {g(1, w="हिंदी", fx="pop")}><p style="font-size:33px;margin-top:34px;color:#9fb3cf">Jarvis hears</p><div class="hi" style="font-weight:800;font-size:128px;line-height:1.35;color:{YEL}">रिज़्यूमे</div></div>
<div class="card" style="left:990px;top:545px;width:860px;height:300px;text-align:center" {g(1, w="अंग्रेज़ी", fx="pop")}><p style="font-size:33px;margin-top:34px;color:#9fb3cf">Your file is called</p><div style="font:800 110px/1.5 JB;color:#7ee7ff">resume.pdf</div></div>
<div style="position:absolute;left:905px;top:632px;width:110px;height:110px;border-radius:50%;background:#ef4444;color:#fff;font:900 84px/104px Inter;text-align:center" {g(1, w="एक भी", fx="pop")}>≠</div>
{tag(70, 890, "Not one letter is the same", g(1, w="एक जैसा", fx="pop"), "r", 46)}</section>""")


# 7 ---- the sound

S.append(f"""<section class="scene" data-scene="sound">{prog(2, (1,))}{ch("THE TRICK", "Match the sound, not the letters")}
<div data-live="jsound" style="position:absolute;left:0;top:0;width:1920px;height:640px">
<div class="card" style="left:70px;top:250px;width:860px;height:370px"><p style="position:absolute;left:44px;top:14px;font-size:31px;color:#9fb3cf">Jarvis hears</p>{"".join(f'<div class="ch hi" data-side="0" data-keep="{k}" style="position:absolute;left:{x}px;top:70px;width:{w}px;text-align:center;font-weight:800;font-size:112px;line-height:1.3;color:{YEL if k else "#7f90ad"}">{c}</div>' for c, k, x, w in (("र", "R", 70, 110), ("ि", "", 178, 90), ("ज़", "S", 270, 140), ("यू", "", 412, 130), ("म", "M", 552, 120), ("े", "", 672, 90)))}</div>
<div class="card" style="left:990px;top:250px;width:860px;height:370px"><p style="position:absolute;left:44px;top:14px;font-size:31px;color:#9fb3cf">Your file</p>{"".join(f'<div class="ch" data-side="1" data-keep="{k}" style="position:absolute;left:{110 + i * 112}px;top:70px;width:110px;text-align:center;font:800 120px/1.3 JB;color:{"#7ee7ff" if k else "#7f90ad"}">{c}</div>' for i, (c, k) in enumerate(zip("resume", ("R", "", "S", "", "M", ""))))}</div>
{"".join(f'<div class="ky" data-side="{s}" data-i="{i}" style="position:absolute;left:{x}px;top:470px;width:120px;height:120px;border-radius:22px;background:{YEL if s == 0 else "#7ee7ff"};color:#10253f;font:900 76px/120px Inter;text-align:center">{c}</div>' for s, xs in ((0, (135, 360, 625)), (1, (1125, 1349, 1573))) for i, (c, x) in enumerate(zip("RSM", xs)))}</div>
<div style="position:absolute;left:905px;top:470px;width:110px;height:110px;border-radius:50%;background:{GRN};color:#0c2a17;font:900 84px/104px Inter;text-align:center" {g(1, w="मिल गई", fx="pop")}>=</div>
{card(70, 660, 860, 160, '<div style="display:flex;align-items:center;gap:22px;font:800 38px Inter;white-space:nowrap"><span class="hi">सेल्स रिपोर्ट</span><span style="color:#58c17c">→</span><span style="font-family:JB;font-size:33px;color:#7ee7ff">Sales_Report_2026.csv</span></div>', g(1, w="सेल्स", fx="pop"), "padding:54px 40px")}{card(990, 660, 860, 160, '<div style="display:flex;align-items:center;gap:22px;font:800 38px Inter;white-space:nowrap"><span class="hi">टाइम टेबल</span><span style="color:#58c17c">→</span><span style="font-family:JB;font-size:33px;color:#7ee7ff">timetable.png</span></div>', g(1, w="टाइम", fx="pop"), "padding:54px 40px")}
<div style="position:absolute;left:70px;top:856px;display:flex;gap:9px">{"".join(f'<i style="width:46px;height:62px;border-radius:10px;background:{"#ef4444" if i in (9, 12) else GRN};color:#0c2a17;font:900 32px/62px Inter;font-style:normal;text-align:center" {g(2, w="छब्बीस", fx="pop", d=i * .05)}>{"✗" if i in (9, 12) else "✓"}</i>' for i in range(26))}</div>
{tag(70, 946, "24 of 26 in the first test", g(2, w="चौबीस", fx="pop"), "", 38)}{tag(640, 946, "2 misses, both repaired", g(2, w="सुधारा", fx="pop"), "g", 38)}<p style="position:absolute;right:70px;top:948px;margin:0;font:500 25px/1.35 Inter;color:#9fb3cf;text-align:right" {g(2, w="कंप्यूटर")}>Two computer voices.<br>Your voice can give other results.</p>{tag(1130, 262, "बिजली ≠ electricity → MEANING in hands.py", g(1, w="बिजली", fx="pop"), "", 30)}</section>""")


# 8 ---- the mistake
word9 = lambda x, w, c, a, b: f'<div class="card" style="left:{x}px;top:470px;width:560px;height:350px;text-align:center" {a}><div class="hi" style="font-weight:800;font-size:98px;line-height:1.3;margin-top:8px;color:#fff">{w}</div><p style="font-size:30px;margin:0;color:#9fb3cf">{c}</p><div style="display:flex;gap:18px;justify-content:center;margin-top:20px" {b}>{"".join(f"<i style=\'width:92px;height:92px;border-radius:18px;background:#ffd43b;color:#10253f;font:900 60px/92px Inter;font-style:normal\'>{k}</i>" for k in "KRD")}</div></div>'

S.append(f"""<section class="scene" data-scene="mistake">{prog(2, (1,))}{ch("OUR MISTAKE", "Why did Jarvis refuse?")}
{bubble(70, 262, "🎙️ एडमिट कार्ड खोलो", "Open the admit card", g(0, w="एडमिट", fx="pop"), size=48)}{bubble(720, 262, "यह काम मैं आवाज़ से नहीं करता।", "Jarvis: I do not do this by voice", g(0, w="मना", fx="pop"), True, 48).replace('class="bub j" style="', 'class="bub j" style="box-shadow:0 0 0 5px #ff5a5a,0 30px 80px #000a;')}
<div style="position:absolute;left:1700px;top:235px;font-size:150px;line-height:1.1" {g(0, w="मज़ेदार", fx="pop")}>😅</div>
{word9(70, "कार्ड", "card", g(1, w="कार्ड", fx="pop"), g(1, w="के, आर", fx="pop"))}{word9(670, "ख़रीदो", "buy it!", g(1, w="ख़रीदो", fx="pop"), g(1, w="आर, डी", fx="pop"))}
{card(1270, 470, 580, 350, f'<div style="font-size:92px;line-height:1">🛒</div><h3 style="font-size:46px;margin-top:22px;color:{RED}">“They want to buy something. No!”</h3>', g(1, w="समझा", fx="pop"), "padding:42px 44px")}
{P.show("mistake", 1270, 470, 580, 350, [(2, None, 0, "admit", [0, 0, 960], None)], g(2, .3, fx="pop"), title="now it opens", wide=DW)}{card(70, 855, 860, 165, two("Names of things: by sound", "card, resume, report", f"font-size:44px;color:{GRN}", 32), g(2, 1.0, fx="pop"), "padding:34px 44px")}{card(960, 855, 890, 165, two("Orders: by letters", "delete, buy, send", f"font-size:44px;color:{YEL}", 32), g(2, w="अक्षर", fx="pop"), "padding:34px 44px")}</section>""")


# 9 ---- songs

S.append(f"""<section class="scene" data-scene="songs">{prog(3, (1, 2))}{ch("HAND 3", "Songs from your own folder")}
<div class="card" style="left:70px;top:250px;width:1060px;height:380px" {g(0, w="म्यूज़िक", fx="pop")}><div data-live="jplay" style="position:absolute;inset:0"><div style="position:absolute;left:46px;top:44px;font:800 44px Inter">🎵 barish.wav</div><div style="position:absolute;left:46px;top:104px;font:600 28px Inter;color:#9fb3cf">Music folder · a tune of our own</div><div style="position:absolute;left:46px;bottom:86px;display:flex;align-items:flex-end;gap:10px;height:150px">{"".join('<i class="br" style="width:22px;height:20px;border-radius:7px;background:linear-gradient(#ffd43b,#f0862e)"></i>' for _ in range(30))}</div><div class="tb" style="position:absolute;left:46px;bottom:44px;height:12px;border-radius:6px;background:{GRN};width:0"></div></div></div>
{card(1160, 250, 690, 175, '<div class="hi" style="font-weight:800;font-size:42px">बारिश वाला गाना चलाओ</div><p style="font-size:31px;margin-top:8px">this song</p>', g(0, w="वही गाना", fx="pop"), "padding:36px 42px")}{card(1160, 455, 690, 175, '<div class="hi" style="font-weight:800;font-size:42px">गाना चलाओ</div><p style="font-size:31px;margin-top:8px">any song</p>', g(0, w="कोई भी", fx="pop"), "padding:36px 42px")}
{card(70, 660, 560, 170, two("🔉 Quiet: 35%", "set in the code", "font-size:44px", 31), g(1, w="धीमी", fx="pop"), "padding:36px 42px")}{card(660, 660, 1190, 170, two("🎧 Use headphones", "or the microphone hears the song, and not you", f"font-size:44px;color:{YEL}", 33), g(1, w="हेडफ़ोन", fx="pop"), "padding:36px 42px")}
{bubble(70, 870, "🎙️ गाना बंद करो", "Stop the song", g(2, .1, fx="pop"), size=44)}{bubble(560, 870, "गाना बंद कर दिया।", "Jarvis: the song is off", g(3, .1, fx="pop"), True, 44)}</section>""")
S.append(f"""<section class="scene" data-scene="your_own">{ch("MAKE IT YOUR OWN", "Copy one line, change it")}
{editor(70, 235, 1780, 220, "hands.py · in APPS: Windows, Mac, Linux", [('"पेंट": (["mspaint.exe"], ["open", "-a", "Preview"], ["drawing"]),', g(0, .1)), ('"क्रोम": (["cmd", "/c", "start", "chrome", "https://docs.python.org/3/"], [], []),', g(0, w="हमने"))], 33)}
{tag(1290, 490, "copy a line, then change it", g(0, w="कॉपी", fx="pop"), "", 40)}{tag(90, 490, "the word that you say", g(0, w="बोलने वाला", fx="pop"), "", 40)}{tag(620, 490, "the command and the address", g(0, w="पता", fx="pop"), "b", 40)}
{P.show("your_own", 70, 575, 1000, 440, [(1, None, 0, "desktop", [0, 0, 1750], None), (1, "और सीधे", 0, "chrome", None, None), (1, "वही वेबसाइट", 0, "chrome", [0, 0, 1500], None)], g(0, w="वेबसाइट", fx="pop"), title=WT, wide=DW)}
<div class="bub" style="left:1120px;top:575px;font-size:44px;padding:20px 34px" {g(1, w="क्रोम खोलो", fx="pop")}>⌨️ क्रोम खोलो<small>Open Chrome</small></div>
{"".join(f'<div style="position:absolute;left:1120px;top:{745 + i * 92}px;width:730px;height:80px;border-radius:16px;background:#192c4b;box-shadow:inset 0 0 0 3px {YEL};font:800 38px/80px Inter;padding-left:34px;box-sizing:border-box" {g(1, w=w, fx="pop")}>{t}</div>' for i, (t, w) in enumerate((("🧾 the billing page of a shop", "बिलिंग"), ("🎓 the link of your class", "क्लास"), ("📌 the app of every day", "रोज़"))))}</section>""")

S.append(f"""<section class="scene" data-scene="join">{prog(4, (1, 2, 3))}{ch("PUT IT TOGETHER", "Three files, one library")}
{"".join(card(70, 250 + i * 118, 620, 104, f'<div style="font:800 37px JB">📄 {t}</div>', g(0, w="तीन फ़ाइलें", fx="pop", d=i * .2), "padding:28px 34px") for i, t in enumerate(("hands.py", "sounds.py", "jarvis_with_hands.py")))}
<svg style="position:absolute;left:705px;top:360px" width="120" height="110" viewBox="0 0 120 110" {g(0, w="फ़ोल्डर", fx="pop")}><path d="M6 55H100M70 20L108 55L70 90" stroke="#ffd43b" stroke-width="15" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="card" style="left:840px;top:250px;width:1010px;height:354px" {g(0, w="पहला जार्विस", fx="pop")}><h3 style="padding:22px 44px 0;font-size:42px">📁 jarvis-hindi</h3><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;padding:16px 44px;font:700 28px JB;color:#9fb3cf">{"".join(f"<span>{t}</span>" for t in ("jarvis.py", "ears.py", "skills.py", "brain.py", "mouth.py", "face.py"))}</div><div style="padding:6px 44px;font:800 30px JB;color:{GRN}" {g(0, w="कॉपी", fx="pop")}>+ hands.py &nbsp; + sounds.py<br>+ jarvis_with_hands.py</div></div>
{term(70, 622, 1780, 214, "In the Jarvis folder", [tl(PS + "pip install pygame-ce", typed(0, w="लाइब्रेरी", n=22)), tl(PS + "python jarvis_with_hands.py", typed(0, w="चलाइए", n=28))], g(0, w="इंस्टॉल", fx="pop"), 36)}
<div style="position:absolute;left:70px;top:862px;display:flex;align-items:center;gap:22px;font:800 37px Inter;white-space:nowrap" {g(1, fx="pop")}><span style="background:#fff;color:#10253f;border-radius:18px;padding:18px 28px">a sentence</span><span style="color:{YEL}">→</span><span style="background:{YEL};color:#10253f;border-radius:18px;padding:18px 28px" {g(1, w="हाथों", fx="pop")}>✋ hands first</span><span style="color:{YEL}" {g(1, w="न हो", fx="pop")}>→</span><span style="background:#2c5480;border-radius:18px;padding:18px 28px" {g(1, w="पुराना जार्विस", fx="pop")}>👂🧠 the old Jarvis</span></div>
{tag(70, 965, "No microphone? python jarvis_with_hands.py --type", g(1, w="लिखकर", fx="pop"), "b", 32)}</section>""")


# 11 ---- the real test
SHOW = [("कैलकुलेटर खोलो", "कैलकुलेटर"), ("नोटपैड खोलो", "नोटपैड"), ("पेंट खोलो", "पेंट"), ("मेरा रिज़्यूमे खोलो", "फ़ाइल"), ("टाइम टेबल दिखाओ", "फ़ाइल"), ("डाउनलोड फ़ोल्डर खोलो", "फ़ोल्डर")]
clean = lambda t: html.escape(t.replace("\u200b", "").split(" - Profile")[0])
HEAR = f'{min(x["hear"] for x in TALK):.0f} to {max(x["hear"] for x in TALK) + .49:.0f} s' if TALK else "2 to 3 s"

S.append(f"""<section class="scene" data-scene="real">{ch("THE HONEST PART", "What works, and what does not")}
{P.show("real", **W_, keys=[(0, None, 0, "notepad", D0, None), (0, "बारह", 0, "paint", None, None), (0, "बारहों", 0, "admit", None, None), (0, "सही काम", 0, "folder", None, None), (0, "डिलीट", 0, "documents", [400, 180, 800], None), (1, None, .3, "delete", D0, None)], a=g(0, .05, fx="pop"), title=WT, wide=DW)}
{card(1290, 235, 560, 220, f'<div style="font:900 104px/1 Inter Display,Inter;letter-spacing:-4px;color:{GRN}">12 / 12</div><p style="font-size:33px;margin-top:14px">typed commands</p>', g(0, w="बारहों", fx="pop"), "padding:34px 40px")}{side(480, 200, "⛔ Delete: refused", "no file was touched", g(0, w="मना", fx="pop"), RED)}{side(705, 230, "🎙️ With your voice", f"{HEAR} to understand, and noise makes mistakes", g(1, w="कुछ सेकंड", fx="pop"))}
{tag(760, 955, "voice test: recordings, no live mic", g(1, w="रिकॉर्ड", fx="pop"), "", 34)}{tag(90, 955, "🔒 So he only opens things", g(1, w="इसीलिए", fx="pop"), "b", 42)}</section>""")

S.append(f"""<section class="scene" data-scene="recap">{ch("WHAT YOU HAVE LEARNT", "You can do this now")}
{"".join(card(70 + i * 600, 240, 570, 230, two(t, p, f"font-size:46px;color:{c}", 33), g(0, w=w, fx="pop"), "padding:52px 44px") for i, (t, p, w, c) in enumerate((("🔒 A safe list", "your words only choose", "सुरक्षित", GRN), ("👂 Match by sound", "रिज़्यूमे = resume", "आवाज़ से", YEL), ("✋ Set the limit first", "then give the power", "हद", "#7ee7ff"))))}
{"".join(P.show("recap", 70 + i * 600, 510, 570, 380, [(0, None, 0, n, z, None)], g(0, w=w, fx="pop"), title=t, wide=DW) for i, (n, z, t, w) in enumerate((("calc", [60, 60, 560], "app", "ऐप"), ("resume", [0, 0, 960], "file", "नाम मिलाना"), ("music", [400, 180, 800], "songs", "ताक़त"))))}
{tag(70, 930, "🎙️ The same thinking fits every voice assistant", g(0, w="हर वॉइस", fx="pop"), "b", 46)}</section>""")
S.append(f"""<section class="scene" data-scene="repo">{ch("THE CODE", "Free on GitHub")}
<div class="gh" style="left:70px;top:250px;width:1060px;height:440px" {g(0, fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} projects / <b>jarvis-control</b></div>{"".join(f'<div class="row" style="font-size:28px;padding:17px 28px" {g(0, w=w) if w else ""}><span>📄 {a}</span><span>{b}</span></div>' for a, b, w in (("hands.py", "apps, files, songs", None), ("sounds.py", "Hindi meets English", None), ("jarvis_with_hands.py", "joins them to Jarvis", None), ("sample_files.py", "practice files, two tunes", "नमूने"), ("tests/", "79 tests", "टेस्ट")))}</div>
{card(1170, 250, 680, 440, '<h3 style="font-size:44px">Tested on</h3><p style="font-size:34px;line-height:1.75;margin-top:18px;color:#eef3fb">✓ Windows, Mac and Linux<br>✓ Python 3.12 and 3.13<br>✓ No key, no bill<br>✓ MIT licence</p>', g(0, w="फ़्री", fx="pop"), "padding:46px 48px")}
{term(70, 725, 1780, 290, "First on the practice files", [tl(PS + "python sample_files.py", typed(0, w="टेस्ट", n=24)), tl(PS + "python hands.py", typed(0, w="लिंक", n=16)), tl('You: <span class="hi">मेरा रिज़्यूमे खोलो</span>', typed(0, w="नमूने", n=18), "ok")], g(0, .3, fx="pop"), 40)}</section>""")
S.append(f"""<section class="scene" data-scene="challenge">{ch("YOUR TURN", "Add your favourite app")}
{editor(110, 260, 1700, 300, "hands.py", [("APPS = {", g(0)), ('    "कैलकुलेटर": (["calc.exe"], ["open", "-a", "Calculator"], ["gnome-calculator"]),', g(0)), ('    "वर्ड": (["cmd", "/c", "start", "", "winword"], ["open", "-a", "Microsoft Word"], ["libreoffice"]),', g(0, w="नई लाइन")), ("}", g(0))], 25)}
{tag(150, 582, "one new line", g(0, w="बस", fx="pop"), "", 40)}{tag(450, 582, "your Hindi word, then the command", g(0, w="बस", fx="pop", d=.4), "b", 40)}
{card(110, 690, 830, 320, '<p style="margin:0;font:600 30px Inter;color:#9fb3cf">💬 Comment</p><h3 style="font-size:54px;margin-top:22px">Which app did you add?</h3>', g(1, w="कौन-सा", fx="pop"), "padding:66px 50px")}{card(980, 690, 830, 320, '<p style="margin:0;font:600 30px Inter;color:#9fb3cf">👂 And</p><h3 style="font-size:54px;margin-top:22px">Did he hear it right the first time?</h3>', g(1, w="पहली बार", fx="pop"), "padding:66px 50px")}</section>""")
S.append(f"""<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:280px;width:1660px;font-size:70px" {g(0, w="ताक़त")}>“Before you give a program power,</div><div class="quote" style="left:130px;top:400px;width:1660px;color:#ffd43b;font-size:70px" {g(0, w="तय")}>decide <span {g(0, w="कभी नहीं")}>what it must never do.”</span></div>
{card(130, 770, 1000, 150, '<p style="margin:0">Ideas for later</p><h3>An assistant that takes bookings by voice</h3>', g(1, .1, fx="pop"), "padding:22px 30px")}<div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div></section>""")

JS = SCRJS + "(function(){" + STAGEJS + """
const cl=(x)=>Math.max(0,Math.min(1,x)),eo=(x)=>1-Math.pow(1-cl(x),3),io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},sm=(a,b,x)=>cl((x-a)/(b-a));
const back=(x)=>{x=cl(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const cam=(K,t)=>{let c=K[0][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];c={};for(const k in A)c[k]=A[k]+(B[k]-A[k])*u;}if(t>=K[K.length-1][0])c=K[K.length-1][1];return c;};
const place=(w,c,t)=>{const q=Math.sin(t*.7)*.5;w.style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+q*.3}deg) rotateY(${c.yaw+q}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;};
const cap=(e,list,at,t,on)=>{let i=0;at.forEach((x,k)=>{if(t>=x)i=k});e.querySelector('b').textContent='0'+(i+1);e.querySelector('span').textContent=list[i];const q=t-at[i];e.style.opacity=on*cl(q/.35);e.style.transform=`translateX(${(1-eo(q/.5))*-30}px)`;};
const V=(x,y,z,d,yaw,pitch)=>({x,y,z,d,yaw,pitch}),X={file:-600,app:0,song:600},K=1.25,RY=-1060;
// down = how far each puppet has come down (0 = above the stage). The strings go from the ring to both hands.
function world(el,t,down,dance,open,ringst){
 let L='';el.querySelectorAll('.pp').forEach((p,i)=>{const k=p.dataset.k,u=down[k],dn=dance[k]||0,x=X[k]+Math.sin(t*1.3+i*2)*10,y=285-(1-u)*1150+Math.sin(t*2.2+i)*6-Math.abs(Math.sin(t*5.2+i))*26*dn,r=Math.sin(t*(1.6+dn*3)+i)*(2+dn*5);
  p.style.transform=`translate3d(${x}px,${y}px,-250px) rotate(${r}deg)`;p.style.opacity=u>.02?1:0;pupLife(p,t,i*1.7,dn);
  if(u>.02){const a=r*Math.PI/180;[-1,1].forEach(s=>{const [ax,ay]=hand(s,t,i*1.7,dn),hx=ax*K,hy=ay*K,wx=x+hx*Math.cos(a)-hy*Math.sin(a),wy=y+hx*Math.sin(a)+hy*Math.cos(a);L+=`<path d="M${s*60+X[k]*.12} ${RY+150}Q${(wx+X[k]*.4)/1.6} ${(RY+wy)/2} ${wx} ${wy}" stroke="#d9f6ff" stroke-width="5" fill="none" opacity=".9"/>`;});}});
 el.querySelector('.strs').innerHTML=L;
 el.querySelectorAll('.cur').forEach(c=>{c.style.transform=`scaleX(${1-.86*open}) skewX(${(c.classList.contains('left')?-1:1)*Math.sin(open*Math.PI)*5}deg)`;});
 el.querySelector('.rr').style.transform=`translate3d(0px,${RY+Math.sin(t*1.2)*10}px,-200px)`;ringLife(el,t,ringst);
 const sd=dance.song||0;el.querySelectorAll('.nt').forEach((n,i)=>{const q=((t*.42+i/6)%1);n.style.transform=`translate3d(${X.song-60+Math.sin(i*2.3+t)*220}px,${150-q*560}px,${-200+i*20}px) rotate(${Math.sin(t*2+i)*16}deg)`;n.style.opacity=sd*Math.sin(q*Math.PI);});}
window.LIVE.jring=function(el,t){ringLife(el,t,'speak');};
window.LIVE.jpup=function(el,t){el.style.transform=`rotate(${Math.sin(t*1.7+el.parentNode.offsetLeft)*2.2}deg)`;el.style.transformOrigin='0 -268px';pupLife(el,t,el.parentNode.offsetLeft,.25);};
window.LIVE.jplay=function(el,t,s){const st=s.steps,off=st[3]+.3,on=t<off?1:Math.max(0,1-(t-off)/.5);el.querySelectorAll('.br').forEach((b,i)=>{b.style.height=(14+on*126*Math.abs(Math.sin(t*(2.1+(i%5)*.5)+i*.9)*Math.sin(i*.4+t*.8)))+'px';});el.querySelector('.tb').style.width=(cl((Math.min(t,off)-st[0])/(st[3]-st[0]+3))*960)+'px';};
window.LIVE.jsound=function(el,t,s){const st=s.steps,L=s.lens,a=st[0]+L[0]*.30,b=st[0]+L[0]*.72,c=st[1]+L[1]*.18;
 el.querySelectorAll('.ch').forEach(e=>{const k=e.dataset.keep,on=e.dataset.side==='0'?a:c-.5;if(!k){const u=sm(on,on+.7,t);e.style.opacity=1-u*.88;e.style.transform=`translateY(${u*26}px) scale(${1-u*.25})`;}});
 el.querySelectorAll('.ky').forEach(e=>{const at=(e.dataset.side==='0'?b:c)+e.dataset.i*.32,v=back(sm(at,at+.4,t));e.style.opacity=sm(at,at+.15,t);e.style.transform=`translateY(${(1-v)*-90}px)`;});};
window.LIVE.jhook=function(el,t,s){
 const st=s.steps,q=(x)=>el.querySelector(x),e=st[4],op=io(sm(st[1]-.35,st[1]+.8,t));
 const f=back(sm(st[1]+.2,st[1]+1.1,t)),so=back(sm(st[3]+.1,st[3]+1,t)),ap=back(sm(e+.5,e+1.3,t));
 const st8=t<st[1]-.5?'listen':t<st[1]?'think':t<st[2]-.1?'speak':t<st[3]-.4?'listen':t<st[3]?'think':t<e?'speak':'listen';
 const song=sm(st[3]+.9,st[3]+1.4,t);world(el,t,{file:f,song:so,app:ap},{file:song*.6,song,app:sm(e+1.4,e+2,t)*.7},op,st8);
 place(q('.w3'),cam([[0,V(0,-700,-200,230,-10,4)],[st[1]-.5,V(0,-640,-200,360,-4,2)],[st[1]+.9,V(-560,40,-250,-60,-10,-2)],[st[2]-.1,V(-540,60,-250,-140,-5,-2)],[st[2]+.8,V(-60,-420,-250,700,8,3)],[st[3]-.1,V(40,-400,-250,640,5,2)],[st[3]+1,V(560,30,-250,-40,11,-2)],[e-.2,V(560,40,-250,-150,6,-3)],[e+1.6,V(0,-240,-250,1500,-7,-5)],[s.dur+1,V(0,-200,-250,1330,7,-6)]],t),t);
 cap(q('.hcap'),['One sentence','The file','One more','The song','Jarvis has hands now'],[.3,st[1]+.2,st[2]+.1,st[3]+.2,e+.4],t,1-sm(e+3.6,e+4,t));
 el.querySelectorAll('.hchips .chip').forEach((c,i)=>{const at=e+s.lens[4]*[.62,.72,.8][i],v=back(sm(at,at+.4,t));c.style.opacity=sm(at,at+.2,t);c.style.transform=`translateY(${(1-v)*40}px)`;});
};
window.LIVE.jcine=function(el,t,s){
 const st=s.steps,L=s.lens,on=sm(.05,.7,t),q=(x)=>el.querySelector(x);el.style.opacity=on;
 world(el,t,{app:1,file:1,song:1},{app:sm(st[1]+.7,st[1]+1.1,t)*(1-sm(st[2],st[2]+.6,t))*.8,file:sm(st[2]+.6,st[2]+1,t)*(1-sm(st[3],st[3]+.6,t))*.8,song:sm(st[3]+.6,st[3]+1,t)*(1-sm(st[4],st[4]+.6,t))},1,t<st[1]?'listen':t<st[4]?'speak':'no');
 q('.bn').style.transform='translate3d(1010px,470px,-120px)';
 const a=st[1],b=st[2],c=st[3],d=st[4];
 place(q('.w3'),cam([[0,V(0,-1060,-200,-420,-24,-6)],[a-.4,V(0,-980,-200,140,12,8)],[a+.35,V(20,-420,-240,-330,16,12)],[a+1,V(0,130,-250,-240,-8,-3)],[b-.1,V(0,130,-250,-300,-14,-3)],[b+.35,V(-260,-440,-240,-180,-20,8)],[b+.95,V(-600,130,-250,-260,12,-3)],[c-.1,V(-600,130,-250,-320,17,-3)],[c+.4,V(0,-520,-240,120,0,10)],[c+1,V(600,130,-250,-240,-12,-3)],[d-.1,V(600,130,-250,-300,-17,-3)],[d+1.2,V(960,330,-120,-330,-14,-4)],[d+L[4]*.62,V(960,330,-120,-380,-8,-4)],[s.dur+.4,V(0,-230,-250,1420,5,-6)]],t),t);
 const y=back(sm(d+L[4]*.52,d+L[4]*.52+.5,t)),A=q('.nostr');A.style.opacity=sm(d+L[4]*.52,d+L[4]*.52+.2,t);A.style.transform=`scale(${.75+.25*y})`;
 cap(q('.capt'),['Jarvis above, your laptop below','App','File','Song','The bin'],[.3,a,b,c,d+.2],t,on);
};})();
"""

for part_ in S:                                                            # every cue word must really be spoken in its line
    k = re.search(r'data-scene="(\w+)"', part_)[1]
    for t in re.findall(r"<[^>]*data-s=[^>]*>", part_):
        s, w = re.search(r'data-s="(\d+)"', t)[1], re.search(r'data-w="([^"]+)"', t)
        if k != "intro" and (int(s) >= len(SAY[k]) or (w and w[1] not in val(SAY[k][int(s)]))): raise SystemExit(f"{k} line {s}: '{w and w[1]}' is not spoken")
page = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}.brand{{z-index:40}}.ed .body,.term .body,.win,.card h3{{font-variant-ligatures:none;font-feature-settings:"calt" 0,"liga" 0}}.ed .body,.term .body{{font-family:JB,'Noto Sans Devanagari'}}</style></head><body><div class="bgfx"></div>
<div class="brand"><img src="../../assets/brand/logo_v2.png" style="height:56px">Python for <i>AI</i></div>
{"".join(S)}<script>{LIVEJS}{JS}</script></body></html>'''
(HERE / "templates" / "pfa_jarvis_control.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S))
