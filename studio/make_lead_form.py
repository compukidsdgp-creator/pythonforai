#!/usr/bin/env python3
"""Builds templates/pfa_lead_form.html, "Enquiry desk for a shop", version 2: one real film of a Windows screen (studio/film/pfa_lead_form), the code on the left, the real page on the right.
Look of its own: a stopwatch that counts while the customer waits."""
import re as re_
from pathlib import Path

VID, NAMES = "pfa_lead_form", ["A form", "Save it", "AI reads", "Answer first", "The board", "You decide"]
exec((Path(__file__).resolve().parent / "film_page.py").read_text(encoding="utf-8"))
KIT = HERE.parent / "projects/lead-desk/build_it"
ALL, CODE, PAGE, TERM = [0, 0, 1920], [0, 62, 1195], [1200, 85, 720], [0, 700, 1000]

left = lambda sid, keys, a="", more="", h=820: F.show(sid, 0, 0, 1240, h, keys, a, more)
full = lambda sid, keys, a="", more="": F.show(sid, 0, 0, 1920, 1010, keys, a, "z-index:7;" + more)
n1 = lambda y, t, s, w=None, u=None, c=YEL, size=40, d=None: note(y, t, pop(s, w, u, d), c, x=1272, w=616, size=size)          # beside the code
n0 = lambda y, t, s, w=None, u=None, c=YEL, size=44, d=None, w_=1080: note(y, t, pop(s, w, u, d), c, x=60, w=w_, size=size)     # over the code, beside the page


def colour(x):
    """One line of Python in the colours of VS Code."""
    out = []
    for t in re_.findall(r'f?"[^"]*"|\w+|\s+|.', x):
        c = "pS" if t.endswith('"') and len(t) > 1 else "pK" if t in ("import", "from", "for", "in", "if", "not", "return", "def", "or", "None", "while", "else", "elif") else "pN" if t.isdigit() else ""
        out.append(f'<i class="{c}">{html.escape(t, quote=False)}</i>' if c else html.escape(t, quote=False))
    return "".join(out)


def listing(file, a, old=None, first=0, last=99, more="", mark=""):
    """The code of a step with its real line numbers. Green: new since the file old."""
    lines = list(enumerate((KIT / file).read_text(encoding="utf-8").rstrip("\n").split("\n"), 1))[max(0, first - 1):last]
    was = (KIT / old).read_text(encoding="utf-8").split("\n") if old else None
    new = lambda x: ' class="nw"' if was is not None and x.strip() and (x not in was or (mark and mark in x)) else ""
    small = len(lines) > 22
    px = min(30 if small else 33, int(1700 / (.6 * max(len(x) for _, x in lines))))           # the longest line must fit
    return f'<div class="whole py{" small" if small else ""}" style="z-index:11;--px:{px}px;{more}" {a}><div class="ln">{"".join(f"{i}<br>" for i, _ in lines)}</div><div>{"".join(f"<div{new(x)}>{colour(x) or "&nbsp;"}</div>" for _, x in lines)}</div></div>'


typing = lambda sid, line, file, old=None, **k: listing(file, g(line, d=round(LEN[sid, line] - .3, 2)), old, more="width:1920px!important", **k)


def PT_(file):
    """The box "Pause and type" in the first corner on the right where no line of this step stands."""
    x = (HERE.parent / KIT / file).read_text(encoding="utf-8").rstrip("\n").split("\n")
    top, high, px = (18, 34, 30) if len(x) > 22 else (26, 39, 33)
    px = min(px, int(1700 / (.6 * max(map(len, x)))))
    for y in range(780, 30, -10):
        if all(150 + .6 * px * len(t) < 1240 for i, t in enumerate(x) if y - high < top + i * high < y + 180):
            return pause("Pause and type", f"z-index:13;bottom:auto;right:60px;top:{y}px")
    return pause("Pause and type", "z-index:13")
st = lambda n: "steps/" + next(p.name for p in (KIT / "steps").glob(f"step{n}_*.py"))
PT = pause("Pause and type", "z-index:13")
need = lambda y, ic, t, p, a: f'<div class="need" style="top:{y}px;z-index:11" {a}><span>{ic}</span><div>{t}<small>{p}</small></div></div>'
bug = lambda i, err, fix, a: f'<div class="bug" style="top:{235 + i * 146}px" {a}><b>{i + 1}</b><code>{err}</code><p>{fix}</p></div>'
card = lambda i, ic, t, p, a: f'<div class="sc" style="top:{270 + i * 210}px" {a}><em>{ic}</em><div><h3>{t}</h3><p>→ {p}</p></div></div>'

