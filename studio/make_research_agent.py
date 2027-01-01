#!/usr/bin/env python3
"""Builds templates/pfa_research_agent.html, "Build your first AI agent with me": one real film of a Windows screen (studio/film/pfa_research_agent).
Look of its own: the diary of the agent, a paper card that fills itself while the agent works, and the marked sentence in the browser."""
from pathlib import Path

VID, NAMES = "pfa_research_agent", ["Brain", "Tools", "Hands", "Loop", "Memory", "Red pen", "Yours"]
exec((Path(__file__).resolve().parent / "film_page.py").read_text(encoding="utf-8"))
KIT = HERE.parent / "projects/research-agent/build_it"
FINAL = (KIT / "steps/step6_proof.py").read_text(encoding="utf-8").rstrip("\n").split("\n")
assert sum(1 for x in FINAL if x.strip()) == 16
CODE, TERM, WIDE, LOW = [0, 28, 900], [0, 560, 640], [0, 70, 1920], [0, 550, 1000]
run = lambda n, t: at(f"{n}: run") + t
took = lambda n, a="run": f'{round(at(f"{n}: done", -1) - at(f"{n}: {a}"))} seconds here'

left = lambda sid, keys, a="": F.show(sid, 0, 0, 1240, 1010, sorted(keys, key=lambda k: k[0]), a)
full = lambda sid, keys, a="": F.show(sid, 0, 0, 1920, 1010, keys, a, "z-index:9;background:#0b0f18!important")
n1 = lambda y, t, s, w=None, u=None, c=YEL, size=38, d=None: note(y, t, pop(s, w, u, d), c, x=1272, w=616, size=size)
strip = lambda t, a, c=YEL: f'<div class="strip" style="border-color:{c}" {a}>{t}</div>'
page_ = lambda y, x, w, t, a, rows="", h=None: f'<div class="dia" style="left:{x}px;top:{y}px;width:{w}px;{f"height:{h}px;" if h else ""}" {a}><h3>{t}</h3>{rows}</div>'
row = lambda t, a="", c="#1d2b45": f'<p style="color:{c}" {a}>{t}</p>'
whole = lambda L, s: f'<div class="whole py" {g(s, d=0)}><div class="ln">{"".join(f"{i + 1}<br>" for i in range(len(L)))}</div><div>{"".join(f"<div>{NS['hi'](x) or '&nbsp;'}</div>" for x in L)}</div></div>'

# ---- the complete flow: the map after the first step, the small map at every step, one real run at the end
FL = flow_.Flow(SAY, {"ask": (200, 300, "❓", "Your question", "", "#7d93b5"), "diary": (600, 505, "📒", "Diary", "", "#c0392b", 6), "ai": (1000, 230, "🧠", "AI", "chooses a step", YEL), "py": (1000, 800, "🤲", "Python", "does the step", GRN), "wiki": (1400, 800, "🌐", "Wikipedia", "pages", CYA),
    "rep": (1375, 230, "📝", "Report", "only from notes", YEL), "pen": (1750, 230, "🖍️", "Red pen", "OK or NO PROOF", RED), "you": (1750, 560, "🔎", "Proof", "you read it", GRN)},
    {"q": ("ask", "diary", 0), "read": ("diary", "ai", -50), "step": ("ai", "py", -60), "go": ("py", "wiki", -60), "back": ("wiki", "py", -60), "keep": ("py", "diary", -50), "write": ("ai", "rep", 0), "test": ("rep", "pen", 0), "open": ("pen", "you", 0)}, size=(300, 190))
