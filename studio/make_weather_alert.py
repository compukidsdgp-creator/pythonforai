#!/usr/bin/env python3
"""Builds templates/pfa_weather_alert.html: Rain Alert, in the locked Python for AI standard."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "make_tpl.py").read_text(encoding="utf-8")
NS = {"__file__": str(HERE / "make_tpl.py"), "__name__": "shared"}
exec(src[:src.index("S = []")], NS)
exec((HERE / "scenes_v2.py").read_text(encoding="utf-8"), NS)
CSS, TG, ch, g, typed, editor, icon = (NS[k] for k in ("CSS", "TG", "ch", "g", "typed", "editor", "icon"))
INTRO, V2CSS, LIVEJS, HOOK_CSS, yhi, grain = (NS[k] for k in ("INTRO", "V2CSS", "LIVEJS", "HOOK_CSS", "yhi", "grain_dots"))


def prog(on=None, done=()):
    names = ["1 Weather data", "2 Rain times", "3 Dashboard", "4 Telegram", "5 GitHub"]
    return '<div class="prog">' + "".join(
        f'<span class="{"on" if i + 1 == on else "done" if i + 1 in done else ""}">{n}</span>' for i, n in enumerate(names)) + "</div>"


def note(style, attrs="", cls=""):
    return (f'<div class="notif small {cls}" style="{style}" {attrs}><div class="hd"><div class="tg">{TG}</div>Rain Bot · now</div>'
            f'<div class="t">☔ Rain likely in Kolkata</div><div class="b">2 PM to 5 PM: 85% chance. Take an umbrella!</div></div>')


HRS = [("7", 5), ("8", 5), ("9", 10), ("10", 10), ("11", 20), ("12", 25), ("1", 35), ("2", 45), ("3", 70), ("4", 85), ("5", 65), ("6", 30)]


def bars(w, h, attrs=lambda i: "", dark=True, line=True):
    """Chance of rain for the 12 hours ending at each label (sample data)."""
    ink, n = ("#9fb3cf" if dark else "#4b4f5c"), len(HRS)
    st, base = (w - 60) / n, h - 40
    y = lambda v: base - v / 100 * (base - 30)
    out = "".join(f'<g {attrs(i)}><rect class="rb" x="{50 + i * st + 5:.0f}" y="{y(v):.0f}" width="{st - 10:.0f}" height="{base - y(v):.0f}" rx="6" fill="{"#22a7f0" if v >= 60 else "#3b5b8c" if dark else "#a9c4ea"}"/>'
                  f'<text x="{50 + (i + .5) * st:.0f}" y="{y(v) - 8:.0f}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="{h / 19:.0f}" fill="{"#eef3fb" if dark else "#262730"}">{v}</text></g>'
                  f'<text x="{50 + (i + .5) * st:.0f}" y="{h - 10}" text-anchor="middle" font-family="Inter" font-size="{h / 19:.0f}" fill="{ink}">{t}</text>' for i, (t, v) in enumerate(HRS))
    ln = f'<path d="M50 {y(60):.0f}H{w - 10}" stroke="#ffd43b" stroke-width="3" stroke-dasharray="10 8"/><text x="{54}" y="{y(60) - 8:.0f}" font-family="Inter" font-weight="700" font-size="{h / 20:.0f}" fill="#d9a900">60%</text>' if line else ""
    return f'<svg viewBox="0 0 {w} {h}" style="width:100%;height:100%;display:block">{out}{ln}</svg>'


CLOUD = '<svg viewBox="0 0 400 300" style="width:100%;height:100%;display:block"><g class="drops" stroke="#58c7ff" stroke-width="7" stroke-linecap="round">' + "".join(f'<path d="M{95 + i * 42} {205 + (i % 2) * 22}l-10 34"/>' for i in range(6)) + '</g><path d="M105 190a55 55 0 0 1 4-110a80 80 0 0 1 152-12a62 62 0 0 1 36 122z" fill="#dfe9f7"/><path d="M105 190a55 55 0 0 1-40-30q80 26 262-8a62 62 0 0 1-30 38z" fill="#b6c6de"/></svg>'
SERVER = '<svg viewBox="0 0 300 260" style="width:100%;height:100%;display:block">' + "".join(f'<rect x="30" y="{20 + i * 76}" width="240" height="62" rx="12" fill="#1c3a6b" stroke="#4f8dff" stroke-width="3"/><circle class="led" cx="62" cy="{51 + i * 76}" r="9" fill="#58c17c"/><path d="M96 {51 + i * 76}h140" stroke="#4f8dff88" stroke-width="8" stroke-linecap="round"/>' for i in range(3)) + "</svg>"
ARR = '<defs><marker id="%s" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#ffd43b"/></marker></defs>'
S = []

# 1 ---- 3D cold open
S.append(f'''<section class="scene" data-scene="hook">{V2CSS}{HOOK_CSS}
<div class="hk" data-live="whook"><div class="st3"><div class="w3">
<div class="floor" style="transform:translate3d(0,420px,-300px) rotateX(90deg);left:-3200px;top:-1600px"></div>
<div class="ph3 wphone"><div class="scr"><div style="position:absolute;top:80px;width:100%;text-align:center;font:300 100px Inter">6:47</div><div style="position:absolute;top:205px;width:100%;text-align:center;font:500 22px Inter;color:#c8d6ea">Good morning</div>{note("top:290px;left:12px;right:12px;opacity:0")}</div></div>
<div class="node" style="left:-430px;top:-270px;width:860px;height:540px;transform:translate3d(-1450px,0,-360px) rotateY(20deg)"><div class="nt">NEXT 12 HOURS · CHANCE OF RAIN (%)</div><div class="wbars" style="position:absolute;left:24px;right:24px;top:60px;bottom:16px">{bars(810, 460)}</div></div>
<div class="node" style="left:-300px;top:-260px;width:600px;height:520px;transform:translate3d(1450px,0,-360px) rotateY(-20deg)"><div class="nt">GITHUB ACTIONS</div><div style="position:absolute;left:130px;top:80px;width:340px;height:300px">{SERVER}</div><div style="position:absolute;bottom:34px;width:100%;text-align:center;font:800 32px Inter">💻 laptop: off &nbsp;·&nbsp; <span style="color:#58c17c">still running</span></div></div>
</div></div><div class="vig"></div><div class="hcap"><b>01</b><span></span></div>
<div class="hchips"><div class="chip"><span class="ic">🌦</span>Free weather API</div><div class="chip y"><span class="ic">🐍</span>Python</div><div class="chip"><span class="ic">⚙</span>GitHub Actions</div></div>
</div></section>''')
S.append(INTRO)

# 3 ---- plan
cards = [("Weather data", "Free API, no sign-up", "डेटा लाना"), ("Rain times", "From when to when?", "समय निकालना"), ("Streamlit dashboard", "Any city, next 12 hours", "स्ट्रीमलिट"),
         ("Telegram message", "Your own free bot", "टेलीग्राम"), ("GitHub, every morning", "Runs with your laptop off", "गिटहब से")]
S.append(f'''<section class="scene" data-scene="plan">{prog()}{ch("THE PLAN", "What we will build")}
<div class="big" style="left:120px;top:330px" {g(0, fx="pop")}>₹0</div><div class="lbl" style="left:130px;top:560px;font-size:30px" {g(0, w="साइन-अप")}>No sign-up for the weather API</div>
<div class="chip" style="left:120px;top:640px" {g(0, w="गिटहब", fx="pop")}><span class="ic">⌥</span>Full code on GitHub</div><div class="lbl" style="left:130px;top:760px;font:600 24px JB" {g(0, w="डिस्क्रिप्शन")}>link in the description ↓</div>
''' + "".join(f'<div class="card" style="left:{700 + (i % 3) * 400 + (200 if i > 2 else 0)}px;top:{290 + (i // 3) * 330}px;width:370px;height:290px" {g(1, w=w, fx="pop")}><span class="num">{i + 1}</span><h3>{t}</h3><p>{p}</p></div>' for i, (t, p, w) in enumerate(cards)) + "</section>")

# 4 ---- flow
fl = [("⏰", "GitHub Actions", "every morning", 1, "गिटहब"), ("🐍", "Our Python code", "check.py", 1, "पाइथन"), ("🌦", "Open-Meteo", "next 12 hours", 1, "ओपन-मेटियो"), ("☔", "60% or more?", "in any hour", 2, "साठ"), ("📱", "Your phone", "message with times", 2, "मैसेज")]
S.append(f'''<section class="scene" data-scene="flow">{prog()}{ch("HOW IT WORKS", "The whole system in one picture")}
<div class="lbl" style="left:80px;top:300px;font-size:30px" {g(0, w="एक तस्वीर")}>One small chain, every morning ↓</div>
''' + "".join(f'<div class="bx{" y" if i == 3 else ""}" style="left:{76 + i * 368}px;top:410px;width:296px;height:210px" {g(s, w=w, fx="pop")}><span class="e">{e}</span>{t}<small>{sub}</small></div>' for i, (e, t, sub, s, w) in enumerate(fl)) + f'''
<svg class="arr">{ARR % "wa1"}{"".join(f'<path d="M{374 + i * 368} 515H{436 + i * 368}" stroke="#ffd43b" stroke-width="5" fill="none" marker-end="url(#wa1)" stroke-dasharray="64" data-len="64" {g(fl[i + 1][3], w=fl[i + 1][4], fx="draw")}/>' for i in range(4))}</svg>
<div class="card" style="left:300px;top:740px;width:600px;padding:22px 30px" {g(3, fx="pop")}><h3>☀️ No rain likely?</h3><p>Then no message at all</p></div>
<div class="card" style="left:1000px;top:740px;width:600px;padding:22px 30px" {g(3, w="लैपटॉप", fx="pop")}><h3>💻 Laptop: not needed</h3><p>GitHub's computer runs the code</p></div></section>''')

# 5 ---- install
S.append(f'''<section class="scene" data-scene="install">{prog()}{ch("SETUP", "Install two libraries")}
<div class="win term" style="left:120px;top:300px;width:1680px;height:270px"><div class="bar"><i></i><i></i><i></i><span class="nm">Terminal: rain-alert</span></div><div class="body"><span class="cl" {typed(0, w="टर्मिनल", n=32)}><span class="ps">$</span> pip install requests streamlit</span><span class="cl mut" {g(1)}>Successfully installed requests streamlit …</span></div></div>
<div class="card" style="left:120px;top:650px;width:820px;height:220px" {g(1, 0.3, fx="pop")}><div class="k">requests</div><h3 style="margin-top:12px">Gets the weather, sends the message</h3></div>
<div class="card" style="left:980px;top:650px;width:820px;height:220px" {g(1, w="स्ट्रीमलिट", fx="pop")}><div class="k">streamlit</div><h3 style="margin-top:12px">The dashboard</h3></div></section>''')

# 6 ---- api
api = [("def find_city(name):", typed(1, n=21)), ('    r = requests.get(GEO, params={"name": name, "count": 1}, …)', typed(1, w="शहर का नाम", n=60)), ('    results = r.json().get("results")', typed(1, w="लैटिट्यूड", n=37)), ("    return results[0] if results else None", typed(1, w="लौटाता", n=42)), ("", g(2)),
       ("def get_forecast(lat, lon):", typed(2, n=28)), ("    r = requests.get(API, timeout=15, params={", typed(2, w="इन्हीं", n=46)), ('        "latitude": lat, "longitude": lon,', typed(2, w="इन्हीं", d=0.6, n=42)), ('        "current": "temperature_2m",', typed(2, w="तापमान", n=36)),
       ('        "hourly": "precipitation_probability",', typed(2, w="बारिश", n=46)), ('        "forecast_days": 2, "timezone": "auto"})', typed(2, w="संभावना", n=48)), ("    return r.json()", typed(3, n=20))]
S.append(f'''<section class="scene" data-scene="api">{prog(1)}{ch("PART 1", "Get the weather")}
{editor(60, 260, 1150, 640, "weather.py", api)}<div class="lbl" style="left:70px;top:925px" {g(0, 1.5)}>Full file on GitHub. This is the core of it.</div>
<div class="card" style="left:1250px;top:260px;width:610px;padding:20px 26px" {g(1, w="लैटिट्यूड", fx="pop")}><div class="k">find_city("Kolkata")</div><h3>📍 22.56, 88.36</h3><p>latitude and longitude</p></div>
<div class="win" style="left:1250px;top:460px;width:610px;height:440px" {g(3, w="जेसन", fx="pop")}><div class="bar"><i></i><i></i><i></i><span class="nm">the answer (JSON, shortened)</span></div><div class="json" style="font-size:22px">{{"current": {{"temperature_2m": <span class="nu">24.5</span>}},
 "hourly": {{
  <span {g(3, w="समय")}>"time": [<span class="st">"…T15:00"</span>,
           <span class="st">"…T16:00"</span>, …],</span>
  <span {g(3, w="दूसरी लिस्ट")}>"precipitation_probability":
          [<span class="nu">70</span>, <span class="nu">85</span>, …]</span> }}}}</div></div></section>''')

# 7 ---- mistake
clock = lambda x, t, sub, col, a: f'<div class="card" style="left:{x}px;top:290px;width:520px;height:250px;text-align:center;box-shadow:inset 0 0 0 4px {col}" {a}><p style="margin:0">{sub}</p><div style="font:900 92px \'Inter Display\',Inter;letter-spacing:-3px;margin-top:18px;color:{col}">{t}</div></div>'
fix = [('"hourly": "precipitation_probability",', g(2)), ('"timezone": "auto"', typed(2, w="टाइमज़ोन", n=20))]
off = [("utc = datetime.now(timezone.utc)", typed(3, w="यूटीसी", n=33)), ('utc + timedelta(seconds=utc_offset_seconds)', typed(3, w="ऑफ़सेट", n=52))]
S.append(f'''<section class="scene" data-scene="mistake">{prog(1)}{ch("COMMON MISTAKE", "The wrong time zone")}
{clock(120, "2:30 PM", "Rain in India", "#22a7f0", g(1, w="दोपहर", fx="pop"))}{clock(1280, "9:00 AM", "What the message says", "#ef4444", g(1, w="सुबह नौ", fx="pop"))}
<div class="bx y" style="left:720px;top:330px;width:480px;height:170px" {g(0, w="जीएमटी", fx="pop")}>API default: GMT<small>if you don't set a time zone</small></div><div class="tag" style="left:810px;top:530px;font-size:30px" {g(1, w="साढ़े पाँच", fx="pop")}>India = GMT + 5:30</div>
{editor(120, 620, 800, 240, "weather.py: the fix", fix)}<div class="tag g" style="left:140px;top:890px;font-size:28px" {g(2, w="उसी शहर", fx="pop")}>✓ times in the city's own time zone</div>
{editor(980, 620, 880, 240, "weather.py: what time is it there?", off)}<div class="tag" style="left:1000px;top:890px;font-size:26px;background:#2c4268;color:#cfe0f5" {g(3, fx="pop")}>GitHub's computer runs on UTC</div></section>''')

# 8 ---- windows
rw = [("def rain_windows(data, now, hours=12, limit=60):", typed(0, w="रेन विंडोज़", n=48)), ("    windows = []", typed(0, w="हर घंटे", n=16)), ("    for text, chance in zip(times, chances):", typed(0, w="हर घंटे", d=0.6, n=44)), ("        end = datetime.fromisoformat(text)", typed(1, w="तीन बजे", n=42)), ("        start = end - timedelta(hours=1)", typed(1, w="एक घंटा", n=40)),
      ("        if past or too_far or chance < limit:", typed(2, n=46)), ("            continue", typed(2, w="छोड़", n=20)), ("        if joins_previous_hour:", typed(3, w="जुड़े", n=32)), ("            … # make the last window longer", typed(3, w="एक ही", n=42)), ("        else:", typed(3, w="एक ही", d=0.8, n=13)), ("            windows.append((start, end, chance))", typed(3, w="एक ही", d=1.1, n=48))]
S.append(f'''<section class="scene" data-scene="windows">{prog(2, (1,))}{ch("PART 2", "When will it rain?")}
{editor(60, 260, 960, 590, "weather.py (simplified)", rw)}<div class="lbl" style="left:70px;top:875px" {g(0, 1.5)}>The exact version is on GitHub.</div>
<div class="win" style="left:1060px;top:260px;width:800px;height:440px" {g(0, 0.4, fx="pop")}><div style="padding:16px;height:440px">{bars(770, 408)}</div></div>
<div class="tag b" style="left:1080px;top:720px;font-size:26px" {g(1, w="दो से तीन", fx="pop")}>“3 PM” means 2 PM to 3 PM</div>
<div class="tag" style="left:1080px;top:784px;font-size:26px;background:#2c4268;color:#cfe0f5" {g(2, w="साठ", fx="pop")}>below 60%: skip</div>
<div class="tag g" style="left:1080px;top:860px;font-size:40px;padding:12px 24px" {g(3, w="दो बजे से", fx="pop")}>☔ 2 PM to 5 PM</div></section>''')

# 9 ---- app
ap = [('name = st.text_input("City", "Kolkata")', typed(1, w="शहर", n=41)), ('limit = st.slider("Count it as rain when …", 30, 90, 60, 5)', typed(1, w="स्लाइडर", n=60)), ("", g(1)), ("left, right = st.columns(2)", typed(2, n=29)), ("left.metric(city, temperature)", typed(2, w="तापमान", n=31)), ('right.metric("Next rain", start_time)', typed(2, w="अगली", n=38)), ("st.bar_chart(next_12_hours)", typed(2, w="चार्ट", n=28)), ("", g(3)),
      ("@st.cache_data(ttl=900)", typed(3, w="कैश", n=24)), ("def load(name): …", typed(3, w="कैश", d=0.7, n=18))]
S.append(f'''<section class="scene" data-scene="app">{prog(3, (1, 2))}{ch("PART 3", "Streamlit dashboard")}
{editor(60, 260, 1090, 540, "app.py (simplified)", ap)}
<div class="win term" style="left:60px;top:830px;width:1090px;height:120px" {g(0, w="टर्मिनल", fx="pop")}><div class="body" style="padding:34px 30px"><span class="cl" {typed(0, w="स्ट्रीमलिट रन", n=22)}><span class="ps">$</span> streamlit run app.py</span></div></div>
<div class="win stapp" style="left:1190px;top:260px;width:670px;height:690px" {g(0, 0.8, fx="pop")}><div class="bar" style="background:#e9ecf1;color:#555"><i></i><i></i><i></i><span class="nm" style="color:#555">localhost:8501</span></div><div class="in"><h1 style="font-size:36px">☔ Rain Alert</h1>
<div {g(1, w="शहर")}><div class="stlab">City</div><div class="stbox">Kolkata</div></div><div {g(1, w="स्लाइडर")}><div class="stlab">Count it as rain when the chance is at least (%)</div><div class="sld" style="margin-top:44px"><b style="width:50%"></b><i style="left:50%"></i><em style="left:50%">60</em></div></div>
<div style="display:flex;margin-top:26px"><div style="flex:1" {g(2, w="तापमान")}><div class="stlab" style="margin:0">Kolkata, India</div><b style="font:700 38px Inter">24.5 °C</b></div><div style="flex:1" {g(2, w="अगली")}><div class="stlab" style="margin:0">Next rain</div><b style="font:700 38px Inter">2 PM</b></div></div>
<div style="height:210px;margin-top:14px" {g(2, w="चार्ट", fx="pop")}>{bars(590, 210, dark=False, line=False)}</div></div></div>
<div class="tag" style="left:560px;top:970px;font-size:26px" {g(3, w="पंद्रह", fx="pop")}>900 seconds = 15 minutes in memory</div></section>''')

# 10 ---- bot
ck = [("def main():", typed(2, n=11)), ('    city = find_city(os.environ.get("CITY"))', typed(2, w="शहर ढूँढो", n=44)), ("    data = get_forecast(…)", typed(2, w="मौसम लाओ", n=27)), ("    windows = rain_windows(data, local_now(data))", typed(2, w="बारिश का समय", n=50)), ("    …", typed(2, w="बारिश हो तो", n=5)), ('    send_text(os.environ.get("BOT_TOKEN"), …)', typed(2, w="बारिश हो तो", d=0.4, n=46))]
S.append(f'''<section class="scene" data-scene="bot">{prog(4, (1, 2, 3))}{ch("PART 4", "Send it to Telegram")}
<div class="phone" style="left:120px;top:215px;height:840px"><div class="scr"><div class="notch"></div><div class="chat"><div class="top"><div class="av">BF</div><div>BotFather<small>bot</small></div></div><div class="msgs"><div class="m me" {g(0, w="स्लैश")}>/newbot</div><div class="m me" {g(0, w="नाम")}>Rain Bot</div><div class="m me" {g(0, w="यूज़रनेम")}>my_rain_alert_bot</div><div class="m" {g(0, w="टोकन", fx="pop")}>Done! Use this token to access the HTTP API:<br><span class="tk">7012345678:AAH•••••••••••••••••</span></div></div></div></div></div>
<div class="win br" style="left:620px;top:250px;width:1230px;height:200px" {g(1, w="गेट-अपडेट्स", fx="pop")}><div class="bar"><i></i><i></i><i></i></div><div class="addr"><span>api.telegram.org/bot&lt;TOKEN&gt;/getUpdates</span></div><div class="json" style="padding:20px 30px">"chat": {{<span style="position:relative"><span class="mk" style="left:-8px;right:-8px;top:-2px;--m:0;opacity:var(--m)" {g(1, w="चैट आईडी", fx="mark")}></span>"id": <span class="nu">123456789</span></span>, "type": "private"}}</div></div>
{editor(620, 490, 1230, 380, "check.py (simplified)", ck)}
<div class="tag r" style="left:640px;top:900px;font-size:28px" {g(3, w="कोड में", fx="pop")}>✗ no token in the code</div><div class="tag g" style="left:1010px;top:900px;font-size:28px" {g(3, w="गिटहब सीक्रेट्स", fx="pop")}>🔒 it comes from GitHub Secrets</div></section>''')

# 11 ---- limits
lim = [("🎲", "A chance, not a promise", "Times can be up to half an hour off.", 0, "संभावना", "आधा घंटा"), ("⏳", "GitHub can run late", "Public repos: schedules pause after 60 quiet days.", 1, "देर से", "साठ दिन"), ("🎓", "Free for learning and personal use", "Earning from an app? See Open-Meteo's paid plans.", 2, "फ़्री है", "कमाई")]
S.append(f'''<section class="scene" data-scene="limits">{prog(None, (1, 2, 3, 4))}{ch("GOOD TO KNOW", "What to keep in mind")}
''' + "".join(f'<div class="card" style="left:130px;top:{290 + i * 235}px;width:1660px;height:200px;display:flex;gap:36px;align-items:center" {g(s, w=w, fx="pop")}><div style="font-size:84px">{e}</div><div><h3 style="font-size:42px">{t}</h3><p style="font-size:29px" {g(s, w=w2)}>{p}</p></div></div>' for i, (e, t, p, s, w, w2) in enumerate(lim)) + "</section>")

# 12 ---- cinematic
N = {"gh": (0, 0, 0), "api": (1000, -60, -560), "win": (2050, 0, 0), "tg": (2950, -100, -560), "you": (3850, 0, 0)}


def node(k, w, h, inner, title):
    x, y, z = N[k]
    return f'<div class="node" data-node="{k}" style="left:{-w // 2}px;top:{-h // 2}px;width:{w}px;height:{h}px;transform:translate3d({x}px,{y}px,{z}px)"><div class="nt">{title}</div>{inner}</div>'


pts = " ".join(f"{x + 1200},{z + 1600}" for x, y, z in N.values())
S.append(f'''<section class="scene" data-scene="demo">{V2CSS}{prog(None, (1, 2, 3, 4))}{ch("INSIDE THE SYSTEM", "One morning, from the inside")}
<div class="cine" data-live="wcine"><div class="st3"><div class="w3"><div class="floor"><svg viewBox="0 0 6400 3200"><polyline points="{pts}" fill="none" stroke="#3d7dff55" stroke-width="10" stroke-dasharray="30 26"/><polyline class="prog" points="{pts}" fill="none" stroke="#ffd43b" stroke-width="12" stroke-dasharray="6000" stroke-dashoffset="6000"/></svg></div>
{node("gh", 560, 560, f'<div style="position:absolute;left:120px;top:76px;width:320px;height:280px">{SERVER}</div><div style="position:absolute;bottom:40px;width:100%;text-align:center;font:800 54px Inter">6:47 AM<br><span style="font:600 25px JB;color:#9fc3ff">python check.py</span></div>', "<b>01</b>GITHUB WAKES UP")}
{node("api", 540, 500, f'<div style="position:absolute;left:80px;top:60px;width:380px;height:285px">{CLOUD}</div><div style="position:absolute;bottom:36px;width:100%;text-align:center;font:800 34px Inter">Open-Meteo<br><span class="ans" style="font:600 24px JB;color:#5dffb0">12 hourly chances ✓</span></div>', "<b>02</b>ASK")}
{node("win", 860, 560, f'<div class="wbars" style="position:absolute;left:24px;right:24px;top:60px;height:410px">{bars(812, 410)}</div><div class="join" style="position:absolute;bottom:22px;width:100%;text-align:center;font:800 34px Inter;color:#ffd43b">2 PM to 5 PM</div>', "<b>03</b>FIND THE RAIN")}
{node("tg", 440, 400, f'<div style="position:absolute;left:50%;top:80px;width:160px;height:160px;margin-left:-80px">{icon("telegram", 160)}</div><div style="position:absolute;bottom:34px;width:100%;text-align:center;font:700 27px JB">sendMessage ✓</div>', "<b>04</b>SEND")}
{node("you", 420, 640, f'<div style="position:absolute;left:24px;right:24px;top:64px;bottom:24px;border-radius:34px;background:linear-gradient(170deg,#294b7a,#162a48)"><div style="position:absolute;top:50px;width:100%;text-align:center;font:300 84px Inter">6:47</div>{note("top:200px;left:12px;right:12px;opacity:0")}</div>', "<b>05</b>YOUR PHONE")}
<div class="orb"></div>{'<div class="ghost"></div>' * 7}</div></div><div class="vig"></div>
<svg class="grain" width="2020" height="1180"><defs><pattern id="gr3" width="512" height="512" patternUnits="userSpaceOnUse">{grain}</pattern></defs><rect class="grr" width="2020" height="1180" fill="url(#gr3)"/></svg>
<div class="bars"><i class="bt" style="top:0"></i><i class="bb" style="bottom:0"></i></div><div class="capt"><b>01</b><span></span></div></div></section>''')

# 13 ---- repo
cmds = (("git init", "गिट इनिट"), ("git add .", "गिट ऐड"), ('git commit -m "Rain alert v1"', "गिट कमिट"), ("git branch -M main", "ब्रांच"), ("git remote add origin &lt;repo URL&gt;", "लिंक जोड़िए"), ("git push -u origin main", "गिट पुश"))
S.append(f'''<section class="scene" data-scene="repo">{prog(5, (1, 2, 3, 4))}{ch("PART 5", "Put it on GitHub")}
{editor(70, 260, 760, 220, ".gitignore", [(".streamlit/secrets.toml", typed(0, w="सीक्रेट्स", n=24)), ("__pycache__/", typed(0, w="सीक्रेट्स", d=1.0, n=12))])}
<div class="win term" style="left:70px;top:520px;width:900px;height:420px"><div class="bar"><i></i><i></i><i></i><span class="nm">Terminal</span></div><div class="body" style="font-size:26px;line-height:1.6">{"".join(f'<span class="cl" {typed(1, w=w, n=len(c))}><span class="ps">$</span> {c}</span>' for c, w in cmds)}</div></div>
<div class="gh" style="left:1010px;top:260px;width:840px;height:430px" {g(0, w="ख़ाली", fx="pop")}><div class="hd">{icon("github", 34, "e6edf3")} you / <b>rain-alert</b></div>
<div style="padding:20px 26px;font:600 23px Inter" {g(2)}>⚙ Settings → <span style="color:#58a6ff" {g(2, w="सीक्रेट्स")}>Secrets and variables</span> <span {g(2, w="ऐक्शन्स")}>→ Actions</span></div><div style="padding:0 26px 20px" {g(2, w="ऐक्शन्स")}><span class="btn">New repository secret</span></div>
<div class="row" {g(2, w="बॉट टोकन")}><span>🔒 BOT_TOKEN</span><span>Updated now</span></div><div class="row" {g(2, w="चैट आईडी")}><span>🔒 CHAT_ID</span><span>Updated now</span></div></div>
<div class="win term" style="left:1010px;top:720px;width:840px;height:90px" {g(3, fx="pop")}><div class="body" style="padding:22px 26px;font-size:25px"><span class="cl" {typed(3, w="क्लोन", n=26)}><span class="ps">$</span> git clone &lt;repo URL&gt;</span></div></div>
<div class="gh" style="left:1010px;top:840px;width:400px;height:130px" {g(3, w="सात टेस्ट", fx="pop")}><div class="hd">{icon("githubactions", 30)} Actions</div><div class="row" style="font-family:Inter"><span><span style="color:#3fb950">✓</span> 7 tests passed</span></div></div>
<div class="notif small" style="left:1440px;right:auto;top:840px;width:410px" {g(3, w="टेलीग्राम", fx="pop")}><div class="hd"><div class="tg">{TG}</div>Rain Bot · now</div><div class="t">✅ Rain Alert: tests passed</div></div></section>''')

# 14 ---- schedule
ym = [("on:", typed(0, w="क्रॉन", n=3)), ("  schedule:", typed(0, w="क्रॉन", d=0.3, n=11)), ('    - cron: "17 1 * * *"', typed(0, w="क्रॉन", d=0.6, n=24)), ("  workflow_dispatch:", typed(0, w="क्रॉन", d=1.2, n=20)), ("steps:", typed(2, n=6)), ("  - uses: actions/setup-python@v5", typed(2, 0.3, n=33)), ("  - run: pip install requests", typed(2, 0.9, n=29)), ("  - run: python check.py", typed(2, w="चेक डॉट पाई", n=25)), ("    env:", typed(2, w="शहर का नाम", n=8)), ("      CITY: Kolkata", typed(2, w="शहर का नाम", d=0.2, n=19)),
      ("      BOT_TOKEN: ${{ secrets.BOT_TOKEN }}", typed(2, w="बदल", n=41)), ("      CHAT_ID: ${{ secrets.CHAT_ID }}", typed(2, w="बदल", d=0.5, n=37))]
S.append(f'''<section class="scene" data-scene="schedule">{prog(5, (1, 2, 3, 4))}{ch("PART 5", "Run it every morning, free")}
<div class="win ed" style="left:70px;top:260px;width:1000px;height:680px"><div class="bar"><i></i><i></i><i></i><span class="nm" {g(0, w="वर्कफ़्लोज़")}>.github/workflows/rain.yml</span></div><div class="body" style="padding:26px 0"><div class="code" style="padding-left:34px">{"".join(f'<span class="cl" {a}>{yhi(c)}</span>' for c, a in ym)}</div></div></div>
<div class="card" style="left:1120px;top:260px;width:730px;height:250px" {g(1, fx="pop")}><div class="k">"17 1 * * *"</div><div style="display:flex;align-items:center;gap:26px;margin-top:22px;font:900 54px 'Inter Display',Inter"><span {g(1, w="एक बजकर")}>1:17<small style="display:block;font:600 24px Inter;color:#9fb3cf">UTC</small></span><span style="color:#ffd43b">→</span><span style="color:#ffd43b" {g(1, w="छह बजकर")}>6:47 AM<small style="display:block;font:600 24px Inter;color:#9fb3cf">in India</small></span></div></div>
<div class="tag" style="left:1120px;top:540px;font-size:26px" {g(2, w="कमिट", fx="pop")}>commit and push this file too</div>
<div class="gh" style="left:1120px;top:610px;width:730px;height:170px" {g(3, fx="pop")}><div class="hd">{icon("githubactions", 30)} Actions → Morning rain check</div><div style="padding:26px"><span class="btn" {g(3, w="रन वर्कफ़्लो", fx="pulse")}>Run workflow ▾</span></div></div>
<div class="notif small" style="left:1120px;right:auto;top:810px;width:730px" {g(3, w="टेस्ट मैसेज", fx="pop")}><div class="hd"><div class="tg">{TG}</div>Rain Bot · now</div><div class="t">Test OK: no rain likely in Kolkata in the next 12 hours.</div></div></section>''')

# 15 + 16 ---- challenge, outro
S.append(f'''<section class="scene" data-scene="challenge">{prog(None, (1, 2, 3, 4, 5))}{ch("YOUR TURN", "The challenge")}
<div class="card" style="left:130px;top:330px;width:800px;height:300px" {g(0, w="तेज़ गर्मी", fx="pop")}><span class="num">1</span><h3>Add a heat alert</h3><p>Ask for hourly temperature_2m and warn above a limit you choose.</p></div>
<div class="card" style="left:990px;top:330px;width:800px;height:300px" {g(0, w="दो शहरों", fx="pop")}><span class="num">2</span><h3>Two cities, one message</h3><p>Loop over a list of cities and join the results.</p></div>
<div class="card" style="left:130px;top:700px;width:1660px;padding:24px 30px" {g(1, w="गिटहब लिंक", fx="pop")}><p style="margin:0;font:600 26px Inter;color:#9fb3cf">💬 Comment</p><h3 style="font:600 30px JB;margin-top:10px">Here's my version → github.com/&lt;you&gt;/rain-alert</h3></div></section>''')
S.append(f'''<section class="scene" data-scene="outro">{ch("TEACHER'S TIP", "&nbsp;")}
<div class="quote" style="left:130px;top:320px;width:1660px" {g(0)}>“List the jobs you do by hand every day.</div><div class="quote" style="left:130px;top:480px;width:1660px;color:#ffd43b" {g(0, w="अगला प्रोजेक्ट")}>Your next project is hiding in that list.”</div>
<div class="card" style="left:130px;top:770px;width:1000px;padding:22px 30px" {g(1, w="एक्सेल", fx="pop")}><p style="margin:0">An idea for later</p><h3>An Excel report that updates itself</h3></div><div class="sbtn" style="left:1250px;top:800px" {g(1, w="सब्सक्राइब", fx="pulse")}>▶ Subscribe</div></section>''')

WLIVE = """
(function(){
const cl=(x)=>Math.max(0,Math.min(1,x)),eo=(x)=>1-Math.pow(1-cl(x),3),io=(x)=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},sm=(a,b,x)=>cl((x-a)/(b-a));
const back=(x)=>{x=cl(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const cam=(K,t)=>{let c=K[0][1];for(let i=0;i<K.length-1;i++)if(t>=K[i][0]&&t<K[i+1][0]){const u=io((t-K[i][0])/(K[i+1][0]-K[i][0])),A=K[i][1],B=K[i+1][1];c={};for(const k in A)c[k]=A[k]+(B[k]-A[k])*u;}if(t>=K[K.length-1][0])c=K[K.length-1][1];return c;};
const place=(w,c,t)=>{const s=Math.sin(t*.8)*.8;w.style.transform=`translateZ(${-c.d}px) rotateX(${c.pitch+s*.3}deg) rotateY(${c.yaw+s}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;};
const cap=(e,list,starts,t,on)=>{let i=0;starts.forEach((x,k)=>{if(t>=x)i=k});e.querySelector('b').textContent='0'+(i+1);e.querySelector('span').textContent=list[i];const s=t-starts[i];e.style.opacity=on*cl(s/.35);e.style.transform=`translateX(${(1-eo(s/.5))*-30}px)`;};
const grow=(el,t0,t)=>el.querySelectorAll('g').forEach((g,i)=>{const p=eo(sm(t0+i*.06,t0+i*.06+.5,t));g.style.opacity=p;g.style.transformBox='fill-box';g.style.transformOrigin='50% 100%';g.style.transform=`scaleY(${Math.max(.01,p)})`;});
const drop=(n,t0,t)=>{const p=back(sm(t0,t0+.4,t));n.style.opacity=sm(t0,t0+.15,t);n.style.transform=`translateY(${(1-p)*-90}px)`;};
const leds=(el,t)=>el.querySelectorAll('.led').forEach((l,i)=>l.style.opacity=.35+.65*Math.max(0,Math.sin(t*5-i*1.3)));
window.LIVE.whook=function(el,t,s){
 const st=s.steps,L=s.lens,s1=st[1],tA=s1-.5,tB=s1+L[1]*.36,tC=s1+L[1]*.7;
 const V=(x,z,d,yaw,pitch)=>({x,y:0,z,d,yaw,pitch});
 const K=[[0,V(0,0,700,16,-6)],[1.6,V(0,0,120,5,-3)],[tA,V(0,0,20,-3,-2)],[tA+.9,V(-1450,-360,430,16,-3)],[tB,V(-1450,-360,330,12,-3)],[tB+.9,V(1450,-360,430,-16,-3)],[tC,V(1450,-360,340,-12,-2)],[tC+1.2,V(0,-200,2450,0,-8)],[s.dur+1,V(0,-200,2650,0,-8)]];
 place(el.querySelector('.w3'),cam(K,t),t);
 drop(el.querySelector('.wphone .notif'),1.25,t);grow(el.querySelector('.wbars'),tA+.5,t);leds(el,t);
 const f=Math.max(...[tA+.45,tB+.45,tC+.6].map(x=>1-Math.abs(t-x)/.45),0);el.querySelector('.st3').style.filter=`blur(${(f*4).toFixed(2)}px)`;
 cap(el.querySelector('.hcap'),['A message before you leave home','Python finds the rainy hours','GitHub runs it, even with your laptop off'],[.3,tA+.4,tB+.4],t,1-sm(tC,tC+.4,t));
 el.querySelectorAll('.hchips .chip').forEach((c,i)=>{const at=tC+.9+i*.3,q=back(sm(at,at+.4,t));c.style.opacity=sm(at,at+.2,t);c.style.transform=`translateY(${(1-q)*40}px)`;});
};
window.LIVE.wcine=function(el,t,s){
 const N=""" + json.dumps(N) + """,st=s.steps,L=s.lens,a=st[1],on=sm(.05,.8,t);el.style.opacity=on;
 el.querySelectorAll('.bars i').forEach(b=>b.style.height=118*io(sm(.2,1.2,t))+'px');
 const P=(k,d,yaw,pitch)=>({x:N[k][0],y:N[k][1],z:N[k][2],d,yaw,pitch}),m=st[4]+L[4]*.22;
 const c=cam([[0,P('gh',1500,30,-10)],[a+.7,P('gh',430,12,-5)],[st[2]-.3,P('gh',360,6,-4)],[st[2]+.7,P('api',430,-10,-5)],[st[3]-.3,P('api',340,-4,-3)],[st[3]+.7,P('win',520,10,-5)],[st[4]-.2,P('win',380,2,-3)],[m,P('tg',500,-14,-7)],[m+.8,P('you',500,12,-5)],[st[4]+L[4]+.4,P('you',260,0,-2)]],t);
 place(el.querySelector('.w3'),c,t);
 el.querySelectorAll('.node').forEach(n=>{const p=N[n.dataset.node];n.style.filter=`blur(${Math.min(7,Math.max(0,Math.hypot(p[0]-c.x,p[2]-c.z)-300)/180).toFixed(2)}px)`;});
 const q=(k)=>el.querySelector(`[data-node=${k}]`);leds(el,t);
 q('api').querySelectorAll('.drops path').forEach((d,i)=>{const u=(t*1.6+i*.37)%1;d.style.transform=`translate(${-10*u}px,${40*u}px)`;d.style.opacity=1-u;});
 q('api').querySelector('.ans').style.opacity=sm(st[2]+L[2]*.55,st[2]+L[2]*.65,t);
 grow(q('win').querySelector('.wbars'),st[3]+.4,t);q('win').querySelector('.join').style.opacity=sm(st[3]+L[3]*.65,st[3]+L[3]*.72,t);
 const legs=[['gh','api',st[2]-.3,st[2]+.6],['api','win',st[3]-.3,st[3]+.6],['win','tg',st[4]-.1,m],['tg','you',m,m+.7]];
 const pos=(x)=>{for(const [A,B,t0,t1] of legs)if(x>=t0&&x<=t1){const u=io(sm(t0,t1,x)),p=N[A],r=N[B];return [p[0]+(r[0]-p[0])*u,p[1]+(r[1]-p[1])*u-Math.sin(Math.PI*u)*180,p[2]+(r[2]-p[2])*u+90];}return null;};
 const put=(e,o,op)=>{e.style.opacity=o?op:0;if(o)e.style.transform=`translate3d(${o[0]}px,${o[1]}px,${o[2]}px)`;};
 put(el.querySelector('.orb'),pos(t),1);el.querySelectorAll('.ghost').forEach((g,i)=>put(g,pos(t-(i+1)*.045),.6-i*.08));
 el.querySelector('.floor .prog').style.strokeDashoffset=6000*(1-legs.reduce((v,l)=>v+.25*io(sm(l[2],l[3],t)),0));
 drop(q('you').querySelector('.notif'),m+.8,t);
 cap(el.querySelector('.capt'),['Morning: GitHub starts our code','Ask: what are the next 12 hours like?','Find: rainy hours join into one period','Send: the bot writes to you','Message: before you leave home'],[.3,st[2],st[3],st[4],m+.4],t,on);
 const f=Math.floor(t*25);el.querySelector('.grr').setAttribute('transform',`translate(${-(f*137)%512} ${-(f*91)%512})`);
};})();
"""
page = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}.ed .body,.term .body,.json,.card h3{{font-variant-ligatures:none;font-feature-settings:"calt" 0,"liga" 0}}</style></head><body><div class="bgfx"></div>
<div class="brand"><img src="../../assets/brand/logo_v2.png" style="height:56px">Python for <i>AI</i></div>
{"".join(S)}<script>{LIVEJS}{WLIVE}</script></body></html>'''
(HERE / "templates" / "pfa_weather_alert.html").write_text(page, encoding="utf-8")
print("ok", len(page), "scenes", len(S))
