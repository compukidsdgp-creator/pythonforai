import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]; P=R/"blog/posts/rain-alert/post.json"
tl=json.load(open(R/'studio/build/pfa_weather_alert/timeline.json')); spec={s['id']:s for s in json.load(open(R/'studio/specs/pfa_weather_alert.json'))['scenes']}
ch=[[0,spec['hook']['label']]]+[[round(s['start']),spec[s['id']]['label']] for s in tl['scenes'] if s['id'] not in('hook','intro')]
d=json.load(open(P)); st=lambda n,a,b,t,x:dict(file=n,lines=[a,b],title=t,text=x)
d.update(title="Weather app in Python: a rain alert with a free API",h1="Your phone says: take an umbrella! Before it rains",
dek="Type 20 lines of Python. They ask a free weather service about your city, and only when rain is likely today, a message comes.",
description="Build a weather app in Python with a free weather API and no key: 20 lines find the rainy hours of today, send a message and run every morning on GitHub.",
card="20 lines of Python tell you to take an umbrella, only when rain is likely.",thumb_alt="Thumbnail: Rain alert, your phone tells you. A free weather API in Python",
tech="Python and APIs",stack=["Python","Open-Meteo API","GitHub Actions","Telegram, if you want"],level="For beginners. You type every line, the steps are explained. No account and no key until the last step.",project="projects/rain-alert/build_it",
files=[f"steps/step{n}.py" for n in("1_ask","2_hour","3_time","4_rain","5_send")]+["places.py","send.py","rain.yml","prompts.txt"],
steps=[st("step1_ask.py","question = find","data =","1. Ask the sky","<code>find</code> turns the name of the city into two numbers on the map. <code>requests.get</code> sends the question and brings the answer back. Open-Meteo needs no sign-up and no key."),
st("step2_hour.py","now =","print(city","2. Look at the time in the answer","In the video the clock says 8:30 in the morning, and the program says 3:00 at night. There is no error. The service answers in London time."),
st("step3_time.py",'question["timezone"]','question["timezone"]',"3. Repair it with one line","<code>auto</code> means the time of the city. The line must stand above <code>requests.get</code>, or the question goes out without it."),
st("step4_rain.py","today =","wet.append","4. Find the rainy hours of today","Three conditions: after now, today, and a chance of 60 percent or more. The number at 15:00 is for the hour before it, from 14:00 to 15:00."),
st("step5_send.py","if wet:","print(\"No rain","5. Speak only when it matters","On a dry day the phone stays silent. Without a bot the message arrives on a practice phone, a window on your computer."),
st("rain.yml","schedule:","workflow_dispatch","6. Every morning, with the laptop off","GitHub starts your program. Its clock is GMT: 1:17 there is 6:47 in the morning in India. READ_ME_FIRST.txt has every click.")],
chapters=ch,run_lead="The three conditions in plain Python, with an invented day. Change the chances, then run it again. Nothing to install.",
setup='''<li><b>Get the kit</b><a href="files/rain-alert.zip">Download the ZIP</a> (small, only this project) and extract it. You need VS Code and Python 3.9 or newer.</li>
<li><b>Install the package</b>Double-click <code>start_here.bat</code>. On Mac and Linux: <code>sh start_here.sh</code>. It tells you whether all is ready.</li>
<li><b>Type a step</b>In VS Code: File, Open Folder, <code>build_it</code>. Make a new file <code>my_rain.py</code>, type the step and run it.<div class="cmd"><span>python my_rain.py</span><button>Copy</button></div></li>
<li><b>Check it</b>It does not rain every day, so the checker brings an invented sky. 6 of 7 means right, 7 of 7 means that you solved the challenge too.<div class="cmd"><span>python check_me.py</span><button>Copy</button></div></li>''',
know="<div><h3>A chance, not a promise</h3><p>60 percent means: in 60 of 100 such hours it rains.</p></div><div><h3>GitHub can be late</h3><p>A planned run can start hours later: five daily jobs of ours came 4 to 9 hours late. The free clock cron-job.org rings on time, our night watch lesson shows it. In a public repository the plan pauses after 60 days without a change.</p></div><div><h3>The token is secret</h3><p>Who has it can use your bot. It belongs into the Secrets, never into a file. Weather data by Open-Meteo.com, CC BY 4.0.</p></div>",
github="The kit, the file of every step, the checker and its tests. The larger version with a dashboard is there, too.",
turn="Put all rainy hours into the message, then share your city.",share="My phone now tells me to take an umbrella before it rains, with 20 lines of Python: ",
needs="VS Code, Python 3.9+ and internet",seconds=round(tl['scenes'][-1]['end']))
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