# ---- the opening: the finished agent
S.append(scene("hook", full("hook", piece("hook", 0, at("a: run") + 1.2, at("a: done", 1) - 9, LOW, share=(0, .97), label=took("a", "asked")) + piece("hook", 1, at("a: done", 1) + .1, at("a: done", 1) + 4, WIDE, share=(0, .6)) + piece("hook", 1, at("a: page") - 2.2, at("a: page end") - 3, [0, 420, 800], share=(.62, 1.0)) + hold(2, at("a: done", 1) + 3, WIDE)) +
    strip("It searches, reads and keeps notes by itself", pop(0, "ख़ुद पढ़", 1)) + strip("The browser marks the proof", pop(1, "रंगी", 2), GRN) + f'<div class="doubt" {pop(2, d=.1)}><p><b>OK</b> During a yawn, muscles around the airway are fully stretched … [1]</p><p><b>OK</b> Yawning occurs when one’s blood contains increased amounts of carbon dioxide … [2]</p><p><b>OK</b> Often, if one person yawns, this may cause another person to … yawn [3]</p><i {pop(2, "भरोसे")}>One of them cannot be trusted. Which one?</i></div>').replace(bar(0), '<div class="way"></div>'))
S.append(INTRO)

# ---- chatbot or agent
S.append(scene("plan", ch("CHATBOT OR AGENT?", "One answers. One works.") +
    f'<div class="cmp" style="left:110px;border-color:#7d93b5" {pop(0, d=.1, u=1)}><em>💬</em><h3>Chatbot</h3><p>question → answer</p></div><div class="cmp" style="left:990px;border-color:{YEL}" {pop(0, "एजेंट", 1)}><em>🤖</em><h3>Agent</h3><p>choose a step → see the result → choose again</p></div>' +
    "".join(f'<div class="fact" style="left:{110 + i * 590}px" {pop(1, w)}><b>{b}</b>{t}</div>' for i, (b, t, w) in enumerate([("16", "lines of Python, typed by you", "सोलह"), ("0", "API keys", "एपीआई"), ("₹0", "it runs on your own computer", "पैसे")]))))

# ---- get ready
need = lambda y, ic, t, p, w: f'<div class="need" style="top:{y}px;z-index:11" {pop(0, w, 1)}><span>{ic}</span><div>{t}<small>{p}</small></div></div>'
S.append(scene("ready", f'<div style="position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:10" {g(0, until=1)}></div>' + need(110, "🐍", "Python 3.12 from python.org", "tick “Add python.exe to PATH”", "पाइथन") + need(330, "📝", "VS Code", "free, code.visualstudio.com", "वी-एस") + need(550, "🦙", "Ollama from ollama.com", "runs the free AI model on your computer. 16 GB RAM is best", "ओलामा") +
    left("ready", hold(0, at("0: run") - .1, TERM) + piece("ready", 1, at("0: run") - 1.4, at("0: ready") + 2, TERM) + piece("ready", 2, at("1n: run") - 1.5, at("1n: run") + 4.5, TERM, share=(0, .5))) +
    n1(50, "<b>1</b> &nbsp;Small ZIP › Extract All<br>VS Code: Open Folder › build_it", 1, "ज़िप", 2, CYA, 32) + n1(200, f"<b>2</b> &nbsp;Terminal › New Terminal<br>{mono('.\\start_here.bat')}", 1, "स्टार्ट", 2) + n1(355, "It brings the AI model, about 7 GB. Keep 8 GB free", 1, "सात", 2, YEL, 36) + n1(520, "Built Jarvis with us?<br>Then you have it already ✓", 1, "एक बार", 2, GRN, 38) + n1(700, f"Mac, Linux:<br>{mono('sh start_here.sh')}<br>later {mono('python3 my_agent.py')}", 1, "एक बार", 2, CYA, 32) +
    n1(50, f"🧠 {mono('brain.py')}<br>asks the AI model", 2, "ब्रेन", None, CYA, 40) + n1(200, f"🤲 {mono('hands.py')}<br>search, read, note", 2, "हैंड्स", None, CYA, 40) + n1(350, f"🖍️ {mono('proof.py')}<br>the red pen", 2, "प्रूफ़", None, CYA, 40) + n1(520, f"<b>3</b> &nbsp;Your file: {mono('my_agent.py')}<br>File › New File, save it in {mono('build_it')}", 2, "हमारा", None, YEL, 34)))

