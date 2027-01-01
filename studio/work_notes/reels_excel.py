import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]
t={s['id']:s for s in json.load(open(R/'studio/build/pfa_excel_dash/timeline.json'))['scenes']}
at=lambda s,i,f,d=1.9: round(t[s]['steps'][i]+min(t[s]['lens'][i]*f,max(0,t[s]['lens'][i]-d))-t[s]['start'],1)      # a shot runs on for 1.8 seconds: it must stay inside its line
V={"move":["hook",0,.42,[0,0,1900,960]],"moved":["hook",0,.8,[700,0,1200,800]],"total":["hook",0,.8,[0,0,900,760]],"calm":["hook",1,.2,[0,0,1900,960]],"zero":["hook",2,.7,[0,0,1000,820]],
"jobs":["plan",0,.45,[90,230,880,520]],"learn":["plan",0,.97,[1000,230,840,520]],"duo":["plan",1,.97,[100,50,1720,840]],"code1":["one",0,.95,[0,0,1240,640]],"rows":["one",2,.95,[0,0,1240,940]],
"n":["two",0,.97,[1250,40,660,580]],"formula":["two",1,.5,[0,0,1240,940]],"read":["three",1,.97,[60,120,1800,660]],"north":["three",2,.5,[0,0,1240,900]],"money":["four",1,.45,[0,0,1240,900]],"why":["zero",0,.6,[0,0,1240,940]],
"cols":["zero",1,.97,[120,30,1680,920]],"sum":["zero",2,.97,[90,70,1740,800]],"int":["five",0,.9,[0,0,1240,700]],"fixed":["five",1,.35,[0,0,1240,900]],"right":["five",1,.95,[0,0,1240,940]],"chart":["six",1,.6,[0,0,1240,900]],"look":["seven",1,.7,[0,0,1240,800]],"all":["seven",2,.9,[0,0,1260,1000]],"check":["check",1,.95,[0,40,1240,860]]}
views={k:[f"{v[0]}+{at(*v[:3])}",v[3],1.8] for k,v in V.items()}
END="पूरा वीडियो और फ़्री कोड हमारे यूट्यूब चैनल पर है — पाइथन फ़ॉर ए-आई।"
rs=[
dict(n=1,kind="hook",title="Python makes the Excel dashboard 📊 #shorts",text="30 lines of Python turn 144 raw sales into a living Excel dashboard. Free code and every step in the full video.",tags=["python","excel","dashboard","automation","learntocode"],
 say=["यह डैशबोर्ड पाइथन ने बनाया है!","कच्ची बिक्री, एक सौ चवालीस लाइनें।","पाइथन उन्हें पढ़ता है, और एक्सेल में लिख देता है।","हर लाइन में फ़ॉर्मूला, हर रीजन का टोटल।","फिर चार्ट, और एक लाइन में पूरा रूप।","एक नंबर बदलो, तो सब अपने आप बदलता है।","सिर्फ़ तीस लाइनें, और हर महीने दोबारा काम की।",END],
 screen=["Python made this","144 raw sales","Python writes them into Excel","A formula in every row","The chart, then the look","Change 1 number: all moves","30 lines, every month again","Full video + free code"],
 shots=[["look"],["rows"],["code1"],["formula"],["chart","look"],["move","moved"],["all"],["calm"]]),
dict(n=2,kind="mistake",title="4,134 things sold, and Excel says 0 😳 #shorts",text="The money is right, the count is zero, and there is no error message. Python reads a CSV file as text, and so the numbers arrive in Excel as text.",tags=["excel","exceltips","csv","python","sumformula"],
 say=["चार हज़ार चीज़ें बिकीं, एक्सेल बोला ज़ीरो!","पैसा सही है, कोई एरर भी नहीं। फिर गड़बड़ कहाँ है?","नंबर देखिए। ये बाईं तरफ़ क्यों चिपके हैं?","क्योंकि ये नंबर नहीं, शब्द हैं। असली नंबर दाईं तरफ़ होता है।","और सम शब्दों को चुपचाप छोड़ देता है।","पाइथन में एक लाइन, इन्ट, और सब नंबर बन गए।","अब गिनती सही है, चार हज़ार एक सौ चौंतीस!",END],
 screen=["Sold: 4,134. Excel: 0","No error message. So where?","Look at column D","Left = text. Right = number","SUM leaves text out","One line: int","4,134 ✓","Full video + free code"],
 shots=[["zero"],["money"],["why"],["cols"],["sum"],["int"],["fixed"],["look"]]),
dict(n=3,kind="trick",title="Read SUMIFS like a sentence 🧮 #shorts",text="Add the money, where the region is the name beside it. Three parts, and you never forget SUMIFS again.",tags=["sumifs","excel","excelformula","exceltips","learntocode"],
 say=["सम-इफ़्स याद नहीं रहता? ऐसे पढ़िए!","पहला हिस्सा, पैसा जोड़ो।","दूसरा हिस्सा, किस कॉलम में देखना है। यहाँ रीजन।","तीसरा हिस्सा, कौन सा नाम। वो बग़ल में लिखा है।","बस, हर रीजन का अपना टोटल तैयार।","और पाइथन यही फ़ॉर्मूला चार बार ख़ुद लिख देता है।","कमेंट में लिखिए, आप किस चीज़ का टोटल निकालेंगे?",END],
 screen=["Read SUMIFS like a sentence","1. Add the money","2. Where the region","3. Is the name beside it","A total for every region","Python writes it 4 times","What would you add up?","Full video + free code"],
 shots=[["read"],["read"],["read"],["read"],["north"],["duo"],["look"],["moved"]])]
for r in rs: assert len(r['say'])==len(r['screen'])==len(r['shots'])==8
json.dump(dict(id="pfa_excel_dash",views=views,reels=rs),open(R/'studio/reels/pfa_excel_dash.json','w'),ensure_ascii=False,indent=1)
