#!/usr/bin/env python3
"""Builds templates/pfa_weather_alert.html, "Weather App in Python: Rain Alert", version 2: one real film of a Windows screen (studio/film/pfa_weather_alert), VS Code, the real forecast of the day, the practice phone and the public GitHub page.
Look of its own: two clocks that do not agree, and a row of hours with one wet one."""
import re as re_
from pathlib import Path

VID, NAMES = "pfa_weather_alert", ["Ask", "Time", "Repair", "Rain", "Message", "Every day"]
exec((Path(__file__).resolve().parent / "film_page.py").read_text(encoding="utf-8"))
KIT = HERE.parent / "projects/rain-alert/build_it"
FINAL = (KIT / "steps/step5_send.py").read_text(encoding="utf-8").rstrip("\n").split("\n")
assert sum(1 for x in FINAL if x.strip()) == 20
CODE, LONG, ALL = [0, 62, 1330], [0, 62, 1520], [0, 0, 1920]                     # the code, the terminal, the whole screen
GMT, WIN, RG, LOW = "3:00 AM", "8:30 AM", (252, 768, 86, 44), [0, 70, 1920]          # what the program said, what the clock of Windows said, where; the screen with the clock
ONE = lambda h: f"{int(h[:2]) % 12 or 12} {'AM' if int(h[:2]) < 12 else 'PM'}"
CITY = next(e for e in F.log["events"] if e["name"] == "city")

left = lambda sid, keys, a="", more="", h=820: F.show(sid, 0, 0, 1240, h, keys, a, more)
out = lambda sid, keys, a="": F.show(sid, 0, 0, 1240, 420, keys, a, "z-index:7;")                    # the terminal, large
full = lambda sid, keys, a="", more="": F.show(sid, 0, 0, 1920, 1010, keys, a, "z-index:7;" + more)
n1 = lambda y, t, s, w=None, u=None, c=YEL, size=38, d=None: note(y, t, pop(s, w, u, d), c, x=1272, w=616, size=size)


def colour(x):
    """One line of Python in the colours of VS Code."""
    out = []
    for t in re_.findall(r'f?"[^"]*"|\w+|\s+|.', x):
        c = "pS" if t.endswith('"') and len(t) > 1 else "pK" if t in ("import", "from", "for", "in", "if") else "pN" if t.isdigit() else ""
        out.append(f'<i class="{c}">{html.escape(t, quote=False)}</i>' if c else html.escape(t, quote=False))
    return "".join(out)


def listing(name, a, first=0, last=99, more=""):
    """The code of a step, lines first to last, with their real numbers."""
    lines = list(enumerate((KIT / f"steps/step{name}.py").read_text(encoding="utf-8").rstrip("\n").split("\n"), 1))[max(0, first - 1):last]
    now = sorted(p.stem for p in (KIT / "steps").glob("step*.py"))
    i = now.index(f"step{name}")
    old = (KIT / f"steps/{now[i - 1]}.py").read_text(encoding="utf-8").split("\n") if i else None
    new = lambda x: ' class="nw"' if old and x.strip() and x not in old else ""                        # what is new in this step
    return f'<div class="whole py{" small" if len(lines) > 24 else ""}" style="z-index:11;{more}" {a}><div class="ln">{"".join(f"{i}<br>" for i, _ in lines)}</div><div>{"".join(f"<div{new(x)}>{colour(x) or '&nbsp;'}</div>" for _, x in lines)}</div></div>'


typing = lambda sid, name, line, first=0, last=99, more="": listing(name, g(line, d=round(LEN[sid, line] - .3, 2)), first, last, more)       # while the viewer types, the code of the step is on the screen

# ---- the complete flow
FL = flow_.Flow(SAY, {"clock": (230, 250, "⏰", "GitHub", "every morning", "#ff9d6b"), "py": (700, 480, "🐍", "Your Python", "20 lines", YEL), "sky": (230, 720, "🌦️", "Weather", "free, no key", "#7ee7ff"), "send": (1180, 480, "✉️", "send", "a ready file", "#b79bff"), "phone": (1660, 480, "📱", "Your phone", "only when it rains", "#8fb4ff")},
    {"t": ("clock", "py", 0), "a": ("sky", "py", 0), "m": ("py", "send", 0), "f": ("send", "phone", 0)}, size=(320, 185))

