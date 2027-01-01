import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]
t={s['id']:s for s in json.load(open(R/'studio/build/pfa_free_website/timeline.json'))['scenes']}
at=lambda s,i,f,d=1.9: round(t[s]['steps'][i]+min(t[s]['lens'][i]*f,max(0,t[s]['lens'][i]-d))-t[s]['start'],1)      # a shot runs on for 1.8 seconds: it must stay inside its line
V={"dial":["hook",0,.15,[20,60,1200,930]],"back":["hook",0,.7,[20,60,1200,930]],"radio":["hook",1,.3,[20,60,1200,900]],"count":["hook",1,.97,[1280,50,610,920]],"two":["hook",2,.97,[90,60,1740,900]],"first":["one",1,.9,[0,0,1240,560]],"open":["one",2,.9,[0,0,1000,520]],
"facts":["two",1,.9,[0,0,1240,940]],"ask":["two",2,.97,[50,80,1150,640]],"plain":["three",0,.8,[1260,10,650,530]],"line":["three",0,.97,[1260,540,650,200]],"look":["three",1,.7,[0,100,1220,880]],"blur":["four",1,.9,[0,60,1220,920]],"rain":["four",2,.7,[0,60,1220,920]],
"win":["five",1,.5,[0,0,1220,1000]],"gone":["gone",0,.98,[0,150,1230,700]],"names":["gone",1,.9,[200,40,1520,760]],"diff":["gone",2,.97,[40,40,1840,930]],"fixed":["six",0,.97,[0,0,1220,920]],"code":["six",1,.9,[0,10,1290,960]],
"idea":["look",0,.97,[90,90,1740,680]],"bad":["look",1,.6,[140,60,1640,250]],"good":["look",1,.97,[140,300,1640,490]],"swap":["look",2,.97,[140,110,1640,640]],"phone":["phone",1,.35,[170,20,470,960]],"phone2":["phone",1,.9,[170,20,470,960]],"up":["online",1,.9,[190,100,1540,760]],"live":["online",2,.95,[190,100,1540,760]]}
views={k:[f"{v[0]}+{at(*v[:3])}",v[3],1.8] for k,v in V.items()}
END="पूरा वीडियो और फ़्री कोड हमारे यूट्यूब चैनल पर है — पाइथन फ़ॉर ए-आई।"
rs=[
dict(n=1,kind="hook",title="This radio is a website 📻 #shorts",text="18 lines, one evening, and no money. Turn the dial, and every station opens a new story. Free code and every step in the full video.",tags=["website","html","github","ai","learntocode"],
 say=["यह रेडियो नहीं, एक वेबसाइट है!","डायल घुमाइए, हर स्टेशन पर नई कहानी।","बीच में रुकिए, तो रेडियो की तरह सब धुँधला।","और यह फ़ोन पर भी चलती है, अँगूठे से।","इसमें सिर्फ़ अठारह लाइनें आप लिखते हैं।","एक लाइन रूप लाती है, और एक लाइन यह डायल।","फिर गिटहब पेजेस इसे फ़्री में ऑनलाइन कर देता है।",END],
 screen=["This is a website","Turn the dial","Between two stations: noise","It works under your thumb","You type 18 lines","1 line: look. 1 line: dial","Online, free","Full video + free code"],
 shots=[["dial"],["back"],["blur"],["phone"],["code"],["look"],["live"],["rain"]]),
dict(n=2,kind="mistake",title="Why did my picture disappear online? 😮 #shorts",text="It works on the laptop, and it is gone on GitHub. The reason: radio.jpg is not Radio.JPG.",tags=["html","website","github","codingmistakes","learntocode"],
 say=["लैपटॉप पर तस्वीर है, ऑनलाइन ग़ायब!","फ़ाइल वही, कोड वही। फिर गिटहब पर क्या हो गया?","ये दो नाम देखिए। कुछ दिखा?","एक में छोटे अक्षर हैं, एक में बड़े।","विंडोज़ को फ़र्क़ नहीं पड़ता। गिटहब को पड़ता है।","इलाज आसान है। नाम ठीक वैसे लिखिए, जैसा फ़ाइल का है।","और तस्वीर वापस आ गई!",END],
 screen=["Laptop ✓  Online ✗","The same file, the same code","Look at every letter","radio.jpg ≠ Radio.JPG","Windows: same. GitHub: different","Write the name exactly","The picture is back","Full video + free code"],
 shots=[["two"],["win"],["names"],["diff"],["diff","gone"],["code"],["fixed"],["dial"]]),
dict(n=3,kind="trick",title="Stop typing “make it modern” 🛑 #shorts",text="Name one thing from your work, its colours and the width of a phone. Then the AI gives you a page that nobody else has.",tags=["claudeai","prompt","webdesign","ai","learntocode"],
 say=["ए-आई सबको एक जैसी वेबसाइट देता है। क्यों?","क्योंकि सब लिखते हैं, सुंदर और मॉडर्न बनाओ।","अपने काम की एक चीज़ चुनिए। फ़ीता, शेल्फ़, या स्कोरबोर्ड।","अब प्रॉम्प्ट में वो चीज़, उसके रंग, और फ़ोन की चौड़ाई लिखिए।","यह सादा पेज था, हरे रेडियो वाले प्रॉम्प्ट से पहले।","और यह उसके बाद। शब्द वही, रूप नया!","आप रेडियो की जगह क्या रखेंगे?",END],
 screen=["The same page for everybody?","“Modern and beautiful”","One thing from YOUR work","Thing + colours + 390 pixels","Before","After: the same words","What would you choose?","Full video + free code"],
 shots=[["bad"],["bad"],["idea"],["good"],["plain"],["look"],["radio"],["back"]])]
for r in rs: assert len(r['say'])==len(r['screen'])==len(r['shots'])==8
json.dump(dict(id="pfa_free_website",views=views,reels=rs),open(R/'studio/reels/pfa_free_website.json','w'),ensure_ascii=False,indent=1)