# ---- step 1
S.append(scene("one", left("one", piece("one", 0, at("1: typing") - .3, at("1: typed"), CODE) + piece("one", 1, at("1: run") - 1.2, run(1, 1), CODE, share=(0, .1)) + hold(1, run(1, 9), CODE, "बढ़िया")) +
    full("one", hold(1, run(1, 8), [0, 225, 1625]), g(1, d=1.2)) +
    n1(80, f"{mono('from brain import think')}<br>the brain: our ready file", 0, "ब्रेन", 1, YEL, 34) + n1(250, f"{mono('question')} = what you want to know", 0, "सवाल", 1) + n1(440, f"{mono('think([question])')}<br>the square brackets make a list", 0, "जवाब", 1, CYA, 36) +
    full("one", hold(1, at("1: typed"), [0, 28, 1300]), g(1, w="ऐसे")) + strip(f"Who says so? <b style='color:{RED}'>No source</b>", pop(1, "सबूत"), RED) + f'<div class="cmdt" {pop(1, d=1.3)}>Ctrl+S, then {mono("python my_agent.py")}</div>' + pause("Pause and type", "z-index:13;bottom:230px"), 1))

S.append(scene("flow", FL.map("flow", [(0, "सवाल", ["ask"], []), (0, "डायरी", ["diary"], ["q"]), (0, "ए-आई", ["ai"], ["read"]), (1, "पाइथन", ["py"], ["step"]), (1, "विकिपीडिया", ["wiki"], ["go", "back"]), (1, "वापस", [], ["keep"]), (2, "रिपोर्ट", ["rep"], ["write"]), (2, "लाल", ["pen"], ["test"]), (2, "सबूत", ["you"], ["open"])]), 1))

# ---- step 2
S.append(scene("two", FL.here("diary", "ai") + left("two", piece("two", 0, at("2: typing"), at("2: typing") + 6.5, CODE) + piece("two", 1, at("2: typing") + 6.5, at("2: typed"), CODE) + piece("two", 2, at("2: run") - 1.5, run(2, 8), TERM, share=(0, .4)) + hold(2, at("2: typed"), CODE, "ख़ुद")) +
    n1(60, f"line 1: {mono('import hands')}", 0, "हैंड्स", 1) + page_(200, 1272, 616, "📒 talk = the diary", pop(0, "डायरी", 1), row("Why do we yawn?")) +
    n1(60, f"{mono('think(talk, hands.TOOLS)')}<br>the diary and the list of tools", 1, None, 2, YEL, 34, .1) + "".join(n1(230 + i * 115, f"{mono(t)} {p}", 1, "औज़ारों", 2, CYA, 36, .3 + i * .3) for i, (t, p) in enumerate([("search", "find pages"), ("read", "read one page"), ("note", "keep sentences"), ("finish", "enough, stop")])) + n1(720, f"{mono('step')} = what it wants next", 1, "स्टेप", 2) +
    n1(60, f"{mono('search: why do we yawn', GRN)}", 2, "सर्च", None, GRN, 34) + n1(170, "The AI did not search.<br>It only asks for it", 2, "ए-आई", None, YEL, 42) + n1(340, f"New: line 1, 5, 7 and 8<br>{mono('print(think([question]))')} is gone", 2, "ए-आई", None, CYA, 32, .8) + pause(), 2))

# ---- step 3
S.append(scene("three", FL.here("py", "wiki") + left("three", piece("three", 0, at("3: typing"), at("3: typed"), CODE) + piece("three", 1, at("3: run") - 1.3, run(3, 8), TERM, share=(0, .6)) + hold(2, at("3: typed"), CODE)) + full("three", hold(1, run(3, 9), [0, 400, 1290]), g(1, w="पन्नों", until=2)) +
    n1(80, f"{mono('hands.use(step)')}<br>Python does what the AI wants", 0, "पूरी", 1, YEL, 36) + n1(260, f"{mono('print(result)')}<br>what came back", 0, "नतीजा", 1, CYA, 36) + strip("Real pages from Wikipedia. The first one fits: <b>Yawn</b>", pop(1, "पहला", 2), GRN) +
    f'<div class="duo" {pop(2, "दिमाग़")}><em>🧠</em>The AI decides</div><div class="duo" style="top:330px;border-color:{GRN}" {pop(2, "हाथ")}><em>🤲</em>Python does</div>' + n1(600, "New: lines 9 and 10", 2, None, None, CYA, 40, .2) + pause(), 3))