# ---- the opening
S.append(scene("hook", full("hook", piece("hook", 0, at("5b: phone") - 2.6, at("5b: phone") + 1.6, ALL, share=(0, .95)) + hold(1, at("5b: phone") + 3, ALL)) + f'<div class="band" style="bottom:110px;right:620px" {pop(0, "छाता", 1)}>☔ It will rain at {ONE(CITY["wet"][0])}</div>' + f'<div class="band" style="bottom:110px;right:620px" {pop(1, "बीस", 2)}>You type it: <b>20 lines</b></div>' +
    f'<div class="clocks" {g(2, d=0)}>' + "".join(f'<div style="border-color:{c}"><small>{n}</small><h3>{t}</h3></div>' for n, t, c in (("It rains at", "2:30 PM", GRN), ("The program says", "9:00 AM", RED))) + f'</div><div class="band" style="border-color:{RED};bottom:110px;z-index:13" {pop(2, "साढ़े")}>5 hours 30 minutes wrong. <b style="color:{RED}">No error</b></div>'))
S.append(INTRO)

need = lambda y, ic, t, p, a: f'<div class="need" style="top:{y}px;z-index:11" {a}><span>{ic}</span><div>{t}<small>{p}</small></div></div>'
S.append(scene("ready", full("ready", piece("ready", 0, at("0: folder") - .5, at("0: folder") + 3, ALL, "ज़िप", share=(0, .2)) + piece("ready", 0, at("0: start"), at("0: ready") + 1, ALL, "स्टार्ट", share=(0, .3)), g(0, w="ज़िप", until=1)) + need(90, "🐍", "Python and VS Code", "free. Python setup: tick “Add python.exe to PATH”", g(0, w="पाइथन", until=1, fx="pop")) +
    note(880, "ZIP: link in the description, then Extract All", g(0, w="ज़िप", until=1, fx="pop"), CYA, x=40, w=900, size=36) + note(880, "start_here.bat. Mac, Linux: sh start_here.sh", g(0, w="स्टार्ट", until=1, fx="pop"), YEL, x=960, w=920, size=36) +
    need(90, "📂", "VS Code: File › Open Folder", "choose build_it", pop(1, "बिल्ड")) + need(330, "✨", "New File: my_rain.py", "empty, you fill it", pop(1, "नई")) + need(570, "🔓", "No account, no key", "weather data: Open-Meteo.com, free", pop(1, "अकाउंट"))))

# ---- step 1
S.append(scene("one", left("one", piece("one", 0, at("1: typing"), at("1: typing") + 7, CODE) + piece("one", 1, at("1: typing") + 7, at("1: typed"), CODE)) + left("one", piece("one", 2, at("1: run") - .6, at("1: seen") + 1, CODE, share=(0, .5)), g(2, d=0), h=1010) +
    n1(60, f"{mono('find(city)')}: a name<br>becomes two numbers", 0, "दो नंबरों", 1, CYA, 42) + n1(60, f"{mono('question')}: what do<br>you want to know?", 1, "सवाल", 2, CYA, 42) + n1(240, f"{mono('requests.get')}: ask<br>over the internet", 1, "रिक्वेस्ट्स", 2, YEL, 42) + n1(420, f"{mono('.json()')}: the answer", 1, "वापस", 2, GRN, 42) +
    n1(60, "Ctrl+S. Terminal:<br>" + mono("python my_rain.py"), 2, "चलाइए", None, CYA, 42) + n1(240, "real, and from now ✓", 2, "असली", None, GRN, 46) + n1(370, "API = a program<br>answers a program", 2, "ए-पी-आई", None, YEL, 42) + listing("1_ask", g(2, d=round(LEN["one", 2] - .3, 2))) + pause("Pause and type", "z-index:13"), 1))

S.append(scene("flow", FL.map("flow", [(0, "पाइथन", ["py"], []), (0, "सेवा", ["sky"], []), (0, "वापस", [], ["a"]), (1, "सेंड", ["send"], ["m"]), (1, "फ़ोन", ["phone"], ["f"]), (1, "गिटहब", ["clock"], ["t"])]), 1))

