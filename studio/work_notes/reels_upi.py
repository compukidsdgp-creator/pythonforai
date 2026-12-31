import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]
t={s['id']:s for s in json.load(open(R/'studio/build/pfa_upi_scams/timeline.json'))['scenes']}
at=lambda s,i,f: round(t[s]['steps'][i]+t[s]['lens'][i]*f-t[s]['start'],1)
SG=[960,0,840,1000]; WD=[110,0,1700,1000]; CO=[0,0,1240,1000]
V={"msg":["hook",0,.5,[150,30,640,940]],"red":["hook",1,.72,SG],"redw":["three",2,.5,WD],"line":["one",1,.9,[0,560,1240,400]],"parts":["one",2,.92,[0,0,1920,1000]],"code":["six",5,.6,[0,0,1450,960]],
"own":["four",2,.4,WD],"fool":["fooled",1,.3,WD],"wrong":["fooled",1,.95,WD],"both":["fooled",2,.5,[200,20,1520,900]],"why":["why",1,.9,[120,560,1700,400]],"caught":["five",1,.5,WD],
"power":["six",3,.3,WD],"hindi":["yours",1,.3,WD],"rule":["plan",0,.7,[80,280,1760,640]]}
views={k:[f"{v[0]}+{at(*v[:3])}",v[3],1.8] for k,v in V.items()}
END="पूरा वीडियो और फ़्री कोड हमारे यूट्यूब चैनल पर है — पाइथन फ़ॉर ए-आई।"
rs=[
dict(n=1,kind="hook",title="“Scan to get your refund”: my Python says NO 🚨 #shorts",text="The message promises Rs 4,999. The code takes Rs 4,999. 17 lines of Python show the truth before you pay. All names are invented.",tags=["upiscam","qrcode","python","cybersafety","learntocode"],
 say=["रिफ़ंड चाहिए? बस यह कोड स्कैन कीजिए!","रुकिए। पहले पाइथन से पूछते हैं।","लाल बत्ती! पैसे मिलेंगे नहीं, चार हज़ार नौ सौ निन्यानवे कटेंगे।","क्यूआर कोड के अंदर बस टेक्स्ट होता है।","और उसमें लिखा है, पे। यानी पैसे दो।","सत्रह लाइनें, और हर कोड का सच सामने।","पैसे लेने के लिए न स्कैन, न पिन। यह घर में सबको बताइए।",END],
 screen=["Scan to get your refund?","Ask Python first","You will PAY Rs 4999","A QR code is only text","upi://pay = pay money","17 lines of Python","To receive money: no scan, no PIN","Full video + free code"],
 shots=[["msg"],["msg"],["red"],["line"],["parts"],["code"],["rule"],["hindi"]]),
dict(n=2,kind="mistake",title="This sticker fooled my Python program 😱 #shorts",text="Same shop name, another UPI ID. My program compared the wrong thing. The repair is one line.",tags=["python","codingmistakes","qrcode","upiscam","smallbusiness"],
 say=["यह स्टिकर मेरे पाइथन प्रोग्राम को धोखा दे गया!","यह आशा की दुकान का असली कोड है। हरी बत्ती।","रात में किसी ने ऊपर अपना कोड चिपका दिया। फिर भी हरी!","दोनों में फ़र्क़ क्या है?","नाम एक ही है। पर यूपीआई आईडी अलग।","नाम कोई भी लिख सकता है। पैसे आईडी पर जाते हैं।","अब प्रोग्राम आईडी मिलाता है, और चोरी पकड़ी गई।",END],
 screen=["It fooled my program","The real code: green","A stranger's sticker: green too!","What is different?","Same name, another UPI ID","The money follows the ID","Compare the ID: caught","Full video + free code"],
 shots=[["wrong"],["own"],["fool"],["both"],["why"],["why"],["caught"],["redw"]]),
dict(n=3,kind="trick",title="What is really inside a UPI QR code? 🔍 #shorts",text="pa, am and tn: three short names tell you who gets the money, how much, and which part is only a message.",tags=["qrcode","upi","python","techfacts","learntocode"],
 say=["क्यूआर कोड के अंदर क्या लिखा होता है?","पाइथन की तीन लाइनों से पढ़ लेते हैं।","पी-ए, यानी पैसे किसे जाएँगे। ए-एम, यानी कितने।","और टी-एन? वो सिर्फ़ एक मैसेज है।","ठग वहीं लिखता है, रिफ़ंड पाने के लिए स्कैन करो।","कभी-कभी यह पेमेंट होता ही नहीं, किसी वेबसाइट का पता होता है।","इसलिए मैसेज नहीं, आईडी और रक़म पढ़िए।",END],
 screen=["What is inside a QR code?","Three lines of Python","pa = who, am = how much","tn = only a message","The lie stands there","Sometimes it is a website","Read the ID and the amount","Full video + free code"],
 shots=[["msg"],["line"],["parts"],["parts"],["msg"],["power"],["redw"],["code"]])]
for r in rs: assert len(r['say'])==len(r['screen'])==len(r['shots'])==8
json.dump(dict(id="pfa_upi_scams",views=views,reels=rs),open(R/'studio/reels/pfa_upi_scams.json','w'),ensure_ascii=False,indent=1)