# ---- when it does not work
bug = lambda i, err, fix, a: f'<div class="bug" style="top:{235 + i * 146}px" {a}><b>{i + 1}</b><code>{err}</code><p>{fix}</p></div>'
S.append(scene("help", ch("IF IT DOES NOT WORK", "Five problems, five repairs") +
    bug(0, "'python' is not recognized", "Install Python again, tick <u>Add to PATH</u>, open a new terminal", pop(0, d=.3)) + bug(1, "The brain does not answer", "Open the <u>Ollama</u> app, then run your program again", pop(0, d=.9)) + bug(2, "The model is missing", "Type <u>ollama pull gemma4:e2b</u>", pop(0, "लाल")) + bug(3, "No module named 'brain'", "my_agent.py must stand in the same folder as <u>brain.py</u>", pop(0, "नीचे")) +
    bug(4, "IndentationError", "Lines inside for and if: <u>4 spaces</u>, or once Tab", pop(0, "वजह")) + pause("Pause, take a screenshot", "bottom:auto;right:60px;top:26px"), 3))

# ---- step 4: the loop that forgets
S.append(scene("four", left("four", piece("four", 0, at("4: typing"), at("4: typed"), CODE) + piece("four", 1, at("4: run") - 1.3, run(4, 17), TERM, share=(0, .5)) + hold(1, at("4: typed"), CODE, "हमारा")) +
    n1(80, f"{mono('for turn in range(4):')}<br>4 rounds. The colon matters", 0, "फ़ॉर", 1, YEL, 36) + n1(260, "Select the four lines below it,<br><b>Tab ⇥</b> once: 4 spaces in", 0, "नीचे", 1, GRN, 36) +
    "".join(n1(50 + i * 115, f"{i + 1}. &nbsp;{mono('search: why do we yawn', RED)}", 1, "सर्च", None, RED, 33, i * .45) for i in range(4)) + n1(530, "Stuck!", 1, "अटक", None, RED, 80) + pause("Pause, type, run it"), 4))
S.append(scene("why", ch("WHY IS IT STUCK?", "What the AI can see, and what not") +
    f'<div class="scr" {pop(0, "स्क्रीन")}><h3>🖥️ Your screen</h3><p>search: why do we yawn</p><p>Pages: Yawn, …</p><p>search: why do we yawn</p><p>You did this already.</p></div><div class="cross" {pop(0, "नहीं देखता")}>🧠 <s>👁️</s><small>The AI cannot see this</small></div>' +
    page_(330, 1180, 620, "📒 talk = the diary", pop(0, "डायरी"), row("Why do we yawn?") + row("…", "", "#a9a08a") + row("nothing else", pop(1, "सिर्फ़"), "#c0392b"), 480) + strip("Every round is its first day", pop(1, "पहला दिन"), RED), 4))