# ---- step 2 and the mistake
S.append(scene("two", FL.here("sky", "py") + left("two", piece("two", 0, at("2: typing"), at("2: typed"), CODE)) + full("two", piece("two", 1, at("2: run") - .6, at("2: seen") + 1, LOW, share=(0, .4)), g(1, d=0)) + n1(60, f"{mono('data')}: a dictionary", 0, "जवाब", 1, CYA, 42) + n1(300, f"delete:<br>{mono('print(data[...])')}", 0, "हटाइए", 1, RED, 38) + n1(190, f'{mono("[")}{mono(chr(34) + "current" + chr(34) + "][" + chr(34) + "time" + chr(34) + "]")}', 0, "समय", 1, YEL, 34) +
    f'<div class="ring2" style="left:{RG[0]}px;top:{RG[1]}px;width:{RG[2]}px;height:{RG[3]}px" {pop(1, "रात")}></div><div class="ring2" style="left:1806px;top:944px;width:104px;height:62px;border-color:{GRN}" {pop(1, "घड़ी")}></div><div class="band" style="left:640px;right:260px;bottom:330px;font-size:42px" {pop(1, "रात")}>It is 8:37 AM. The program says <b>{GMT}</b></div>' + listing("2_hour", g(1, d=round(LEN["two", 1] - .3, 2))) + pause("Pause and type", "z-index:13"), 2))
S.append(scene("why", f'<div class="clocks" {g(0, d=0)}>' + f'<div style="border-color:{CYA}" {pop(0, "लंदन")}><small>London, GMT</small><h3>{GMT}</h3></div><div style="border-color:{YEL}" {pop(0, "भारत")}><small>India</small><h3>{WIN}</h3></div></div>' + f'<div class="verdict" style="top:600px" {pop(0, "साढ़े")}>India = GMT <b>+ 5 hours 30 minutes</b></div>' +
    f'<div class="clocks" style="z-index:11" {g(1, d=0)}><div style="border-color:{GRN}" {pop(1, "दोपहर")}><small>It rains at</small><h3>2:30 PM</h3></div><div style="border-color:{RED}" {pop(1, "सुबह")}><small>The program says</small><h3>9:00 AM</h3></div></div><div class="verdict" style="top:600px;z-index:12;border-color:{RED}" {pop(1, "एरर")}>No error on the screen. <b style="color:{RED}">You get wet</b></div>', 2))

# ---- step 3
S.append(scene("three", FL.here("py") + left("three", piece("three", 0, at("3: typing"), at("3: typed"), CODE, share=(0, .8))) + full("three", piece("three", 1, at("3: run") - .6, at("3: seen") + 1, LOW, share=(0, .5)), g(1, d=0)) + n1(60, "auto = the time of<br>the city", 0, "ऑटो", 1, GRN, 46) + n1(240, f"ABOVE the line with<br>{mono('requests.get')}", 0, "पहले", 1, YEL, 42) +
    f'<div class="band" style="left:700px;right:330px;bottom:330px;font-size:46px;border-color:{GRN}" {pop(1, "साथ")}>Both clocks agree ✓</div>' + listing("3_time", g(1, d=round(LEN["three", 1] - .3, 2))) + pause("Pause and type", "z-index:13"), 3))

# ---- step 4
H4 = at("4: typing") + (at("4: typed") - at("4: typing")) * .42
S.append(scene("four", FL.here("py") + left("four", piece("four", 0, at("4: typing"), H4, LONG) + piece("four", 1, H4, at("4: typed"), LONG)) + left("four", piece("four", 2, at("4: run") - .6, at("4: seen") + 1, LONG, share=(0, .5)), g(2, d=0), h=1010) + n1(60, "a chance in % for<br>every hour", 0, "संभावना", 1, CYA, 42) + n1(240, f"{mono('wet = []')}: empty", 0, "ख़ाली", 1, YEL, 42) + n1(360, f"{mono('now[:10]')} the day<br>{mono('hour[11:]')} the hour", 0, "ख़ाली", 1, "#7d93b5", 38, 1.2) +
    n1(60, f"1. after {mono('now')}", 1, "अभी के", 2, CYA, 44) + n1(180, "2. today", 1, "आज का", 2, YEL, 44) + n1(300, "3. 60 or more", 1, "साठ", 2, GRN, 44) + n1(440, "13:00 means<br>from 12 to 1 PM", 1, "साठ", 2, "#7d93b5", 38, 1.4) + n1(60, f"{mono('Rain: []')}<br>no rain today ✓", 2, "ख़ाली", None, GRN, 48) + listing("4_rain", g(2, d=round(LEN["four", 2] - .3, 2))) + pause("Pause and type", "z-index:13"), 4))

