import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]
t={s['id']:s for s in json.load(open(R/'studio/build/pfa_phone_distraction/timeline.json'))['scenes']}
at=lambda s,i,f,d=1.9: round(t[s]['steps'][i]+min(t[s]['lens'][i]*f,max(0,t[s]['lens'][i]-d))-t[s]['start'],1)
V={"caught":["hook",0,.5,[40,30,1000,860]],"phone":["hook",1,.2,[1380,20,520,900]],"win":["hook",1,.35,[40,30,1300,880]],"zero":["why",0,.38,[0,0,1240,830]],"blur":["why",1,.6,[0,0,1240,830]],"card0":["why",0,.9,[1240,30,680,420]],"blurcard":["why",1,.6,[1240,30,680,420]],"numbers":["two",0,.9,[1240,30,680,420]],"never":["why",2,.8,[1240,30,680,440]],"code1":["one",1,.9,[0,0,1240,700]],"dog":["one",2,.5,[0,0,1240,700]],"dogcard":["one",2,.85,[1240,30,680,420]],"only":["two",0,.9,[0,0,1240,640]],"yes":["two",1,.4,[0,0,1240,830]],"fix":["four",0,.95,[0,0,1240,820]],"goes":["four",1,.9,[0,0,1240,830]],"msg":["five",0,.97,[0,0,1240,820]],"cam":["six",0,.9,[0,0,1240,720]]}
views={k:[f"{v[0]}+{at(*v[:3])}",v[3],1.8] for k,v in V.items()}
END="पूरा वीडियो और फ़्री कोड हमारे यूट्यूब चैनल पर है — पाइथन फ़ॉर ए-आई।"
rs=[
dict(n=1,kind="hook",title="AI catches you with your phone 📵 #shorts",text="23 lines of Python: YOLO finds the phone in your hand and a message says Put me down! Free code and every step in the full video.",tags=["python","yolo","ai","studytips","learnpython"],
 say=["पढ़ते समय फ़ोन? ए-आई ने पकड़ लिया!","पाँच सेकंड, और मैसेज आ गया, मुझे नीचे रखो।","कैमरा तस्वीर देता है, और योलो उसमें फ़ोन ढूँढता है।","पाइथन सेकंड गिनता है।","पाँच से ज़्यादा हुए, तो एक मैसेज।","सिर्फ़ तेईस लाइनें, और तस्वीर कंप्यूटर में ही रहती है।","आप एक घंटे में कितनी बार फ़ोन उठाते हैं?",END],
 screen=["Phone while studying? Caught!","Put me down!","AI finds the phone","Python counts","One message","23 lines of Python","How often do you pick it up?","Full video + free code"],
 shots=[["caught"],["phone"],["win"],["goes"],["phone"],["msg"],["caught"],["cam"]]),
dict(n=2,kind="mistake",title="Why does my AI timer go back to 0? 🤯 #shorts",text="The phone is in the hand, and the clock says 0 again. One blurred picture is the reason, one line is the repair.",tags=["python","yolo","computervision","pythonmistakes","coding"],
 say=["फ़ोन हाथ में है, पर घड़ी फिर शून्य!","दो, तीन, चार, और फिर शून्य। बार-बार।","वजह देखिए। हाथ हिला, और तस्वीर धुंधली हो गई।","एक पल के लिए मॉडल को फ़ोन नहीं दिखा।","पाँच सेकंड कभी पूरे नहीं होते।","इलाज है सब्र। दो सेकंड से ज़्यादा ग़ायब, तभी शून्य।","अब घड़ी चलती रहती है।",END],
 screen=["Phone in hand. Clock: 0?","3 … 4 … 0 again","One blurred picture","The AI missed the phone","Never 5 seconds","Wait 2 seconds first","Now it goes on","Full video + free code"],
 shots=[["zero"],["card0"],["blur"],["blurcard"],["never"],["fix"],["goes"],["msg"]]),
dict(n=3,kind="trick",title="AI thinks this hood is a dog 🐕 #shorts",text="YOLO knows 80 things, and it can be wrong. Tell it what to look for: 0 is a person, 67 is a cell phone.",tags=["python","ai","yolo","objectdetection","learnpython"],
 say=["ए-आई को यहाँ कुत्ता दिखता है!","असल में वो जैकेट की टोपी है।","ए-आई ग़लत भी होता है, इसलिए उसे बताइए, क्या देखना है।","योलो अस्सी चीज़ें पहचानता है। हमें सिर्फ़ दो चाहिए।","शून्य, यानी इंसान, और सड़सठ, यानी सेल फ़ोन।","कुत्ता ग़ायब, और फ़ोन पकड़ा गया!","आपके ए-आई ने सबसे मज़ेदार ग़लती क्या की?",END],
 screen=["AI sees a dog here?","It is the hood of a jacket","Tell it what to look for","80 things. We need 2","0 = person, 67 = phone","No dog. Phone found","Your funniest AI mistake?","Full video + free code"],
 shots=[["dog"],["dogcard"],["code1"],["only"],["numbers"],["yes"],["dog"],["msg"]])]
json.dump(dict(id="pfa_phone_distraction",views=views,reels=rs),open(R/'studio/reels/pfa_phone_distraction.json','w'),ensure_ascii=False,indent=1)