# ---- step 5: the memory
S.append(scene("five", FL.here("diary", "ai", "py") + left("five", piece("five", 0, at("5: typing"), at("5: typing") + 8.2, CODE) + piece("five", 1, at("5: typing") + 8.2, at("5: typed"), CODE) + piece("five", 2, at("5: run") - 1, run(5, 41), TERM, label="45 seconds here", share=(0, .97)) + hold(3, at("5: typed"), CODE)) +
    n1(60, f"line 7: {mono('range(15)')}", 0, "पंद्रह", 1, YEL, 38) + n1(170, f"{mono('print(result)', RED)} goes.<br>In its place:<br>{mono('talk += [step, result]', GRN)}", 0, "प्रिंट", 1, YEL, 36) + page_(400, 1272, 616, "📒 talk", pop(0, "दोनों", 1), row("Why do we yawn?") + row("search: why do we yawn", "", "#0b6b3a") + row("Pages: Yawn, …")) +
    n1(60, "At most 15 rounds, then it stops anyway", 1, "इफ़", 2, YEL, 38) + n1(220, f"{mono('if result == \"finished\":')}<br>two equal signs: is it the same?", 1, "फ़िनिश्ड", 2, CYA, 32) + n1(380, f"{mono('break')} = leave the loop", 1, "ब्रेक", 2, GRN, 40) +
    page_(50, 1272, 616, "📒 talk", g(2, d=0, until=3), row("Why do we yawn?") + "".join(row(t, pop(2, w), "#0b6b3a") for t, w in (("🔎 search: why do we yawn", "खोजा"), ("📖 read: Yawn", "पढ़ा"), ("✍️ note: 11, 20, 48", "नोट"), ("🔎 search: theories", "नया"), ("📖 read  ✍️ note  🏁", "रास्ता"))), 560) +
    n1(50, f"{mono('note: 11, 20, 48 | Yawn')}", 3, "नंबर", None, YEL, 36) + n1(160, "The AI names the number.<br>Python keeps the real sentence", 3, "बताता", None, GRN, 38) + n1(400, "Changed: line 7 and 11<br>New: lines 12 and 13", 3, "पाइथन", None, CYA, 38) + pause(), 5))

# ---- step 6: report and red pen
S.append(scene("six", FL.here("rep", "pen", "you") + left("six", piece("six", 0, at("6: typing"), at("6: typing") + 9.5, CODE) + piece("six", 1, at("6: typing") + 9.5, at("6: typed"), CODE)) + full("six", piece("six", 2, at("6: run") + 1, at("6: done") + 2, WIDE, share=(0, .5), label=took("6")), g(2, d=0)) +
    n1(60, f"line 2: {mono(', report')}", 0, "रिपोर्ट", 1) + n1(170, f"line 3: {mono('from proof import check')}", 0, "चेक", 1, YEL, 34) + n1(340, f"{mono('report(question, hands.notes)')}<br>a fresh request: only the question and the notes", 0, "सवाल", 1, CYA, 32) +
    n1(60, f"{mono('check(text, hands.notes)')}<br>gives two things for every sentence: {mono('ok')} and {mono('sentence')}", 1, None, 2, YEL, 34, .2) + n1(270, f"{mono('OK', GRN)} half of the important words, and all numbers, are in the proof", 1, "ओके", 2, GRN, 34) + n1(440, f"{mono('NO PROOF', RED)} they are not", 1, "नो", 2, RED, 36) + n1(560, f"{mono('hands.show(…)')}<br>opens the proof in the browser", 1, "आख़िरी", 2, CYA, 34) +
    strip("All sentences OK. So everything is true?", pop(2, "सच")).replace('style="', 'style="z-index:9;') + whole(FINAL, 2).replace(g(2, d=0), g(2, w="परीक्षा")) + note(36, "16 lines, 3 empty ones<br>New: line 3, and 16 to 19<br>Changed: line 2", pop(2, "परीक्षा"), YEL, x=1290, w=590, size=40) + pause("Pause and type", "z-index:13;bottom:100px"), 6))

# ---- the lie, and what the red pen cannot see
S.append(scene("lie", left("lie", piece("lie", 0, at("7: typing"), at("7: typed"), CODE, share=(0, 1.0)) + hold(1, at("7b: typed"), CODE, "अब यह")) + full("lie", hold(1, at("7: done") + 3, WIDE), g(1, d=0)) +
    n1(80, f"line 17, new:<br>{mono('text += \" Students never yawn in class [1].\"', RED)}", 0, "झूठ", 1, RED, 34) + n1(300, "Mind the space after the first quote mark", 0, "बच्चे", 1, CYA, 34) + n1(450, "The program still waits at “Open proof number”? Press Enter first", 0, "चलाइए", 1, YEL, 34) + strip(f"<b style='color:{RED}'>NO PROOF</b> Caught! Now delete line 17, save, run again", pop(1, "झूठ"), RED).replace('style="', 'style="bottom:auto;top:150px;'), 6))
