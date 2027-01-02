import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]; P=R/"blog/posts/person-alert/post.json"
tl=json.load(open(R/'studio/build/pfa_person_alert/timeline.json')); spec={s['id']:s for s in json.load(open(R/'studio/specs/pfa_person_alert.json'))['scenes']}
ch=[[0,spec['hook']['label']]]+[[round(s['start']),spec[s['id']]['label']] for s in tl['scenes'] if s['id'] not in('hook','intro')]
d=json.load(open(P)); st=lambda n,a,b,t,x:dict(file=n,lines=[a,b],title=t,text=x)
d.update(title="Person detection in Python: a photo alert from your own door",h1="Who is at my door? AI sends one clear photo",
dek="Type 24 lines of Python. A model finds the person in the camera picture, waits for a good photo, and sends it to your phone, once. Every tool is free.",
description="Build a person detection alert in Python with YOLO: 24 lines find the person at your door and send one clear photo. An old Android phone is the camera.",
card="24 lines of Python see who is at your door and send one clear photo.",thumb_alt="Thumbnail: Someone at your door? AI sends a photo. Build it in Python",
tech="Computer vision",stack=["Python","YOLO","OpenCV","Telegram, if you want"],level="For beginners. You type every line, the steps are explained. No account, no key, and no camera at the beginning.",project="projects/person-alert/build_it",
files=[f"steps/step{n}.py" for n in("1_see","2_photo","3_send","4_pause","5_better")]+["camera.py","send.py","prompts.txt"],
steps=[st("step1_see.py","picture =","if not show","1. Let the model count","<code>classes=[0]</code> means only people. <code>conf=0.5</code> means that the model must be at least 50% sure. <code>len(result.boxes)</code> is the number of people."),
st("step2_photo.py","if people:","result.save","2. Keep a photo","The name of the file is the time: 11-01-39.jpg was taken at 11:01 and 39 seconds. The folder is made by itself."),
st("step3_send.py","if people:","send(","3. Send it, and see the flood","This works, and it is not right. The camera gives several pictures every second, so one visitor brought us 78 messages."),
st("step4_pause.py","now =","last = now","4. Say it once, then be quiet","<code>last</code> remembers when the last message was sent. 20 seconds are good for trying. At home write 300, five minutes."),
st("step5_better.py","if people:","if seen >","5. Wait for a good photo","The first picture shows only a foot at the edge. <code>seen</code> counts in how many pictures in a row the person is there. More than ten: now the whole person is in the photo."),
st("camera.py","class Camera","if not path","6. An old phone is the camera","With the free Android app IP Webcam, write the address of your phone: <code>Camera(\"http://login:password@192.168.1.7:8080/video\")</code>. Phone and computer need the same Wi-Fi.")],
chapters=ch,run_lead="The two rules of the guard in plain Python: wait for a good photo, then be quiet. Change the numbers, then run it again. Nothing to install.",
setup='''<li><b>Get the kit</b><a href="files/person-alert.zip">Download the ZIP</a> (small, only this project) and extract it. You need VS Code and Python 3.9 or newer.</li>
<li><b>Install the packages</b>Double-click <code>start_here.bat</code>. On Mac and Linux: <code>sh start_here.sh</code>. The first time it loads the AI packages and the model: 5 to 10 minutes.</li>
<li><b>Type a step</b>In VS Code: File, Open Folder, <code>build_it</code>. Make a new file <code>my_guard.py</code>, type the step and run it. Stop with Q.<div class="cmd"><span>python my_guard.py</span><button>Copy</button></div></li>
<li><b>Check it</b>It brings an invented door with two visits and a dog. 6 of 7 means right, 7 of 7 means that you solved the challenge too.<div class="cmd"><span>python check_me.py</span><button>Copy</button></div></li>''',
know="<div><h3>Only your own door</h3><p>Tell the people who live there. Never hide the camera, and never point it at the street, a neighbour or a bathroom.</p></div><div><h3>It can be wrong</h3><p>It can miss a person in the dark or far away, and it works only while your computer runs. It is a learning project, not an alarm system.</p></div><div><h3>Where are the photos?</h3><p>In the folder photos on your computer. With your own Telegram bot they also go through Telegram's servers. The project is AGPL-3.0, the same licence as Ultralytics YOLO.</p></div>",
github="The kit, the file of every step, the sample video, the checker and its tests. The larger version with a dashboard is there, too.",
turn="Let the guard wake only at night. Then tell us: and, or or?",share="AI now sends me a photo when someone is at my door, with 24 lines of Python: ",
needs="VS Code and Python 3.9+. An old Android phone or a webcam later, if you want",seconds=round(tl['scenes'][-1]['end']))
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