# ---- step 5
S.append(scene("five", FL.here("send", "phone") + left("five", piece("five", 0, at("5: typing"), at("5: typed"), LONG, share=(0, .7)) + piece("five", 0, at("5: run") - .4, at("5: seen") + 1, LONG, share=(.7, 1)) + piece("five", 1, at("5b: typing"), at("5b: typed"), LONG), h=1010) + full("five", piece("five", 2, at("5b: phone") - 2.4, at("5b: phone") + 4, ALL), g(2, d=0)) +
    n1(60, f"{mono('if wet:')}<br>is something in the list?", 0, "अगर", 1, CYA, 40) + n1(230, f"{mono('wet[0]')}: the first hour", 0, "पहले", 1, YEL, 42) + n1(350, f"at the top:<br>{mono('from send import send')}", 0, "सेंड", 1, "#7d93b5", 36) + n1(500, "dry day: silent", 0, "चुप", 1, GRN, 46) + n1(620, f"delete:<br>{mono('print(')}{mono(chr(34) + 'Rain:' + chr(34) + ', wet)')}", 0, "जगह", 1, RED, 38) +
    n1(60, "Where does it rain now?<br>Look at a weather map", 1, "शहर", 2, CYA, 40) + n1(230, f"today: {CITY['city']}", 1, "बारिश", 2, GRN, 46) + note(880, "Practice phone: a window. With a bot: real Telegram", pop(2, "प्रैक्टिस"), YEL, x=60, w=1120, size=38) + listing("5_send", g(2, d=round(LEN["five", 2] - .3, 2))) + pause("Pause and type", "z-index:13"), 5))

S.append(scene("check", FL.here("py") + left("check", piece("check", 0, at("c: run") - .2, at("c: result") + .5, [0, 50, 1120]) + hold(1, at("c: result") + 3, None), h=1010) + n1(60, mono("python check_me.py"), 0, "चेक", None, YEL, 46) + n1(190, "an invented sky:<br>dry, and wet", 0, "नक़ली", None, CYA, 42) +
    n1(400, "6 of 7: your alert<br>is right", 1, "छह", None, GRN, 50) + n1(620, "7 = your challenge", 1, "सातवाँ", None, YEL, 46), 5))

# ---- step 6: GitHub
st = lambda i, t, p, a: f'<div class="tick" style="left:1150px;top:{60 + i * 158}px;font-size:40px;z-index:9;border:4px solid #2c4570" {a}><b>{i + 1}</b>{t}<small style="display:block;font:600 30px Inter;color:#b7c7de;margin:6px 0 0 50px">{p}</small></div>'
S.append(scene("six", FL.here("clock") + F.show("six", 0, 0, 1120, 1010, piece("six", 0, at("6a: typing"), at("6a: typed"), [0, 62, 1120], share=(0, .4)) + piece("six", 0, at("6: file") - .5, at("6: file") + 7, [0, 62, 1120], share=(.4, 1)) + hold(2, at("6: file") + 7, [0, 62, 1120])) + F.show("six", 0, 0, 1120, 1010, hold(1, at("6: page") + 4, [430, 190, 1020]), g(1, w="निशान", until=2), "z-index:8;") + n1(60, f"your own city again:<br>{mono('city = ')}{mono(chr(34) + 'Kolkata' + chr(34))}", 0, "शहर", 1, GRN, 38) + n1(220, "GitHub and Telegram:<br>only for this step", 0, "अकाउंट", 1, CYA, 38) + n1(380, "rain.yml: when, and what", 0, "रेन", 1, YEL, 42) +
    st(0, "New repository, upload", "my_rain.py, places.py, send.py", g(1, d=.2, until=2, fx="pop")) + st(1, ".github/workflows/rain.yml", "Create new file, paste the text", pop(1, "वर्कफ़्लोज़", 2)) + st(2, "Settings › Secrets › Actions", "BOT_TOKEN and CHAT_ID", pop(1, "सीक्रेट्स", 2)) + st(3, "Actions › Run workflow", "green tick: the program ran. Test the message with a rainy city", pop(1, "दबाइए", 2)) +
    n1(60, f"{mono('17 1 * * *')}", 2, "जी-एम-टी", None, CYA, 60) + n1(220, "1:17 GMT<br>= 6:47 AM in India", 2, "एक बजकर", None, GRN, 46) + n1(420, "Its clock can be HOURS late.<br>On time: our bell video,<br>cron-job.org", 2, "देर", None, YEL, 42) + pause("Pause, read it", "z-index:13"), 6))