S.append(scene("caught", full("caught", hold(0, at("6: done") + 5, WIDE) + piece("caught", 0, at("6: number") - .8, at("6: number") + .4, None, share=(.8, .98)) + piece("caught", 1, at("6: page") - 2.3, at("6: page") + 1, [0, 440, 900], share=(0, .3)) + hold(1, at("6: page") + 2, [0, 470, 690], "वन स्टडी") + hold(2, at("6: page") + 4, [0, 520, 660])) +
    f'<div class="quote" {pop(0, "उबासी तब", 1)}><small>The report says</small><b style="color:{GRN}">OK</b> Yawning occurs when one’s blood contains increased amounts of carbon dioxide … <b style="color:{YEL}">[2]</b></div>' + strip(f"Type {mono('2')}, press Enter. Your number may be another one", pop(0, "एंटर", 1)) + f'<div class="quote" style="border-color:{RED}" {pop(1, "ए-आई", 2)}><small>The real sentence</small><b style="color:{RED}">One study states</b> that yawning occurs when …</div>' +
    f'<div class="quote" style="border-color:{YEL};top:auto;bottom:100px" {pop(2, "ज़्यादा ऑक्सीजन", 3)}><small>Two lines further down, on the same page</small>More oxygen does <b style="color:{YEL}">not</b> make people yawn less</div>' + f'<div class="two" {g(3, d=0)}><div {pop(3, "लाल")}><em>🖍️</em><h3>The red pen</h3><p>compares words</p></div><div style="border-color:{YEL}" {pop(3, "मतलब आप")}><em>🧑‍🎓</em><h3>You</h3><p>understand the meaning</p></div></div>', 6))

# ---- one real run through the map: what the film of step 6 shows
S.append(scene("run", FL.run("run", [(0, "सवाल", "q", "Why do we yawn?", "Why do we yawn?"), (0, "ए-आई", "read", "the diary", "search!"), (0, "खोजो", "step", "search: why do we yawn", ""), (0, "विकिपीडिया", "go", "why do we yawn", ""), (0, "पन्नों", "back", "titles", ""), (0, "डायरी में लिख", "keep", "Pages: Yawn, …", "🔎 Yawn, …"),
    (1, None, "read", "the diary", "read: Yawn"), (1, "पन्ना पढ़ो", "step", "read: Yawn", ""), (1, "और अगला", "keep", "sentences 1, 2, 3 …", "📖 sentences"), (1, "उनचास", "step", "note: 19, 20, 49, 60", "", "note!"), (1, "हर चक्कर", "keep", "4 real sentences", "✍️ 4 notes"),
    (2, None, "keep", "Emotional contagion", "✍️ 3 more"), (2, "चक्कर", "read", "7 notes", "enough!"), (2, "रिपोर्ट", "write", "writes", "4 sentences"), (2, "लाल", "test", "sentence by sentence", "OK  OK  OK  OK"), (2, "सबूत", "open", "proof [2]", "“One study states …”")]), 7))

# ---- yours
S.append(scene("yours", left("yours", piece("yours", 0, at("8: typing") + .3, at("8: typed"), CODE, share=(0, .5)) + piece("yours", 0, at("8: done", 0), at("8: asked") + 1, TERM, share=(.52, 1.0))) + full("yours", piece("yours", 1, at("8: page") - 1, at("8: page end") - 2, [0, 520, 950], share=(0, .9)), g(1, d=0)) +
    n1(80, f"line 5:<br>{mono('question = input(\"Your question: \")')}", 0, "इनपुट", 1, YEL, 30) + n1(260, "Ask in English. Wikipedia has more pages there", 0, "पूछिए", 1, CYA, 36) + n1(430, "“How does a QR code still work when it is damaged?”", 0, "क्यूआर", 1, GRN, 40) + strip("School project, presentation, article: begin with proof", pop(1, "स्कूल")), 7))

