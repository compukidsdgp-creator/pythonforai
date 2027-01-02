import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]
t={s['id']:s for s in json.load(open(R/'studio/build/pfa_weather_alert/timeline.json'))['scenes']}
at=lambda s,i,f,d=.9: round(t[s]['steps'][i]+min(t[s]['lens'][i]*f,max(0,t[s]['lens'][i]-d))-t[s]['start'],1)
V={"phone":["hook",1,.2,[1380,20,520,900]],"both":["hook",1,.4,[0,0,1900,900]],"clocks":["why",1,.95,[80,90,1760,680]],"london":["why",0,.95,[80,90,1760,680]],"wrong":["two",1,.4,[0,690,560,250]],"code1":["one",1,.95,[0,0,1240,640]],"ask":["one",2,.6,[0,0,1240,1000]],"api":["one",2,.95,[1240,30,680,560]],"auto":["three",0,.95,[0,0,1240,660]],"autocard":["three",0,.95,[1240,30,680,420]],"agree":["three",1,0.4,[0,690,560,250]],"three":["four",1,1,[1240,30,680,440]],"empty":["four",2,.6,[1240,30,680,300]],"rain":["four",1,.95,[0,0,1240,640]],"sg":["five",1,.9,[1240,30,680,360]],"cron":["six",2,.7,[1240,30,680,440]],"git":["six",1,.9,[1122,10,798,760]],"yml":["six",0,.9,[0,0,1120,900]]}
views={k:[f"{v[0]}+{at(*v[:3])}",v[3],1.8] for k,v in V.items()}
END="पूरा वीडियो और फ़्री कोड हमारे यूट्यूब चैनल पर है — पाइथन फ़ॉर ए-आई।"
rs=[
dict(n=1,kind="hook",title="My phone tells me before it rains ☔ #shorts",text="20 lines of Python ask a free weather API. The message comes only on rainy days. Free code and every step in the full video.",tags=["python","weather","api","automation","learnpython"],
 say=["फ़ोन ख़ुद कहता है, छाता ले लो!","सिर्फ़ बारिश वाले दिन। सूखे दिन फ़ोन चुप रहता है।","पाइथन एक फ़्री मौसम सेवा से पूछता है।","हर घंटे की संभावना आती है, साठ से ऊपर यानी बारिश।","तीन शर्तें, और सही घंटा मिल गया।","हर सुबह गिटहब इसे चलाता है, लैपटॉप बंद हो, तब भी।","आपके घर में यह मैसेज किसे चाहिए?",END],
 screen=["Take an umbrella!","Only when it rains","A free weather API","60% or more = rain","After now, today, 60+","The laptop can be off","Who needs this message?","Full video + free code"],
 shots=[["phone"],["empty"],["code1"],["rain"],["three"],["git"],["phone"],["both"]]),
dict(n=2,kind="mistake",title="This Python app is 5 hours 30 minutes wrong 😳 #shorts",text="No error, just the wrong time: the API answers in London time. One line repairs it.",tags=["python","pythonmistakes","api","timezone","coding"],
 say=["साढ़े पाँच घंटे ग़लत, कोई एरर नहीं!","घड़ी में सुबह के साढ़े आठ, और प्रोग्राम कहता है, रात के तीन।","वजह यह है। जवाब जी-एम-टी में, यानी लंदन के समय में आता है।","बारिश दोपहर ढाई बजे, और आपको पता चला सुबह नौ बजे।","इलाज सिर्फ़ एक लाइन। टाइमज़ोन बराबर ऑटो।","पर गेट वाली लाइन से पहले, वरना असर नहीं होगा।","अब दोनों घड़ियाँ साथ हैं।",END],
 screen=["Wrong time, no error","8:30 AM or 3:00 AM?","It answers in London time","You get wet","timezone = auto","Above requests.get","Both clocks agree","Full video + free code"],
 shots=[["clocks"],["wrong"],["london"],["clocks"],["auto"],["autocard"],["agree"],["both"]]),
dict(n=3,kind="trick",title="What is an API? See it in 8 lines of Python 🌦️ #shorts",text="Ask a question over the internet, get the real temperature of your city back. Free, no key.",tags=["python","api","whatisapi","learnpython","coding"],
 say=["ए-पी-आई क्या है? आठ लाइनों में देखिए।","शहर का नाम लिखिए, और सवाल, अभी कितना तापमान है।","रिक्वेस्ट्स गेट सवाल भेजता है, और जवाब लाता है।","यह असली तापमान है, इसी समय का।","यानी एक प्रोग्राम दूसरे प्रोग्राम को जवाब देता है।","कोई अकाउंट नहीं, कोई चाबी नहीं।","आप मौसम से सबसे पहले क्या पूछेंगे?",END],
 screen=["What is an API?","Your city, your question","Ask over the internet","Real, and from now","A program answers a program","No account, no key","What would you ask?","Full video + free code"],
 shots=[["api"],["code1"],["code1"],["ask"],["api"],["ask"],["sg"],["both"]])]
json.dump(dict(id="pfa_weather_alert",views=views,reels=rs),open(R/'studio/reels/pfa_weather_alert.json','w'),ensure_ascii=False,indent=1)