SLOW, FAST = (next(e["seconds"] for e in F.log["events"] if e["name"] == f"{k}: answer") for k in ("3", "4"))
FL = flow_.Flow(SAY, {"you": (200, 300, "🙋", "Customer", "writes", YEL), "form": (600, 300, "📝", "The form", "my_form.py", "#8fb4ff"), "file": (600, 760, "🗂️", "enquiries.csv", "nothing is lost", "#7ee7ff"), "ai": (1030, 530, "🤖", "Free AI", "on this computer", "#b79bff"), "phone": (1450, 300, "📱", "The owner", "his phone rings", "#58c17c"), "board": (1450, 760, "📋", "The board", "my_board.py", "#ff9d6b")},
    {"a": ("you", "form", -.15), "s": ("form", "file", 0), "r": ("form", "you", -.15), "t": ("form", "ai", 0), "p": ("ai", "phone", 0), "b": ("ai", "board", 0)}, size=(300, 185))
WAIT = f'<div class="watch" data-live="watch" data-max="{SLOW}" %s><svg viewBox="0 0 200 200" width="330" height="330"><circle cx="100" cy="100" r="86" fill="#142746" stroke="{YEL}" stroke-width="10"/><line class="hd" x1="100" y1="100" x2="100" y2="28" stroke="{RED}" stroke-width="8" stroke-linecap="round"/><circle cx="100" cy="100" r="9" fill="{RED}"/></svg><b>0.0</b><small>seconds</small></div>'
wait = lambda sid, line, share, word=None: piece(sid, line, at("3: send") - .6, at("3: answer") + 1.2, PAGE if sid == "hook" else ALL, word, share=share)

S.append(scene("hook", F.show("hook", 1000, 0, 920, 1010, wait("hook", 0, (0, .97)), g(0, d=0, until=1)) + WAIT % g(0, d=.1, until=1) + full("hook", piece("hook", 1, at("3: typing") - .5, at("3: typed") + .5, CODE), g(1, d=0)) + f'<div class="order" style="left:auto;right:60px;top:60px" {pop(1, "एक लाइन")}>One line is in the <b>wrong place</b></div>'))
S.append(INTRO)
S.append(scene("live", full("live", piece("live", 0, at("a: fill"), at("a: answer") + 1, ALL, share=(0, .96)) + piece("live", 1, at("a: sent") - 1, at("a: phone") + 3, None, share=(0, .5)), g(0, d=0)) + n0(80, "An answer at once ✓", 0, "उसी पल", None, GRN, 56) + n0(210, "hot = call this customer first", 1, "हॉट यानी", None, YEL, 52) + n0(340, "free AI, on this computer", 1, "इसी", None, CYA, 48) + n0(436, "Practice phone. Later: Telegram", 1, "प्रैक्टिस", None, "#7d93b5", 34, w_=760)))
S.append(scene("ready", full("ready", piece("ready", 1, at("0: folder") - .5, at("0: folder") + 3, ALL, share=(0, .45)) + piece("ready", 1, at("0: start"), at("0: ready") + 1, ALL, "स्टार्ट", share=(0, .4)), g(1, d=0, until=2)) + need(90, "🐍", "Python 3.12 and VS Code", "free. In the Python setup tick “Add python.exe to PATH”", g(0, w="पाइथन", until=1, fx="pop")) + need(300, "🦙", "Ollama, from ollama.com", "free. It runs the AI model gemma4:e2b on your computer", g(0, w="ओलामा", until=1, fx="pop")) +
    note(880, "ZIP: link in the description, then Extract All. The model is several GB, only once", g(1, w="ज़िप", until=2, fx="pop"), CYA, x=40, w=1700, size=36) + full("ready", piece("ready", 2, at("1n: run") - 1, at("1n: run") + 3.5, ALL), g(2, d=0)) + note(90, "📂 File › Open Folder: build_it<br>(in this video it is called desk)", pop(2, "बिल्ड"), YEL, x=640, w=1180, size=44) + note(250, f"New File: {mono('my_form.py')}", pop(2, "माय"), CYA, x=640, w=1180, size=44)))