# ---- what it cannot do
card = lambda i, ic, t, p, a: f'<div class="sc" style="top:{260 + i * 170}px" {a}><em>{ic}</em><div><h3>{t}</h3><p>→ {p}</p></div></div>'
S.append(scene("limits", ch("WHAT IT CANNOT DO", "Know it before you use it") + card(0, "📰", "No fresh news", "a page can be old", pop(0, "ताज़ा")) + card(1, "🩺", "Nothing about health or money", "ask a doctor, ask an expert", pop(0, "सेहत")) + card(2, "🌐", "Wikipedia can be wrong", "look at its sources, at the end of the page", pop(0, "विकिपीडिया")) + card(3, "🧠", "A small model makes mistakes", "our agent also read “Expectancy violations theory”: wrong page", pop(0, "छोटा")), 7))

# ---- the proof, and your turn
S.append(scene("challenge", left("challenge", piece("challenge", 0, at("c: run") - 1.2, at("c: result") + 4, [0, 50, 1110]) + hold(1, at("c: result") + 5, None)) + n1(80, mono("python check_me.py"), 0, "चेक", 1, YEL, 44) + n1(200, "A pretend brain runs your own file: seven checks in one second", 0, "नक़ली", 1, CYA) + n1(24, "6 ✓", 1, None, None, GRN, 54, .1) +
    f'<div class="code7" {pop(1, "औज़ार")}><small>Above the question:</small><pre>def my_notes(word):\n    """Look into my own notes."""\n    return open(<i>?</i>,\n        encoding="utf-8").read()\n\nhands.add(my_notes)</pre><small>{mono("open(…).read()")}: the text of a file<br>The file my_notes.txt is there already</small><b>7 of 7?</b></div>' + pause("Your turn", "z-index:13;bottom:90px"), 7))

# ---- the way on
S.append(scene("outro", f'<div class="end1" {pop(0, u=1)}>Everybody asks AI for answers.<br>You ask for the proof.<small>And you read it</small></div>' +
    f'<div class="road" {pop(1)}><div class="stn ok"><b>🤖</b><h3>Your agent</h3><p>16 lines, on your computer</p></div><svg width="150" height="60" viewBox="0 0 150 60"><path d="M6 30H132M108 8L134 30L108 52" stroke="{YEL}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><div class="stn"><b>🔗</b><h3>n8n</h3><p>join such jobs without code</p></div></div>', 7))