bug = lambda i, err, fix, a: f'<div class="bug" style="top:{235 + i * 146}px" {a}><b>{i + 1}</b><code>{err}</code><p>{fix}</p></div>'
S.append(scene("help", ch("IF IT DOES NOT WORK", "Five problems, five repairs") + bug(0, "5:30 hours wrong", "<u>timezone</u> is missing, or stands below requests.get", pop(0, d=.3)) + bug(1, "KeyError: 'hourly'", 'the line <u>question["hourly"]</u> is missing', pop(0, d=.9)) + bug(2, "There is no place ...", "the city <u>in English</u>, without the country", pop(0, d=1.5)) +
    bug(3, "No internet ...", "wait a minute. Some networks block it", pop(0, d=2.1)) + bug(4, "No rain today", "this is right. Test with <u>a rainy city</u>", pop(0, d=2.7)) + pause("Pause, take a screenshot", "bottom:auto;right:60px;top:26px"), 6))

# ---- one rainy morning, from the inside
S.append(scene("run", FL.run("run", [(0, "गिटहब", "t", "in the morning", "awake"), (1, "संभावना", "a", CITY["city"] + ", 168 hours", "a chance for each"), (1, "पुराने", "a", "not before now", "only today"), (1, "गीला", "a", f"{ONE(CITY['wet'][0])}: {CITY['chances'][0]}%", f"wet[0] = {CITY['wet'][0]}"), (2, "सेंड", "m", "Take an umbrella!", "on its way"), (2, "फ़ोन", "f", "Take an umbrella!", "☔ " + ONE(CITY["wet"][0]))], head="One rainy morning, from the inside"), 6))

card = lambda i, ic, t, p, a: f'<div class="sc" style="top:{270 + i * 210}px" {a}><em>{ic}</em><div><h3>{t}</h3><p>→ {p}</p></div></div>'
S.append(scene("own", ch("NOT ONLY RAIN", "Change the word (two places), the number, the message") + card(0, "🥵", "apparent_temperature", "how hot does it feel? More than 42: drink, stay inside", pop(0, "एपेरेंट")) + card(1, "☀️", "uv_index", "how strong is the sun? More than 7: a hat", pop(0, "यू-वी")) + card(2, "🌾", "For a farmer, a match, the clothes outside", "who in your family needs this message?", pop(1, "किसान")), 6))
S.append(scene("challenge", f'<div class="csv"><small>the message now</small><pre>Take an umbrella! Rain in {CITY["city"]} at {CITY["wet"][0]}</pre></div><div class="csv" style="top:330px;border-color:{YEL}" {pop(0, "सारे")}><small>your message</small><pre>Rain in {CITY["city"]}: <b>{", ".join(CITY["wet"][:3])}</b></pre></div>' +
    f'<div class="verdict" style="top:620px" {pop(0, "जॉइन")}><b>{html.escape(chr(34) + ", " + chr(34) + ".join(wet)")}</b> makes one text from the list</div>' + pause("Your turn", "z-index:13;bottom:90px"), 6))
S.append(scene("outro", f'<div class="end1" {pop(0, u=1)}>Good programs know silence<small>They speak at the right time</small></div>' +
    f'<div class="road" {pop(1)}><div class="stn ok"><b>🌧️</b><h3>Rain alert</h3><p>a message before it rains</p></div><svg width="150" height="60" viewBox="0 0 150 60"><path d="M6 30H132M108 8L134 30L108 52" stroke="{YEL}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="stn"><b>📸</b><h3>Person alert</h3><p>a camera that tells you</p></div></div>', 6))

