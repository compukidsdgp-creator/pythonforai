import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]
t={s['id']:s for s in json.load(open(R/'studio/build/pfa_research_agent/timeline.json'))['scenes']}
at=lambda s,i,f,d=1.9: round(t[s]['steps'][i]+min(t[s]['lens'][i]*f,max(0,t[s]['lens'][i]-d))-t[s]['start'],1)      # a shot runs on for 1.8 seconds: it must stay inside its line
CO=[0,0,1100,1000]; RI=[1240,20,670,660]
V={"run":["hook",0,.55,[0,330,1000,560]],"rep":["hook",2,.6,[150,110,1620,810]],"mark":["hook",1,.95,[60,330,1420,560]],"plain":["one",1,.5,[0,620,1260,240]],"wish":["two",2,.3,[0,330,900,420]],"duo":["three",2,.8,RI],"stuck":["four",1,.8,[1240,20,670,680]],"blind":["why",0,.97,[90,310,1070,520]],"book":["why",1,.6,[1160,310,660,520]],"diary":["five",2,.95,[1240,20,670,660]],
"mem":["five",0,.97,[1240,20,670,600]],"code":["six",2,.98,[0,10,1290,900]],"lie":["lie",1,.5,[0,820,1500,200]],"said":["caught",0,.3,[110,30,960,300]],"real":["caught",1,.45,[90,270,880,520]],"more":["caught",2,.8,[110,480,1110,480]],"you":["caught",3,.97,[985,190,750,640]],"qr":["yours",1,.3,[20,60,960,600]],"qrc":["yours",1,.3,[1250,60,640,740]],"ask":["yours",0,.97,[1240,20,670,620]],"prt":["three",1,.6,[0,460,800,420]]}
views={k:[f"{v[0]}+{at(*v[:3],.5 if k in('code','duo','you') else 1.9)}",v[3],.4 if k in('code','duo','you') else 1.8] for k,v in V.items()}
END="पूरा वीडियो और फ़्री कोड हमारे यूट्यूब चैनल पर है — पाइथन फ़ॉर ए-आई।"
rs=[
dict(n=1,kind="hook",title="My AI agent said OK. It was not OK 😮 #shorts",text="The report sounds right, and every sentence has a proof. Then we open proof number 2. Free code, 16 lines of Python.",tags=["aiagent","python","ai","factcheck","learntocode"],
 say=["ए-आई ने लिखा, ओके। पर यह पक्का सच नहीं था!","सवाल था, हमें उबासी क्यों आती है?","जवाब, ख़ून में कार्बन डाइऑक्साइड बढ़ने से।","पर सबूत खोला, तो लिखा था, एक स्टडी ऐसा कहती है।","ए-आई ने ये शब्द छोड़ दिए।","उसी पन्ने पर आगे लिखा है, ज़्यादा ऑक्सीजन से भी उबासी कम नहीं होती।","इसलिए सबूत माँगिए, और उसे पढ़िए भी।",END],
 screen=["OK? Not really","Why do we yawn?","“More carbon dioxide”","“One study states that …”","The AI left these words out","The same page says more","Ask for proof. And read it","Full video + free code"],
 shots=[["rep"],["run"],["said"],["real"],["real","said"],["more"],["you"],["mark"]]),
dict(n=2,kind="mistake",title="Why is my AI agent stuck? 🔁 #shorts",text="Four rounds, four times the same search. The result was on my screen, but not in the memory of the agent.",tags=["aiagent","python","codingmistakes","ollama","learntocode"],
 say=["मेरा ए-आई एजेंट पागल हो गया!","चार चक्कर, और चारों बार वही सर्च।","मैंने तो नतीजा स्क्रीन पर छाप दिया था।","पर ए-आई आपकी स्क्रीन नहीं देख सकता।","उसे बस वही पता है, जो लिस्ट में लिखा है।","इलाज, एक लाइन। हर क़दम और नतीजा लिस्ट में जोड़िए।","अब वो खोजता है, पढ़ता है, और ख़ुद आगे बढ़ता है।",END],
 screen=["My agent is stuck","4 rounds, the same search","The result is on my screen …","The AI cannot see it","It knows only the list","talk += [step, result]","Now it finds its own way","Full video + free code"],
 shots=[["stuck"],["stuck"],["prt"],["blind"],["book"],["mem"],["diary"],["run"]]),
dict(n=3,kind="trick",title="Torn QR code, and it still scans? 🤯 #shorts",text="We asked our own AI agent, and it opened the proof. QR codes carry backup data that repairs small damage.",tags=["qrcode","techfacts","aiagent","python","learntocode"],
 say=["फटा क्यूआर कोड भी स्कैन! कैसे?","यह सवाल हमने अपने ए-आई एजेंट से पूछा।","वो विकिपीडिया पर गया, और सबूत ले आया।","क्यूआर कोड में हिसाब लगाकर थोड़ा बैकअप डेटा रखा जाता है।","छोटा हिस्सा ख़राब हो, तो बाक़ी से हिसाब लग जाता है।","ऐसा एजेंट सिर्फ़ सोलह लाइनों में बनता है, आपके कंप्यूटर पर, फ़्री।","आप इससे कौन सा सवाल पूछेंगे?",END],
 screen=["Torn, and it still works?","We asked our AI agent","It opened the proof","A QR code keeps backup data","The rest repairs the gap","16 lines, free, on your computer","What would you ask?","Full video + free code"],
 shots=[["qrc"],["ask"],["qr"],["qr"],["qrc"],["code"],["duo"],["run"]])]
for r in rs: assert len(r['say'])==len(r['screen'])==len(r['shots'])==8
json.dump(dict(id="pfa_research_agent",views=views,reels=rs),open(R/'studio/reels/pfa_research_agent.json','w'),ensure_ascii=False,indent=1)