T1, T1E = at("1: typing"), at("1: typed")
S.append(scene("one", left("one", piece("one", 0, T1, T1 + (T1E - T1) * .62, CODE) + piece("one", 1, T1 + (T1E - T1) * .62, T1E, CODE)) + full("one", piece("one", 2, at("1: run") - 1, at("1: run") + 3, ALL, share=(0, .3)) + piece("one", 2, at("1: fill"), at("1: answer") + 2, None, "रवि", share=(0, .5)), g(2, d=0)) + n1(60, f"{mono('streamlit')}<br>makes web pages", 0, "स्ट्रीमलिट", 1, CYA) + n1(240, f"{mono('text_input')}<br>one line", 0, "नाम", 1, YEL) + n1(420, f"{mono('text_area')}<br>a big field", 0, "बड़ा", 1, GRN) + n1(60, f"{mono('if st.button(…)')}<br>when Send is pressed", 1, "इफ़", 2, YEL) +
    n0(330, "Asks for an email? Leave it empty, press Enter", 2, "स्ट्रीमलिट", None, CYA, 42) + n0(440, "Ctrl + S, then Terminal › New Terminal", 2, "सेव", None, CYA, 44) + n0(80, mono("streamlit run my_form.py"), 2, "स्ट्रीमलिट", None, YEL, 46) + n0(200, "Your first form ✓", 2, "पहला फ़ॉर्म", None, GRN, 56) + typing("one", 2, st(1)) + PT_(st(1)), 1))
S.append(scene("flow", FL.map("flow", [(0, "ग्राहक", ["you", "form"], ["a"]), (0, "सेव", ["file"], ["s"]), (0, "जवाब", [], ["r"]), (1, "ए-आई", ["ai"], ["t"]), (1, "फ़ोन", ["phone"], ["p"]), (1, "बोर्ड", ["board"], ["b"])]), 1))
S.append(scene("two", FL.here("form", "file") + left("two", piece("two", 0, at("2: typing"), at("2: typed"), CODE)) + full("two", piece("two", 1, at("2: fill"), at("2: answer") + 1, ALL, share=(0, .55)) + piece("two", 1, at("2: file") - .8, at("2: file") + 5, [0, 30, 1195], "एन्क्वायरीज़", share=(0, .45)), g(1, d=0)) + n1(60, f"{mono('import csv')}<br>a table as a text file", 0, "इम्पोर्ट", 1, CYA) + n1(240, f"{mono('open(…, “a”)')}<br>a = add at the end", 0, "अपेंड", 1, YEL) + n1(420, f"{mono('writerow')}<br>one line: name, need", 0, "एक लाइन", 1, GRN) +
    n0(770, "Save the file, then F5 in the browser", 1, "रिफ़्रेश", None, YEL, 46) + n0(620, "Meera is in the file ✓", 1, "यहाँ है", None, GRN, 56) + typing("two", 1, st(2), st(1)) + PT_(st(2)), 2))