finish(f"""
.clocks{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10}}.clocks>div{{position:absolute;top:130px;left:110px;width:810px;height:400px;box-sizing:border-box;border:7px solid;border-radius:36px;background:#142746;text-align:center;padding-top:56px}}.clocks>div+div{{left:1000px}}.clocks small{{font:700 50px Inter;color:#b7c7de}}.clocks h3{{font:900 150px/1.5 'Inter Display',Inter}}
.ring2{{position:absolute;border:7px solid {RED};border-radius:16px;box-shadow:0 0 0 2000px #0000;z-index:8}}
.whole.py .nw{{background:#58c17c2e;box-shadow:-14px 0 0 #58c17c,14px 0 0 #58c17c2e}}
.pc{{position:absolute;left:60px;right:60px;top:760px;text-align:center;background:#10203af5;border:4px solid {GRN};border-radius:30px;padding:22px;font:700 48px Inter;z-index:12}}
.office{{position:absolute;left:40px;bottom:96px;z-index:12;background:#10203af5;border:4px solid {GRN};border-radius:99px;padding:12px 34px;font:700 36px Inter}}
.band{{position:absolute;left:160px;right:160px;bottom:70px;z-index:12;background:#10203af8;border:6px solid {YEL};border-radius:30px;padding:24px;text-align:center;font:700 54px/1.3 Inter}}.band b{{color:{YEL}}}
.job{{position:absolute;left:120px;width:800px;height:130px;box-sizing:border-box;border:5px solid #2c4570;border-radius:28px;background:#142746;display:flex;align-items:center;gap:34px;padding:0 40px;font:800 54px Inter}}.job span{{font-size:70px}}
.learn{{position:absolute;left:1040px;top:260px;width:760px;height:450px;box-sizing:border-box;border:7px solid {YEL};border-radius:36px;background:#142746;text-align:center;font:800 60px Inter;padding-top:40px}}.learn em{{display:block;font:normal 210px Inter;line-height:1.15}}
.duo{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10}}.duo>div{{position:absolute;top:80px;width:760px;height:620px;box-sizing:border-box;border:7px solid {YEL};border-radius:40px;background:#142746;text-align:center;padding-top:20px;left:140px}}.duo>div+div{{left:1020px}}.duo em{{font:normal 150px Inter;line-height:1.2}}.duo h3{{font:800 72px Inter}}.duo p{{font:600 50px Inter;color:#dbe6f5;margin:10px 0 24px}}.duo code{{font:700 64px JB;color:{YEL};font-variant-ligatures:none}}.duo>b{{position:absolute;left:0;right:0;top:760px;text-align:center;font:800 72px Inter;color:{GRN}}}
.whole.py{{width:1262px!important;font-size:27px!important;line-height:40px!important;padding:36px 50px!important}}.whole.py.small{{font-size:27px!important;line-height:29px!important;padding:22px 50px!important}}.whole.py i{{font-style:normal}}.pS{{color:#ce9178}}.pK{{color:#c586c0}}.pN{{color:#b5cea8}}
.shut{{position:absolute;left:200px;top:180px;width:1520px;box-sizing:border-box;background:#142746;border:6px solid {YEL};border-radius:36px;padding:40px 70px;font:800 74px/1.9 Inter;z-index:10}}.shut b{{display:inline-grid;place-items:center;width:100px;height:100px;border-radius:50%;background:{YEL};color:{INK};margin-right:40px;line-height:1}}
.nn{{position:absolute;left:1272px;top:190px;width:616px;box-sizing:border-box;background:#0d1a2e;border:5px solid {YEL};border-radius:26px;padding:16px 30px;z-index:8}}.nn p{{font:700 46px/2 JB;font-variant-ligatures:none;white-space:nowrap}}.nn u{{text-decoration:none;color:#b7c7de;font:600 36px Inter;display:inline-block;width:180px}}.nn b{{color:{YEL}}}
.read{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10}}.read pre{{position:absolute;left:90px;right:90px;top:150px;text-align:center;background:#181818;border-radius:30px;padding:50px 0;font:700 72px JB;font-variant-ligatures:none}}.read pre b{{color:{YEL}}}.read pre i{{color:{CYA};font-style:normal}}.read pre u{{color:{GRN};text-decoration:none}}.read div{{position:absolute;top:470px;width:560px;height:280px;box-sizing:border-box;border:6px solid;border-radius:32px;background:#142746;text-align:center;font:800 56px/1.2 Inter;padding:50px 20px}}.read small{{display:block;font:600 42px Inter;color:#dbe6f5;margin-top:20px}}
.cols{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10}}.col{{position:absolute;top:50px;width:760px;height:560px;left:140px;box-sizing:border-box;border:7px solid;border-radius:30px;background:#fff;color:#17231f;overflow:hidden}}.col.r{{left:1020px;text-align:right}}.col small{{display:block;text-align:center;background:#142746;color:#fff;font:700 46px Inter;padding:18px}}.col p{{font:600 110px/1.35 Calibri,Carlito,Inter;border-bottom:3px solid #cfd6d1;padding:0 24px}}
.verdict{{position:absolute;left:260px;right:260px;top:680px;border:5px solid {YEL};border-radius:28px;background:#142746;text-align:center;font:700 54px Inter;padding:22px;z-index:11}}.verdict b{{color:{YEL}}}
.two2{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10}}.two2>div{{position:absolute;left:110px;top:90px;width:810px;height:600px;box-sizing:border-box;border:7px solid;border-radius:36px;background:#142746;text-align:center;padding-top:50px}}.two2>div+div{{left:1000px}}.two2 pre{{font:700 52px JB;color:#ce9178;font-variant-ligatures:none}}.two2 h3{{font:900 160px/1.6 'Inter Display',Inter}}.two2 p{{font:700 50px Inter;color:#dbe6f5}}.two2>b{{position:absolute;left:0;right:0;top:770px;text-align:center;font:800 64px Inter;color:{YEL}}}
.csv{{position:absolute;left:120px;right:120px;top:70px;background:#0d1a2e;border:5px solid #2c4570;border-radius:30px;padding:30px 50px}}.csv small{{font:700 42px Inter;color:#b7c7de}}.csv pre{{font:600 52px/1.5 JB;margin-top:14px;font-variant-ligatures:none}}.csv b{{color:{YEL}}}
.code7{{position:absolute;left:1272px;top:60px;width:616px;box-sizing:border-box;background:#0d1a2e;border:5px solid {YEL};border-radius:26px;padding:24px 30px;z-index:7}}.code7 small{{display:block;font:700 36px/1.4 Inter;color:#dbe6f5}}.code7 pre{{font:600 32px/1.7 JB;margin:16px 0;font-variant-ligatures:none}}.code7 i{{color:{YEL};font-style:normal}}.code7 b{{display:block;font:900 70px Inter;color:{YEL};margin-top:20px}}
.sc{{position:absolute;left:120px;width:1680px;height:180px;box-sizing:border-box;background:#142746;border:4px solid #2c4570;border-radius:26px;display:flex;align-items:center;gap:36px;padding:0 40px}}.sc em{{font:normal 84px Inter}}.sc h3{{font:800 52px Inter}}.sc p{{font:600 44px Inter;color:#b7c7de}}
.note{{z-index:8}}
.dates{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10}}.dates pre{{position:absolute;left:0;right:0;top:70px;text-align:center;font:800 170px JB;color:{YEL};font-variant-ligatures:none}}.half{{position:absolute;top:370px;width:810px;height:440px;box-sizing:border-box;border:7px solid;border-radius:36px;background:#142746;text-align:center;padding-top:36px}}.half small{{font:700 46px Inter;color:#b7c7de}}.half h3{{font:900 104px/1.5 'Inter Display',Inter}}.half p{{font:700 50px JB;color:#dbe6f5}}
.err{{position:absolute;left:1272px;top:60px;width:616px;box-sizing:border-box;background:#3a1720;border:5px solid {RED};border-radius:24px;padding:20px 26px;font:700 36px/1.35 JB;color:#ffd7d7;font-variant-ligatures:none;z-index:9}}""")
