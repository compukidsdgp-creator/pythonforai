import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]
t={s['id']:s for s in json.load(open(R/'studio/build/pfa_xlookup/timeline.json'))['scenes']}
at=lambda s,i,f,d=1.9: round(t[s]['steps'][i]+min(t[s]['lens'][i]*f,max(0,t[s]['lens'][i]-d))-t[s]['start'],1)
W,B=[0,0,1900,900],[0,0,1240,900]
V={"all3":["hook",0,.3,[0,0,1900,720]],"bad":["hook",1,.9,[440,0,1460,720]],"col":["five",0,.9,[0,0,1500,800]],"why":["five",2,.95,[0,0,1900,900]],"bill":["five",1,.7,[440,0,1460,720]],"f":["five",3,.95,[0,0,1900,900]],
"wrong":["one",1,.9,[0,0,1300,700]],"tea":["one",2,.3,[0,0,1900,860]],"rice":["one",2,.95,[0,0,1900,860]],"type":["one",0,.95,[0,0,1900,900]],"false":["two",0,.5,[0,0,1900,900]],"ok":["two",0,.97,[0,0,1300,900]],
"im":["three",0,.95,[300,0,1600,860]],"xl":["four",0,.95,[300,0,1600,860]],"nf":["four",1,.7,[440,0,1460,900]],"code":["six",1,.95,[0,0,1240,800]],"found":["seven",1,.9,[0,0,1240,900]],"warn":["seven",0,.97,[0,0,1240,800]],"three":["seven",1,.95,[1240,30,660,420]],"check":["check",1,.95,[0,0,1240,860]]}
views={k:[f"{v[0]}+{at(*v[:3])}",v[3],1.8] for k,v in V.items()}
END="पूरा वीडियो और फ़्री कोड हमारे यूट्यूब चैनल पर है — पाइथन फ़ॉर ए-आई।"
rs=[
dict(n=1,kind="hook",title="This VLOOKUP loses ₹242 without an error 😳 #shorts",text="Somebody adds one column, and VLOOKUP reads the buying price. XLOOKUP and INDEX-MATCH stay right. Free practice file in the full video.",tags=["vlookup","xlookup","excel","exceltips","python"],
 say=["एक नया कॉलम, और बिल ग़लत!","तीन फ़ॉर्मूले, तीनों का जवाब एक, पंद्रह सौ सड़सठ।","अब भाव वाली शीट में एक कॉलम जोड़ा।","वी-लुकअप का बिल दो सौ बयालीस रुपये कम। कोई एरर नहीं!","क्योंकि वो कॉलम गिनता है, और पाँचवाँ अब ख़रीद का भाव है।","एक्स-लुकअप कॉलम को पकड़कर रखता है। वो सही रहा।","अपनी फ़ाइल में वी-लुकअप है? आज ही जाँच लीजिए।",END],
 screen=["One new column, wrong bill","Three formulas, one answer","A new column: Shelf","₹242 less. No error!","VLOOKUP counts columns","XLOOKUP holds the column","Check your own file","Full video + free code"],
 shots=[["bad"],["all3"],["col"],["bill"],["why"],["f"],["all3"],["found"]]),
dict(n=2,kind="mistake",title="Tea for ₹480? The VLOOKUP mistake 🍵 #shorts",text="Without FALSE, VLOOKUP believes that your list is in order, and takes a code that is near. One word repairs it.",tags=["vlookup","excel","excelformula","exceltips","learnexcel"],
 say=["चाय चार सौ अस्सी रुपये? सच में?","शीट ने यही भाव दिखाया, सीधे वी-लुकअप फ़ॉर्मूले से।","पर लिस्ट में चाय दो सौ साठ की है।","चार सौ अस्सी तो चावल का भाव है!","फ़ॉर्मूले में आख़िरी हिस्सा छूट गया था, फ़ॉल्स।","फ़ॉल्स लिखा, और चाय दो सौ साठ।","फ़ॉल्स मतलब, बिल्कुल वही कोड, पास वाला नहीं। याद रखिए।",END],
 screen=["Tea for ₹480?","VLOOKUP says so","The list says ₹260","₹480 is rice!","The 4th part is missing","FALSE → ₹260 ✓","FALSE = exactly this code","Full video + free code"],
 shots=[["wrong"],["type"],["tea"],["rice"],["wrong"],["ok"],["false"],["found"]]),
dict(n=3,kind="trick",title="13 lines of Python check every Excel file 🩺 #shorts",text="Your own doctor for Excel: it looks through a whole folder and warns about every VLOOKUP without FALSE.",tags=["python","excel","automation","openpyxl","learntocode"],
 say=["तेईस फ़ॉर्मूले, तीन ख़तरनाक!","पुरानी एक्सेल फ़ाइलों में कौन ढूँढेगा? पाइथन।","तेरह लाइनें, हर फ़ाइल, हर शीट, हर सेल।","जहाँ वी-लुकअप है, उसका पता छाप दो।","और जहाँ फ़ॉल्स नहीं, वहाँ चेतावनी।","चार फ़ाइलें, एक सेकंड, तीन ख़तरे मिले।","आपकी फ़ाइलों में कितने निकलेंगे? कमेंट कीजिए।",END],
 screen=["23 formulas, 3 dangerous","Who checks old files?","13 lines of Python","Print the address","No FALSE? Warn!","3 dangers in one second","How many in yours?","Full video + free code"],
 shots=[["found"],["bill"],["code"],["code"],["warn"],["found"],["check"],["all3"]])]
json.dump(dict(id="pfa_xlookup",views=views,reels=rs),open(R/'studio/reels/pfa_xlookup.json','w'),ensure_ascii=False,indent=1)
