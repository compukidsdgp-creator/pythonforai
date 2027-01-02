import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]
t={s['id']:s for s in json.load(open(R/'studio/build/pfa_claude_cronjob/timeline.json'))['scenes']}
at=lambda s,i,f,d=1.9: round(t[s]['steps'][i]+min(t[s]['lens'][i]*f,max(0,t[s]['lens'][i]-d))-t[s]['start'],1)
V={"clock":["hook",0,.1,[100,80,1620,860]],"late":["hook",0,.97,[100,80,1620,860]],"bars":["hook",1,.6,[60,40,1800,760]],"bars7":["hook",1,.97,[60,40,1800,860]],"live":["live",0,.92,[1280,20,620,980]],"break":["live",0,.25,[1280,20,620,450]],"list":["two",1,.5,[0,360,760,400]],"num":["sale",1,.9,[0,360,760,400]],"sold":["sale",0,.95,[60,60,1160,560]],"happy":["sale",1,.95,[1260,40,640,760]],"why":["sale",2,.95,[1260,40,640,940]],"code3":["three",0,.95,[20,0,960,420]],"note3":["three",0,.97,[1260,40,640,520]],"code20":["five",1,.97,[20,0,1060,820]],"found":["three",1,.6,[0,360,760,400]],"webbad":["dead",0,.95,[1260,40,640,820]],"crash":["dead",0,.8,[0,360,1240,400]],"try":["four",0,.97,[1260,40,640,620]],"phone":["five",2,.35,[1260,500,640,480]],"silent":["five",2,.9,[1260,540,640,300]],"ring":["six",3,.35,[0,60,1500,330]],"green":["six",3,.95,[0,60,1500,700]],"flow":["flow",1,.97,[0,180,1660,760]],"cron":["clock",1,.9,[90,120,1740,790]]}
views={k:[f"{v[0]}+{at(*v[:3])}",v[3],1.8] for k,v in V.items()}
END="पूरा वीडियो और फ़्री कोड हमारे यूट्यूब चैनल पर है — पाइथन फ़ॉर ए-आई।"
rs=[
dict(n=1,kind="hook",title="GitHub's alarm came 8 hours late ⏰ #shorts",text="We planned a daily job for 10:53 AM. It started at 7:20 PM. The repair is a bell from outside, and it is free.",tags=["github","python","automation","cronjob","githubactions"],
 say=["अलार्म आठ घंटे लेट!","लगाया सुबह दस तिरपन पर, बजा शाम सात बीस पर।","और यह एक दिन नहीं, हमारे यहाँ रोज़ हुआ।","गिटहब की अपनी घड़ी पर भरोसा मत कीजिए।","इलाज है क्रॉन-जॉब डॉट ऑर्ग, बाहर की एक फ़्री घंटी।","घंटी बजी, और गिटहब पाँच सेकंड में जाग गया।","अब आपका पाइथन समय पर चलता है, लैपटॉप बंद हो, तब भी।",END],
 screen=["Alarm: 8 hours late!","10:53 AM → 7:20 PM","Every single day","GitHub's own clock","A free bell from outside","Awake after 5 seconds","On time, laptop off","Full video + free code"],
 shots=[["late"],["clock"],["bars"],["bars7"],["cron"],["ring"],["flow"],["green"]]),
dict(n=2,kind="mistake",title="200 OK, but the shop is gone 😱 #shorts",text="Your program says 200, all fine. But the page is a For sale sign. Read the page, not only the number.",tags=["python","webdevelopment","requests","coding","pythonmistakes"],
 say=["दो सौ ओके, और दुकान ग़ायब!","किसी ने वेबसाइट का पता रिन्यू नहीं किया।","अब वहाँ लिखा है, यह पता बिकाऊ है।","पर पाइथन कहता है, दो सौ, सब ठीक।","दो सौ का मतलब है, कोई पेज मिला। सही पेज नहीं।","इलाज, पेज पर अपने शब्द ढूँढिए, जैसे फ़्रेश मैंगोज़।","शब्द नहीं मिले? तो प्रॉब्लम, पकड़ी गई।",END],
 screen=["200 OK, shop gone!","Nobody renewed it","“For sale”","Python: 200, fine?!","200 = some page came","Look for your words","Shop PROBLEM ✓","Full video + free code"],
 shots=[["num"],["break"],["sold"],["happy"],["why"],["code3"],["found"],["live"]]),
dict(n=3,kind="trick",title="A night watch for your website 🌙 #shorts",text="Twenty lines of Python look at your websites every morning, and say only what is new.",tags=["python","automation","telegrambot","github","learnpython"],
 say=["आप सोइए, पाइथन पहरा देगा!","यह हर सुबह आपकी वेबसाइटें खोलकर देखता है।","कोई वेबसाइट चुप है? यह रुकता नहीं, आगे जाता है।","यही ट्राय और एक्सेप्ट का काम है।","नई दिक़्क़त मिली, तो फ़ोन पर मैसेज।","कल वाली दिक़्क़त दोबारा नहीं बताता।","सिर्फ़ बीस लाइनें, आप ख़ुद लिख सकते हैं।",END],
 screen=["Sleep, Python watches","Every website, every morning","One is silent? Go on","try … except","New problem: a message","Old problem: silence","Only 20 lines","Full video + free code"],
 shots=[["live"],["flow"],["webbad"],["try"],["phone"],["silent"],["code20"],["green"]])]
json.dump(dict(id="pfa_claude_cronjob",views=views,reels=rs),open(R/'studio/reels/pfa_claude_cronjob.json','w'),ensure_ascii=False,indent=1)
