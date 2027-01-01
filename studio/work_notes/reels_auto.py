import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]
t={s['id']:s for s in json.load(open(R/'studio/build/pfa_excel_auto/timeline.json'))['scenes']}
at=lambda s,i,f,d=1.9: round(t[s]['steps'][i]+min(t[s]['lens'][i]*f,max(0,t[s]['lens'][i]-d))-t[s]['start'],1)
V={"comes":["hook",0,.15,[900,0,980,815]],"phone":["hook",0,.9,[1380,20,520,900]],"open":["hook",1,.5,[0,60,1400,800]],"desk":["six",1,.3,[300, 0, 1100, 815]],"wait":["six",1,.8,[500, 0, 1100, 815]],"came":["six",2,.6,[900,0,980,815]],"cmd":["six",0,.9,[0,60,1240,930]],
"code1":["one",1,.9,[0,0,1240,640]],"sum":["one",2,.6,[0,0,1240,1000]],"nov":["two",1,.9,[1240, 30, 680, 420]],"dates":["why",0,.97,[80,40,1760,800]],"err":["why",2,.5,[1240, 30, 680, 410]],"fix":["three",0,.95,[0,0,1240,720]],"feb":["three",1,.6,[1250,40,660,420]],"sheet":["four",2,.6,[0,0,1240,810]],"final":["five",0,.97,[0,0,1240,820]],"send":["five",1,.5,[1000, 0, 900, 815]],"check":["check",1,.95,[0,0,1240,900]]}
views={k:[f"{v[0]}+{at(*v[:3])}",v[3],1.8] for k,v in V.items()}
END="पूरा वीडियो और फ़्री कोड हमारे यूट्यूब चैनल पर है — पाइथन फ़ॉर ए-आई।"
rs=[
dict(n=1,kind="hook",title="My Excel report comes by itself every morning 📗 #shorts",text="15 lines of Python make the report, and Windows starts them every day. Free code and every step in the full video.",tags=["python","excel","automation","pandas","learntocode"],
 say=["किसी ने कुछ नहीं दबाया, रिपोर्ट आ गई!","कल की बिक्री, और एक्सेल फ़ाइल, चार्ट के साथ।","पाइथन लिस्ट पढ़ता है, और पैसा जोड़ता है।","फिर सुंदर एक्सेल रिपोर्ट बनाता है, और भेज देता है।","और एक कमांड, जो विंडोज़ से कहता है, रोज़ चलाओ।","अब हाथ हटाइए, समय होते ही वो ख़ुद आती है।","आपकी रिपोर्ट कितने बजे आए? कमेंट में लिखिए।",END],
 screen=["Nobody pressed a key","The numbers, with a chart","15 lines of Python","Report made, and sent","One command: every day","It comes by itself","At what time is yours?","Full video + free code"],
 shots=[["comes"],["open"],["code1"],["sheet"],["cmd"],["came"],["phone"],["final"]]),
dict(n=2,kind="mistake",title="This Python mistake waits until the 13th 😳 #shorts",text="11/02 is 11 February for us, and 2 November for pandas. No error, until day 13. One word repairs it: format.",tags=["python","pandas","datetime","pythonmistakes","learnpython"],
 say=["यह ग़लती तेरह तारीख़ तक छुपी रहती है!","रिपोर्ट कहती है, दो नवंबर। लिस्ट में तो फ़रवरी है।","ग्यारह, दो। हम पढ़ते हैं ग्यारह फ़रवरी, पांडाज़ दो नवंबर।","बारह तारीख़ तक कोई एरर नहीं, बारह महीने होते हैं।","तेरह को प्रोग्राम बंद! तेरहवाँ महीना नहीं होता।","इलाज, फ़ॉर्मेट ख़ुद लिखिए। दिन, महीना, साल।","अब तारीख़ सही है, हर दिन।",END],
 screen=["Hidden until the 13th","2 November?","11/02: who is right?","12 months, no error","Day 13: it stops","format = day, month, year","Right, every day","Full video + free code"],
 shots=[["err"],["nov"],["dates"],["dates"],["err"],["fix"],["feb"],["sheet"]]),
dict(n=3,kind="trick",title="Make Windows run your Python every day ⏰ #shorts",text="The Task Scheduler is already on your computer. It starts your program every day, also when you forget it.",tags=["python","windows","automation","taskscheduler","pythontips"],
 say=["पाइथन प्रोग्राम रोज़ ख़ुद चले? ऐसे।","विंडोज़ में टास्क शेड्यूलर पहले से है, और फ़्री है।","एक कमांड, और उसके बाद समय।","हमने तीन मिनट बाद का समय लिखा, और हाथ हटा लिए।","और रिपोर्ट आ गई, बिना किसी क्लिक के।","कंप्यूटर बंद था? तो चालू करने के बाद आ जाती है।","आप सबसे पहले क्या ऑटोमेट करेंगे?",END],
 screen=["Python, every day, by itself","Windows can do it, free","One command + the time","Hands off. Wait","It came, without a click","Was it off? It comes later","What will you automate?","Full video + free code"],
 shots=[["came"],["desk"],["cmd"],["wait"],["came"],["send"],["sheet"],["open"]])]
json.dump(dict(id="pfa_excel_auto",views=views,reels=rs),open(R/'studio/reels/pfa_excel_auto.json','w'),ensure_ascii=False,indent=1)