S.append(scene("three", FL.here("form", "ai", "phone") + left("three", piece("three", 0, at("3: typing"), at("3: typed"), CODE)) + full("three", piece("three", 1, at("3: fill"), at("3: send") - .3, ALL) + wait("three", 2, (0, .95)), g(1, d=0)) + n1(60, f"{mono('ai')} and {mono('send')}<br>ready files, only import", 0, "तैयार", 1, CYA) + n1(240, f"{mono('ai.sort(need)')}<br>hot, warm or cold", 0, "सॉर्ट", 1, YEL) + n1(420, f"{mono('send(…)')}<br>to the phone of the owner", 0, "सेंड उसे", 1, GRN) + f'<div class="secs" {pop(2, d=.2)}>{SLOW:.1f} s<small>from the click to the answer</small></div>' + typing("three", 2, st(3), st(2)) + PT_(st(3)), 3))
code = lambda a, cls, lines: f'<div class="ord {cls}" {a}>' + "".join(f'<p class="{c}">{t}</p>' for t, c in lines) + "</div>"
S.append(scene("why", f'<div class="whybg"></div><h2 class="wh">Every line is right. The order is wrong</h2>' + code(g(0, d=.3, fx="pop"), "", [("1. save", "ok"), ("2. the AI thinks", "slow"), ("3. the phone rings", "ok"), ("4. “Thank you, Asha!”", "late")]) + f'<div class="cust" {pop(0, "ग्राहक ए-आई")}>🙋 waits {SLOW:.1f} seconds<br>for something she does not need</div>' + pause("Pause and think", "z-index:13"), 3))
S.append(scene("four", FL.here("form", "you") + left("four", piece("four", 0, at("4: typing"), at("4: typed"), CODE)) + full("four", piece("four", 1, at("4: fill"), at("4: answer") + 1, ALL, share=(0, .45)) + piece("four", 1, at("4: answer") + 1, at("4: phone") + 3, None, "मैसेज", share=(0, .3)) + hold(2, at("4: phone") + 3, ALL), g(1, d=0)) + n1(60, f"{mono('st.success(…)')}<br>moves up, above the AI", 0, "सक्सेस", 1, GRN) + n1(260, "1 save<br>2 answer<br>3 think", 0, "सेव, जवाब", 1, YEL, 54) + n0(80, f"Answer: {FAST:.2f} seconds ✓", 1, "उसी पल", None, GRN, 60) + n0(230, "What can break, comes last", 2, "टूट", None, YEL, 56) + typing("four", 2, st(4), st(3), mark="st.success") + PT_(st(4)), 4))
S.append(scene("five", FL.here("ai", "board") + full("five", piece("five", 0, at("5p: run") - 1, at("5: practice") + 1.5, [0, 500, 1100]), g(0, d=0, until=1)) + left("five", piece("five", 1, at("5: typing"), at("5: typed"), CODE), g(1, d=0, until=2)) + full("five", piece("five", 2, at("5: run") - .5, at("5: sorting"), ALL, share=(0, .3)) + piece("five", 2, at("5: sorting"), at("5: board") + 1, None, "ए-आई", share=(0, .28)) + hold(2, at("5: board") + 3, [1000, 385, 920], "सबसे ऊपर"), g(2, d=0)) + n0(80, "Terminal: + opens a second one", 0, "प्लस", 1, CYA, 46) + n0(200, mono("python practice.py") + "<br>your number may be another one", 0, "प्रैक्टिस", 1, YEL, 46) + n0(380, "New File: " + mono("my_board.py"), 0, "नई फ़ाइल", 1, CYA, 46) + n1(60, f"{mono('for heat in […]')}<br>three rounds", 1, "बाहर", 2, CYA) + n1(240, f"{mono('for name, need in …')}<br>every customer", 1, "अंदर", 2, YEL, 38) + n1(420, f"{mono('== heat')}<br>the same group?", 1, "जगह", 2, GRN) +
    n0(780, f"{mono('streamlit run my_board.py')}<br>in the second terminal", 2, "दूसरे", None, YEL, 46) + typing("five", 2, st(5)) + PT_(st(5)), 5))