finish(f"""
.strip{{position:absolute;left:210px;right:210px;bottom:84px;z-index:12;background:#10203af5;border:5px solid;border-radius:24px;padding:12px 30px;text-align:center;font:800 46px/1.35 Inter;box-shadow:0 20px 60px #000c}}
.doubt{{position:absolute;left:160px;right:160px;top:120px;z-index:12;background:#fff;color:#1d2b45;border-radius:26px;padding:40px 50px;text-align:center;font:800 62px/1.3 Inter;box-shadow:0 30px 90px #000}}.doubt b{{color:#1e9e50}}.doubt p{{font-size:46px;text-align:left;border-bottom:3px solid #dde3ee;padding:16px 0}}.doubt i{{display:block;font-style:normal;margin-top:30px;color:#c0392b}}
.dia{{position:absolute;z-index:7;box-sizing:border-box;background:repeating-linear-gradient(#fdf6df 0 62px,#e6d9b0 62px 65px);color:#1d2b45;border-radius:14px;border-left:26px solid #c0392b;padding:0 26px 14px;box-shadow:0 22px 60px #000b}}.dia h3{{font:800 40px/65px JB;color:#c0392b}}.dia p{{font:700 35px/65px JB;white-space:nowrap;overflow:hidden;font-variant-ligatures:none}}
.cmp{{position:absolute;top:300px;width:820px;height:460px;box-sizing:border-box;border:6px solid;border-radius:34px;background:#142746;text-align:center;padding:40px 50px}}.cmp em{{font:normal 130px Inter;line-height:1.1}}.cmp h3{{font:800 64px Inter;margin-top:10px}}.cmp p{{font:700 42px/1.35 Inter;color:#dbe6f5;margin-top:14px}}
.fact{{position:absolute;top:330px;width:540px;height:400px;box-sizing:border-box;border:6px solid {YEL};border-radius:34px;background:#142746;text-align:center;font:700 42px/1.3 Inter;padding:40px 40px;z-index:5}}.fact b{{display:block;font:900 190px/1.1 'Inter Display',Inter;color:{YEL}}}
.cmdt{{position:absolute;right:40px;top:30px;z-index:12;background:#10203af5;border-radius:18px;padding:16px 30px;font:800 42px Inter}}
.duo{{position:absolute;left:1272px;top:60px;width:616px;height:230px;box-sizing:border-box;border:6px solid {YEL};border-radius:30px;background:#142746;display:flex;align-items:center;gap:30px;padding:0 40px;font:800 54px/1.15 Inter;z-index:6}}.duo em{{font:normal 110px Inter}}
.scr{{position:absolute;left:110px;top:330px;width:720px;height:480px;box-sizing:border-box;background:#181818;border:6px solid #2c4570;border-radius:26px;padding:30px 40px}}.scr h3{{font:800 44px Inter;margin-bottom:20px}}.scr p{{font:600 38px/66px JB;color:#d4d4d4;white-space:nowrap}}
.cross{{position:absolute;left:850px;top:430px;width:310px;text-align:center;font:800 90px Inter;z-index:8}}.cross s{{text-decoration-color:#ff5d5d;text-decoration-thickness:12px}}.cross small{{display:block;font:800 36px/1.25 Inter;color:{RED};margin-top:14px}}
.quote{{position:absolute;left:120px;right:120px;top:44px;z-index:12;background:#0d1a2ef8;border:6px solid {GRN};border-radius:28px;padding:26px 46px;font:800 52px/1.35 Inter;box-shadow:0 30px 90px #000}}.quote small{{display:block;font:700 34px Inter;color:#b7c7de;margin-bottom:8px}}
.two{{position:absolute;inset:0 0 70px 0;background:#0b1424;z-index:13;display:flex;justify-content:center;align-items:center;gap:80px}}.two>div{{width:720px;height:560px;box-sizing:border-box;border:6px solid {RED};border-radius:36px;background:#142746;text-align:center;padding-top:60px}}.two em{{font:normal 180px Inter;line-height:1.1}}.two h3{{font:800 70px Inter;margin-top:16px}}.two p{{font:700 50px Inter;color:#dbe6f5;margin-top:14px}}
.sc{{position:absolute;left:120px;width:1680px;height:150px;box-sizing:border-box;background:#142746;border:4px solid #2c4570;border-radius:26px;display:flex;align-items:center;gap:36px;padding:0 40px}}.sc em{{font:normal 84px Inter}}.sc h3{{font:800 50px Inter}}.sc p{{font:700 40px Inter;color:{GRN};margin-top:4px}}
.code7{{position:absolute;left:1272px;top:150px;width:616px;box-sizing:border-box;background:#0d1a2e;border:5px solid {YEL};border-radius:26px;padding:24px 30px;z-index:7}}.code7 small{{display:block;font:700 32px/1.4 Inter;color:#dbe6f5}}.code7 pre{{font:600 25px/1.5 JB;background:#181818;border-radius:14px;padding:16px 20px;margin:14px 0;font-variant-ligatures:none}}.code7 pre i{{font:900 38px Inter;color:{YEL}}}.code7 b{{display:block;font:900 60px Inter;color:{GRN};margin-top:12px}}
.whole.py{{width:1920px!important;font-size:33px!important;line-height:44px!important;padding:40px 60px!important;z-index:10}}.note{{z-index:8}}.whole~.note{{z-index:12}}""")
