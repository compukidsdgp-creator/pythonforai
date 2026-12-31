import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]; P=R/"blog/posts/python-app-on-phone"
tl=json.load(open(R/'studio/build/pfa_phone_python/timeline.json'))
spec={s['id']:s for s in json.load(open(R/'studio/specs/pfa_phone_python.json'))['scenes']}
ch=[[0,spec['hook']['label']]]+[[round(s['start']),spec[s['id']]['label']] for s in tl['scenes'] if s['id'] not in('hook','intro')]
d=dict(video="pfa_phone_python",name="Python app on your phone",title="Python app on mobile: build it with Streamlit, free",h1="Build a Python app using only your phone",
dek="Type 16 lines of Python in a free page in your phone's browser, and get an app with buttons, a chart and its own link. No laptop, nothing to install.",
description="Python app on mobile: type 16 lines in a free page on your phone, get a Streamlit app with a chart, and send it to friends as a link. No laptop needed.",
card="Type 16 lines of Python on your phone and get an app inside a link.",
thumb_alt="Python app on your phone thumbnail: a phone that shows an expense app with a blue bar chart, and the words 16 lines, no laptop",
category="Projects",tech="AI and web",stack=["Python","Streamlit","GitHub"],level="For beginners. You type every line yourself.",
project="projects/kharcha-python-app",files=["steps/step1_screen.py","steps/step2_adds.py","steps/step3_remembers.py","steps/step4_chart.py","steps/step5_limit.py","requirements.txt","check_me.py"],
steps=[
dict(file="step1_screen.py",lines=["import streamlit","amount ="],title="1. Three lines make a screen",text="Streamlit draws the title and the number field for you. The 0 means that the number cannot go below zero."),
dict(file="step2_adds.py",lines=["items = []","st.metric"],title="2. A button that adds, once",text="It works for the first number. After the second one, the total shows only the second number, because Streamlit runs the whole file again after every press."),
dict(file="step3_remembers.py",lines=['if "items" not in','items = st.session_state'],title="3. Keep the list",text="What lies in st.session_state is still there in the next run. The empty list is made only once, at the very first start."),
dict(file="step4_chart.py",lines=["items.append","items.append"],title="4. A name for every number",text="Every entry now carries two things: what it was for, and how many rupees."),
dict(file="step4_chart.py",lines=["total = sum","st.bar_chart"],title="Total and chart",text="The total takes the rupees from every entry. The chart is one line, and it is drawn only if there is something to draw."),
dict(file="step5_limit.py",lines=["limit = ","st.error"],title="5. A limit",text="A slider sets the limit. If the total is higher, a red box appears.")],
chapters=ch,run_lead="Why does the app forget? This small piece of Python shows it without Streamlit: the same file runs again and again, with and without a memory.",
setup='''<li><b>Open the App Pad</b>On your phone, in Chrome. No account and nothing to install. The first start loads about 50 MB, so use Wi-Fi if you can.<div class="cmd"><span>pythonforai.in/pad</span><button>Copy</button></div></li>
<li><b>Type a step, then press Run</b>The keys above the keyboard give you brackets and 4 spaces. Your code stays on your phone.</li>
<li><b>Press Check</b>It runs your own code and tests seven things. 7 of 7 means that you solved the challenge too.</li>
<li><b>Press Link</b>Your app travels inside the link. Whoever opens it gets an own, empty list.</li>
<li><b>For a short address: GitHub</b>Make a free account on github.com and a new public repository. Add <code>app.py</code> with your code and <code>requirements.txt</code> with the one word <code>streamlit</code>.</li>
<li><b>Then Streamlit Community Cloud</b>Sign in with GitHub, choose Create app, then “Yup, I have an app”, your repository and <code>app.py</code>, and Deploy.<div class="cmd"><span>share.streamlit.io</span><button>Copy</button></div></li>''',
know='''<div><h3>Are my entries saved?</h3><p>Only while the page is open. On the free cloud too, an app without visitors goes to sleep, and files written there are not kept. For entries that stay, use a database, or our <a href="make-app-on-phone.html">JavaScript app</a>, which keeps them on your phone.</p></div><div><h3>Who can see my code?</h3><p>Everybody who has the link. Never write a password, a key or a phone number into it.</p></div><div><h3>The first start takes long</h3><p>Your phone loads Python itself, about 50 MB. A normal browser on a computer needed about 10 seconds in our test. Our simulated phone was much slower: more than two minutes. After that, a new Run needs only a few seconds.</p></div><div><h3>Does it work on an iPhone?</h3><p>The page uses normal web technology and should open in Safari. We have tested it on Android 14 with Chrome.</p></div><div><h3>Python or JavaScript?</h3><p>Python with Streamlit is quicker for charts and data and opens from a link. JavaScript is better for an app that works without internet and remembers.</p></div><div><h3>How does Python run in a browser?</h3><p>With two free open source projects: Pyodide is Python made for browsers, and stlite brings Streamlit to it.</p></div>''',
github="The app, the file of every step, the checker and 16 tests, under the MIT licence.",turn="Change the title, turn the limit into a goal with balloons, and count something else: sales, hours of study, runs in cricket.",
share="I built my own Python app with only a phone: ",needs="A phone with Chrome and internet",seconds=round(tl['scenes'][-1]['end']))
json.dump(d,open(P/'post.json','w'),ensure_ascii=False,indent=1)
(P/'run.py').write_text('''CODE = """
items = []
items.append(amount)
print("total:", sum(items))
"""

print("Without a memory, the list is new in every run:")
for amount in (40, 25):
    exec(CODE)

print()
print("With a memory (this is what st.session_state does):")
memory = {}
for amount in (40, 25):
    if "items" not in memory:
        memory["items"] = []
    items = memory["items"]
    items.append(amount)
    print("total:", sum(items))
''',encoding='utf-8')
(P/'hero.html').write_text('''<style>.pp{max-width:330px;margin:0 auto;background:#05080f;border-radius:40px;padding:11px;box-shadow:0 0 0 2px #46618f}.pp .s{background:#fff;color:#262730;border-radius:30px;padding:24px 18px;min-height:520px;box-sizing:border-box}.pp h3{font-size:27px;margin:0 0 12px;color:#262730}.pp label{display:block;font-size:14px;margin:10px 0 4px}.pp input{width:100%;box-sizing:border-box;font-size:17px;padding:11px;background:#f0f2f6;color:#262730;border:1px solid #d6d9e0;border-radius:9px}.pp button{margin-top:12px;min-height:44px;padding:8px 18px;border:1px solid #c8ccd6;border-radius:9px;background:#fff;color:#262730;font:600 16px Inter,sans-serif;cursor:pointer}.pp .t{font-size:38px;line-height:1.2}.pp .b{display:flex;gap:10px;align-items:flex-end;height:120px;border-bottom:1px solid #d6d9e0;margin-top:10px}.pp .b i{flex:1;max-width:60px;background:#0068c9;font:600 12px Inter,sans-serif;color:#fff;text-align:center;font-style:normal;min-height:18px;overflow:hidden}.pp .mem{display:flex;gap:8px;align-items:center;font-size:15px;margin-top:14px}.pp .mem input{width:22px;height:22px}</style>
<div><div class="pp"><div class="s"><h3>My expenses</h3><label for="pw">What for?</label><input id="pw" value="Tea"><label for="pa">Amount</label><input id="pa" type="number" inputmode="numeric" min="0" value="40"><button id="pb">Add</button><div class="mem"><input type="checkbox" id="pm"><label for="pm" style="margin:0">Use session_state (step 3)</label></div><label>Total</label><div class="t" id="pt" aria-live="polite">0</div><div class="b" id="pc"></div></div></div>
<p style="text-align:center;font-size:15px;color:var(--soft);margin:12px 0 0">Add two numbers. Then tick session_state and add them again. This is a small copy of the behaviour, not the app itself.</p></div>
<script>{let L=[];const q=i=>document.getElementById(i),d=()=>{q('pt').textContent=L.reduce((a,b)=>a+b[1],0);const m=Math.max(1,...L.map(x=>x[1]));q('pc').replaceChildren(...L.slice(-5).map(x=>{const i=document.createElement('i');i.style.height=Math.max(18,110*x[1]/m)+'px';i.textContent=x[0];return i}))};q('pb').onclick=()=>{const v=Number(q('pa').value);if(!(v>0)){q('pa').focus();return}if(!q('pm').checked)L=[];L.push([q('pw').value.trim().slice(0,12)||'?',v]);d()};d()}</script>''',encoding='utf-8')