S.append(scene("wrong", full("wrong", piece("wrong", 0, at("5x: answer"), at("5x: phone") + 4, ALL), g(0, d=0, until=1)) + f'<div class="stamp" style="left:120px;top:110px" {pop(0, "हॉट कह", 1)}>hot?! “Wrong number sorry”</div>' + f'<div class="grid41" {g(1, d=0)}><h2>30 messages, our answer beside the AI’s</h2><div class="dots">' + "".join(f'<i class="{"b" if k in (4, 9, 13, 18, 23, 27) else ""}"></i>' for k in range(30)) + f'</div><p {pop(1, "चौबीस")}><b>24</b> the same as ours</p><p {pop(1, "छह बार")}><u>6</u> not: cold people, called warm or hot</p><p {pop(1, "ख़रीदार")}>No buyer was missed</p></div>', 5))
S.append(scene("six", FL.here("board") + left("six", piece("six", 0, at("6: typing"), at("6: typed"), CODE)) + full("six", piece("six", 1, at("6: buttons"), at("6: press"), ALL, share=(0, .3)) + piece("six", 1, at("6: press"), at("6: moved") + 3, [1000, 500, 920], share=(.3, .95)), g(1, d=0)) + n1(60, f"{mono('enumerate')}<br>a number for every line", 0, "एन्यूमरेट", 1, CYA) + n1(240, f"{mono('key=i')}<br>every button gets its own key", 0, "अलग", 1, YEL) + n1(420, f"{mono('ai.decide(…)')}<br>the AI cannot change it", 0, "डिसाइड", 1, GRN) + n1(600, f"{mono('st.rerun()')}<br>build the page again", 0, "री-रन", 1, "#7d93b5") + n0(80, "Your click is stronger ✓", 1, "कभी नहीं", None, GRN, 56) + typing("six", 1, st(6), st(5)) + PT_(st(6)), 6))
S.append(scene("check", FL.here("form", "ai") + left("check", piece("check", 0, at("c: run") - .2, at("c: result") + .5, [0, 50, 1100]) + hold(1, at("c: result") + 3, [0, 50, 1100]), h=1010) + n1(60, mono("python check_me.py"), 0, "चेक", None, YEL, 46) + n1(190, "It fills in your form, and looks: who was first, the answer or the AI?", 0, "जवाब", None, CYA, 42) + n1(480, "6 of 7: your desk<br>is right", 1, "छह", None, GRN, 50) + n1(660, "7 = your challenge", 1, "सातवाँ", None, YEL, 46), 6))
S.append(scene("help", ch("IF IT DOES NOT WORK", "Five usual places") + bug(0, "'streamlit' is not recognized", mono("python -m streamlit run my_form.py"), pop(0, "पाँच")) + bug(1, "The page looks old", "Save with <u>Ctrl + S</u>, then F5 in the browser", pop(0, "पुराना")) + bug(2, "Ollama does not answer", "<u>Open the Ollama app</u>, then open the board", pop(0, "ओलामा")) + bug(3, "No such file: enquiries.csv", "Send one enquiry, or " + mono("python practice.py"), pop(0, "खोलिए")) + bug(4, "IndentationError", "Lines inside if, for and with: <u>press Tab</u>", pop(0, "सूची")) + pause("Pause, take a screenshot", "bottom:auto;right:60px;top:26px"), 6))
S.append(scene("run", FL.run("run", [(0, "सेंड", "a", "8 lehengas", "Pooja"), (0, "फ़ाइल", "s", "Pooja, Behen ki …", "1 new line"), (1, "जवाब", "r", "Thank you, Pooja!", f"{FAST:.2f} seconds"), (2, "पढ़ा", "t", "a wedding, a date, 8", "hot"), (2, "फ़ोन", "p", "hot: Pooja", "the phone rings"), (2, "बोर्ड", "b", "hot", "Pooja: hot")], head="One enquiry, from the inside"), 6))
S.append(scene("own", ch("ANOTHER SHOP", "One word, another shop") + f'<pre class="add" {pop(0, "शब्द")}>SHOP = <i>"clothing shop"</i>  →  <b>"sweet shop"</b>   <b>"salon"</b></pre>' + f'<div class="list5">' + "".join(f'<span {pop(1, w)}>{t}</span>' for w, t in (("नंबर", "☎️ phone number"), ("इजाज़त", "✅ permission"), ("एड्रेस", "🌐 a web address"), ("लॉगिन", "🔒 login for the board"), ("बैकअप", "💾 backup every day"))) + "</div>", 6))
S.append(scene("challenge", ch("YOUR TURN", "Nobody wrote a word") + f'<div class="pagebox" {pop(0, "ख़ाली")}><small>What do you need?</small><em></em><b>Send</b></div>' + f'<pre class="add" style="top:720px" {pop(0, "हिंट")}>if st.button(<i>"Send"</i>) <b>? ? ?</b>:</pre>' + pause("Your turn", "z-index:13;bottom:auto;right:60px;top:40px"), 6))
S.append(scene("outro", f'<div class="end1" {pop(0, u=1)}>First answer. Then think.<small>Right in the code, and right in the shop</small></div>' + f'<div class="road" {pop(1)}><div class="stn ok"><b>📝</b><h3>The enquiry desk</h3><p>saves, answers, sorts</p></div><svg width="150" height="60" viewBox="0 0 150 60"><path d="M6 30H132M108 8L134 30L108 52" stroke="{YEL}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="stn"><b>📒</b><h3>The customer diary</h3><p>nobody is forgotten</p></div></div>', 6))

