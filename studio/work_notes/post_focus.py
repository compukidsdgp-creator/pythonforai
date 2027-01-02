import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]; P=R/"blog/posts/phone-distraction/post.json"
tl=json.load(open(R/'studio/build/pfa_phone_distraction/timeline.json')); spec={s['id']:s for s in json.load(open(R/'studio/specs/pfa_phone_distraction.json'))['scenes']}
ch=[[0,spec['hook']['label']]]+[[round(s['start']),spec[s['id']]['label']] for s in tl['scenes'] if s['id'] not in('hook','intro')]
d=json.load(open(P)); st=lambda n,a,b,t,x:dict(file=n,lines=[a,b],title=t,text=x)
d.update(title="Phone distraction detector in Python: a YOLO project for beginners",h1="AI sees the phone in your hand, and tells it: put me down!",
dek="Type 23 lines of Python. A model finds your phone in the camera picture, a clock counts the seconds, and after five of them a message arrives.",
description="Build a phone distraction detector in Python with YOLO: 23 lines find the phone in your hand, count the seconds and send one message. No account, no key.",
card="23 lines of Python catch the phone in your hand and send: Put me down!",thumb_alt="Thumbnail: Phone while studying? AI catches it. Build it in Python",
tech="Computer vision",stack=["Python","YOLO","OpenCV","Telegram, if you want"],level="For beginners. You type every line, the steps are explained. No account, no key, and no camera at the beginning.",project="projects/phone-distraction/build_it",
files=[f"steps/step{n}.py" for n in("1_see","2_phone","3_seconds","4_patience","5_send")]+["camera.py","send.py","prompts.txt"],
steps=[st("step1_see.py","picture =","if not show","1. Let the model look","One picture after the other goes to the model, and the window shows what it found. In our sample it takes the hood of a jacket for a dog. AI can be wrong."),
st("step2_phone.py","result = model","phone =","2. Keep only the phone","The model knows 80 things. 0 is a person, 67 is a cell phone. Now <code>phone</code> is True or False, and the dog is gone."),
st("step3_seconds.py","now =","seconds =","3. Count the seconds","This looks right, and it is not. When the picture is blurred for a moment, the model finds no phone, and the clock starts again. Five seconds are never full."),
st("step4_patience.py","if phone:","start = None","4. Give it patience","<code>last</code> remembers when the phone was seen the last time. Only when it is gone for more than two seconds, the clock goes back to 0."),
st("step5_send.py","if seconds > 5","told = True","5. Say it once","Without <code>told</code> you would get a message for every picture. It becomes False again when the phone is away."),
st("camera.py","def read(self)","if self.file:","6. Your own camera","Write <code>Camera(0)</code> in the place of <code>Camera(\"sample.mp4\")</code>. This is the only change. <code>python camera.py</code> lists the cameras of your computer.")],
chapters=ch,run_lead="The clock of the project, in plain Python: a short list of pictures, and two ways to count. Nothing to install.",
setup='''<li><b>Get the kit</b><a href="files/phone-distraction.zip">Download the ZIP</a> (small, only this project) and extract it. You need VS Code and Python 3.9 or newer.</li>
<li><b>Install the packages</b>Double-click <code>start_here.bat</code>. On Mac and Linux: <code>sh start_here.sh</code>. The first time it loads the AI packages and the model: 5 to 10 minutes.</li>
<li><b>Type a step</b>In VS Code: File, Open Folder, <code>build_it</code>. Make a new file <code>my_focus.py</code>, type the step and run it. Stop with Q.<div class="cmd"><span>python my_focus.py</span><button>Copy</button></div></li>
<li><b>Check it</b>It tries your program with an invented camera and an invented clock. 6 of 7 means right, 7 of 7 means that you solved the challenge too.<div class="cmd"><span>python check_me.py</span><button>Copy</button></div></li>''',
know="<div><h3>It can be wrong</h3><p>In our test with 76 photos the model missed about one phone in five. A phone that only lies on the desk counts, too.</p></div><div><h3>Use it on yourself</h3><p>Or with a clear yes of the person in front of the camera. It is a study helper, not a tool for watching people.</p></div><div><h3>The pictures stay with you</h3><p>Nothing is saved, and only the text is sent. The project is AGPL-3.0, the same licence as Ultralytics YOLO.</p></div>",
github="The kit, the file of every step, the sample video, the checker and its tests. The larger version with a dashboard is there, too.",
turn="Count your pickups, then share how often you took the phone in one hour.",share="AI now catches me when I take my phone while studying, with 23 lines of Python: ",
needs="VS Code and Python 3.9+. A webcam later, if you want",seconds=round(tl['scenes'][-1]['end']))
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
