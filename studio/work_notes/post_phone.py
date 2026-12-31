import json
P='/home/claude/pythonforai/blog/posts/make-app-on-phone/'
tl=json.load(open('/home/claude/pythonforai/studio/build/pfa_phone_app/timeline.json'))
spec={s['id']:s for s in json.load(open('/home/claude/pythonforai/studio/specs/pfa_phone_app.json'))['scenes']}
ch=[[0,"My own app"]]+[[round(s['start']),spec[s['id']]['label']] for s in tl['scenes'] if s['id'] not in('hook','intro')]
code=lambda t:f"<code>{t}</code>"
d=dict(video="pfa_phone_app",name="Make an app on your phone",title="Mobile se app kaise banaye: a free app, no laptop",h1="Build your own app with only a phone",
dek="Type 25 lines in a free editor on your Android phone, and an expense app stands on your home screen. No laptop, no Play Store account and no bill.",
description="Mobile se app kaise banaye: type 25 lines on your Android phone in the free editor Acode, add your own icon and open the app without internet.",
card="Type 25 lines on your phone and get an app with its own icon.",
thumb_alt="Make an app on your phone thumbnail: a phone with an expense app that shows 215 rupees, next to its green rupee icon",
category="Projects",tech="AI and web",stack=["Acode","HTML","JavaScript"],level="For complete beginners. You type every line yourself.",
project="projects/kharcha-phone-app/kharcha",
files=["steps/step1_screen.html","steps/step2_adds.html","steps/step3_list.html","steps/step4_remembers.html","steps/step5_looks_good.html","style.css","app.js","sw.js"],
steps=[
dict(file="step1_screen.html",lines=['<h1 id','<button'],title="1. Three lines make a screen",text="A big number, a field and a button. The names total and amount are used again in every later step."),
dict(file="step2_adds.html",lines=['function add()','show();'],title="2. The button gets a job",text="Number( ) turns the typed text into a number, push puts it into the list, and show paints the screen again."),
dict(file="step2_adds.html",lines=['let sum = 0','total.textContent'],title="The total comes from the list",text="The app never stores the total. It counts the list from the start each time, so both can never differ."),
dict(file="step3_list.html",lines=['list.innerHTML = ""','list.innerHTML +='],title="3. Every entry is visible",text="First the old list is wiped, then one line is added for every number. Without the first line, every entry would appear again and again."),
dict(file="step4_remembers.html",lines=['let items = JSON','let items = JSON'],title="4. Read the diary at the start",text="Before, the list began empty each time the page opened. Now it is read from localStorage, a small store inside the browser."),
dict(file="step4_remembers.html",lines=['localStorage.kharcha = JSON','localStorage.kharcha = JSON'],title="Write into it after every entry",text="The store keeps only text. JSON.stringify makes text out of the list, and JSON.parse makes a list out of the text."),
dict(file="sw.js",lines=['e.respondWith','caches.match("index.html")'],title="5. It opens without internet",text="This ready file keeps a copy of the app on your phone. If nothing answers, the copy opens.")],
chapters=ch,run_lead="The same idea in Python: a list, a total that is always counted from it, and a diary made of text. Run it, nothing to install.",
setup='''<li><b>Get the code</b><a href="files/make-app-on-phone.zip">Download the ZIP</a> on your phone (small, only this project). Open your Files app, tap the ZIP and choose Extract. You get the folder <code>kharcha</code>.</li>
<li><b>Install the editor</b>Acode is free, on the Play Store and on F-Droid. When it asks about updates or statistics, Cancel is fine.</li>
<li><b>One setting first</b>Acode, Settings, Editor Settings. Switch <code>Live autocompletion</code> off. Otherwise the editor writes its own words into your lines: <code>list</code> becomes <code>FileList</code>. Switch <code>Text wrap</code> on.</li>
<li><b>Open the folder</b>Open folder, the plus sign, Add path, Select folder. Choose <code>kharcha</code>, Use this folder, Allow, OK. Open it and tap the round tick.</li>
<li><b>Make an empty file</b>Side menu, the three dots of the folder, New file, <code>index.html</code>. Type a step, save with the disk sign, press play.</li>
<li><b>Put it on your home screen</b>Leave Acode open. In Chrome open this address, then three dots, Install app (or Add to Home screen).<div class="cmd"><span>127.0.0.1:8158/index.html</span><button>Copy</button></div></li>
<li><b>Prove it</b>Open <code>check_me.html</code> in Acode and hold the play sign. It tests your own file. 7 of 7 means that you solved the challenge too.</li>''',
know='''<div><h3>Where are my expenses?</h3><p>Only on your phone, inside Chrome. Clear Chrome's data or lose the phone, and they are gone.</p></div><div><h3>Can my friends use it?</h3><p>Not yet, the icon is only on your phone. Put the folder on a free website, for example GitHub Pages, and send the link. Everybody then has his own list on his own phone.</p></div><div><h3>I changed something. Why does the icon show the old app?</h3><p>The app takes new files only while Acode is running. Open Acode, press play, then open the icon once.</p></div><div><h3>The button does nothing</h3><p>A bracket or a quote is missing. Compare your file with the one in the folder <code>steps</code>. If you see 04025 instead of 65, the word <code>Number</code> is missing.</p></div><div><h3>Does it work on an iPhone?</h3><p>Acode is only for Android. The finished app also runs in Safari when it is on a website.</p></div><div><h3>Did you test it on a real phone?</h3><p>We filmed the whole way in one take on Android 14, the real system on a computer in the cloud: from the empty file to the start in airplane mode. On other phones the menus can look a little different.</p></div>''',
github="The kit, the file of every step, the checker and 20 tests, under the MIT licence.",turn="Change the colour in the first line of style.css, or count something else: sales of a shop, minutes of study, glasses of water.",
share="I built my own app with only a phone: ",needs="An Android phone with Chrome, the free editor Acode",seconds=round(tl['scenes'][-1]['end']))
json.dump(d,open(P+'post.json','w'),ensure_ascii=False,indent=1)
open(P+'run.py','w').write('''import json

diary = {}                                   # like localStorage: it keeps only text


def load():
    return json.loads(diary.get("kharcha", "[]"))


def add(amount):
    items = load()
    items.append(amount)
    diary["kharcha"] = json.dumps(items)     # the list becomes text


for amount in (40, 25, 150):
    add(amount)

print("In the diary:", diary["kharcha"])
print("App opened again, total:", sum(load()))
''')
open(P+'hero.html','w').write('''<style>.kp{max-width:330px;margin:0 auto;background:#05080f;border-radius:40px;padding:11px;box-shadow:0 0 0 2px #46618f}.kp .s{background:#0f1115;color:#e8e8e8;border-radius:30px;padding:26px 16px;height:540px;overflow:auto;text-align:center;box-sizing:border-box}.kp .m{font-size:52px;font-weight:700;color:var(--k);line-height:1.2;margin:8px 0 22px;overflow-wrap:anywhere}.kp input{width:100%;box-sizing:border-box;font-size:24px;text-align:center;padding:13px;background:#1b1e25;color:#fff;border:2px solid #333844;border-radius:14px}.kp .a{width:100%;border:0;border-radius:14px;background:var(--k);color:#0f1115;font:700 21px Inter,sans-serif;min-height:56px;margin:12px 0 18px;cursor:pointer}.kp ul{list-style:none;padding:0;margin:0;display:flex;flex-direction:column-reverse;gap:8px}.kp li{background:#1b1e25;border-radius:12px;padding:12px 16px;text-align:left;font-weight:600;font-size:19px}.kc{display:flex;gap:12px;justify-content:center;margin:16px 0 0}.kc button{width:44px;height:44px;border-radius:50%;border:3px solid var(--line);cursor:pointer}</style>
<div><div class="kp" id="kp" style="--k:#7ee0a1"><div class="s"><div class="m" id="km" aria-live="polite"></div><input id="ka" type="number" inputmode="numeric" aria-label="Amount in rupees"><button class="a" id="kb">Add</button><ul id="kl"></ul></div></div>
<div class="kc" id="kc"><button style="background:#7ee0a1" data-c="#7ee0a1" aria-label="Green"></button><button style="background:#ffb35c" data-c="#ffb35c" aria-label="Orange"></button><button style="background:#7ee7ff" data-c="#7ee7ff" aria-label="Blue"></button></div>
<p style="text-align:center;font-size:15px;color:var(--soft);margin:12px 0 0">Try it: add a number, or change the colour. This copy forgets everything when you leave the page. Yours will not.</p></div>
<script>{let L=[40,25];const q=i=>document.getElementById(i),d=()=>{q('km').textContent='\\u20B9'+L.reduce((a,b)=>a+b,0);q('kl').replaceChildren(...L.map(x=>{const l=document.createElement('li');l.textContent='\\u20B9'+x;return l}))};q('kb').onclick=()=>{const v=Number(q('ka').value);if(!(v>0)){q('ka').focus();return}L.push(v);q('ka').value='';d()};q('kc').onclick=e=>{const c=e.target.dataset.c;if(c)q('kp').style.setProperty('--k',c)};d()}</script>''')
open(P+'demo.html','w').write('''<style>.ls{display:grid;grid-template-columns:1fr 1fr;gap:clamp(26px,5vw,60px);align-items:start;margin-top:8px}.ls .b{border:1px solid var(--line);border-radius:16px;padding:20px 22px}.ls .b h3{margin:0 0 12px}.ls .n{display:flex;flex-wrap:wrap;gap:10px;min-height:52px;align-items:center}.ls .n b{background:#ffd43b;color:#13213a;border-radius:10px;padding:8px 14px;font-size:20px}.ls .n i{color:var(--soft);font-style:normal}.ls code.t{display:block;min-height:28px;font-size:20px;word-break:break-all}.lb{display:flex;flex-wrap:wrap;gap:12px;margin:18px 0}.lb button{min-height:48px;padding:0 20px;border-radius:12px;border:1px solid var(--line);background:none;color:inherit;font:600 17px Inter,sans-serif;cursor:pointer}.lb label{display:flex;gap:10px;align-items:center;font-weight:600;min-height:48px;cursor:pointer}.lb input{width:22px;height:22px;accent-color:var(--ok)}@media(max-width:860px){.ls{grid-template-columns:minmax(0,1fr)}}</style>
<section id="mistake"><div class="w"><h2>Why does the app forget everything?</h2><p class="lead">Add two entries, then press Reload. Now switch the diary on and try the same again.</p>
<div class="lb"><button id="la">Add an entry</button><button id="lr">&#8635; Reload the page</button><label><input type="checkbox" id="ld"> With localStorage</label></div>
<div class="ls"><div class="b"><h3>The list in the app</h3><div class="n" id="ln" aria-live="polite"></div></div><div class="b"><h3>The diary in the browser</h3><code class="t" id="lt"></code></div></div><p class="lead" id="lm" aria-live="polite" style="margin-top:18px"></p></div></section>
<script>{let L=[],T=null,k=0;const V=[40,25,150,60,90],q=i=>document.getElementById(i),d=m=>{q('ln').innerHTML=L.length?L.map(x=>`<b>${x}</b>`).join(''):'<i>empty</i>';q('lt').textContent=T===null?'nothing written':'"'+T+'"';q('lm').textContent=m};
q('la').onclick=()=>{L.push(V[k++%5]);if(q('ld').checked)T=JSON.stringify(L);d(q('ld').checked?'The entry is in the list, and the whole list is written into the diary.':'The entry is only in the list.')};
q('lr').onclick=()=>{const h=L.length;L=q('ld').checked&&T!==null?JSON.parse(T):[];d(L.length?'The page started again and read the diary. Nothing is lost.':h?'The page started again, and the list began empty. No error, but everything is gone.':'The page started again. The list was empty anyway.')};
q('ld').onchange=()=>{if(q('ld').checked&&L.length)T=JSON.stringify(L);if(!q('ld').checked)T=null;d(q('ld').checked?'Now the app writes into the diary after every entry.':'The app only has its list again.')};d('')}</script>''')