JS += r"""window.LIVE.watch=function(el,t,s){const u=Math.max(0,Math.min(1,(t-s.steps[0]-.3)/(s.lens[0]*.97-1.2))),x=u*(+el.dataset.max);el.querySelector('b').textContent=x.toFixed(1);el.querySelector('.hd').setAttribute('transform',`rotate(${x*36} 100 100)`);};"""
finish(f"""
.note{{z-index:9}}.whole.py.small{{font-size:var(--px)!important;line-height:34px!important;padding:18px 50px!important}}
.order{{position:absolute;left:60px;top:900px;z-index:12;background:#10203af8;border:6px solid {YEL};border-radius:28px;padding:16px 40px;font:800 50px Inter}}.order b{{color:{YEL}}}
.stamp{{position:absolute;z-index:12;background:{RED};color:#2a0c0c;font:900 66px 'Inter Display',Inter;border-radius:24px;padding:20px 50px;rotate:-3deg;box-shadow:0 24px 70px #000b}}
.watch{{position:absolute;left:0;top:0;width:1000px;height:1010px;background:#0b1424;text-align:center;padding-top:110px;box-sizing:border-box;z-index:8}}.watch b{{display:block;font:900 260px/1 'Inter Display',Inter;color:{YEL};margin-top:20px;font-variant-numeric:tabular-nums}}.watch small{{font:700 60px Inter;color:#dbe6f5}}
.secs{{position:absolute;left:60px;top:70px;z-index:9;background:#10203af8;border:6px solid {RED};border-radius:34px;padding:24px 60px;font:900 170px/1.1 'Inter Display',Inter;color:{RED};text-align:center}}.secs small{{display:block;font:700 42px Inter;color:#fff}}
.whybg,.grid41{{position:absolute;inset:0 0 70px 0;background:#0b1424}}.wh{{position:absolute;left:120px;top:70px;font:900 76px 'Inter Display',Inter}}.ord{{position:absolute;left:120px;top:230px;width:880px}}.ord p{{font:800 56px Inter;background:#142746;border-left:14px solid {GRN};border-radius:18px;padding:30px 40px;margin-bottom:22px}}.ord .slow{{border-color:{RED};color:{RED}}}.ord .late{{border-color:{YEL};color:{YEL}}}.cust{{position:absolute;left:1080px;top:380px;width:720px;box-sizing:border-box;border:6px solid {YEL};border-radius:34px;background:#142746;padding:44px;font:800 54px/1.35 Inter;text-align:center}}
.grid41{{z-index:10;padding:70px 120px}}.grid41 h2{{font:900 66px 'Inter Display',Inter}}.dots{{display:flex;flex-wrap:wrap;gap:22px;margin:50px 0;width:1660px}}.dots i{{width:78px;height:78px;border-radius:50%;background:{GRN}}}.dots .b{{background:{RED}}}.grid41 p{{font:800 60px/1.5 Inter}}.grid41 p b{{color:{GRN};font-size:90px}}.grid41 p u{{color:{RED};font-size:90px;text-decoration:none}}
.add{{position:absolute;left:120px;right:120px;top:300px;background:#181818;border-radius:28px;padding:44px 50px;font:700 48px/1.5 JB;font-variant-ligatures:none;white-space:pre}}.add i{{color:#ce9178;font-style:normal}}.add b{{color:{INK};background:{GRN};border-radius:12px;padding:4px 14px}}
.list5{{position:absolute;left:120px;right:120px;top:520px;display:flex;flex-wrap:wrap;gap:30px}}.list5 span{{background:#142746;border:5px solid #2c4570;border-radius:28px;padding:34px 44px;font:800 52px Inter}}
.pagebox{{position:absolute;left:120px;top:300px;width:1000px;height:360px;box-sizing:border-box;background:#fff;color:#222;border-radius:28px;padding:40px}}.pagebox small{{font:600 40px Inter}}.pagebox em{{display:block;height:120px;background:#eef1f6;border-radius:16px;margin:16px 0}}.pagebox b{{display:inline-block;border:4px solid {RED};border-radius:16px;padding:12px 40px;font:700 42px Inter}}
.whole.py:not(.small){{font-size:var(--px)!important;line-height:39px!important;padding:26px 50px!important}}.whole.py i{{font-style:normal}}.pS{{color:#ce9178}}.pK{{color:#c586c0}}.pN{{color:#b5cea8}}.whole.py .nw{{background:#58c17c2e;box-shadow:-14px 0 0 #58c17c,14px 0 0 #58c17c2e}}
""")
