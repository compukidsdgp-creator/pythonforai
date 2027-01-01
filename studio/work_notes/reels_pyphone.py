import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]
t={s['id']:s for s in json.load(open(R/'studio/build/pfa_phone_python/timeline.json'))['scenes']}
at=lambda s,i,f,d=1.9: round(t[s]['steps'][i]+min(t[s]['lens'][i]*f,max(0,t[s]['lens'][i]-d))-t[s]['start'],1)      # a shot runs on for 1.8 seconds: it must stay inside its line
END_OF={"forty","sixty","friend","three"}; RUNS_ON={"party"}      # the last moment of a line, then the picture stands; the balloons go on into the next line
AP=[135,0,810,1000]; CO=[0,0,1080,1000]
V={"add":["hook",0,.95,AP],"chart":["hook",1,.95,AP],"code":["five",2,.6,[0,10,1150,900]],"pad":["ready",0,.95,CO],"one":["one",0,.97,[0,0,1080,620]],"start":["one",2,.8,[135,0,810,560]],"forty":["two",2,.97,[135,0,810,820]],"wrong":["two",3,.8,[135,0,810,820]],"line6":["why",1,.6,CO],"bag":["three",0,.95,CO],"sixty":["three",1,.97,[135,0,810,820]],"party":["yours",1,.97,AP],"m1":["yours",2,.45,[1100,40,790,390]],"m2":["yours",2,.5,[1100,40,790,390]],"m3":["yours",2,.55,[1100,40,790,390]],"friend":["six",1,.97,AP],"over":["five",1,.97,AP],"check":["proof",1,.6,CO],"three":["four",2,.98,AP]}
views={k:[f"{v[0]}+{at(*v[:3],.5 if k in END_OF else -9 if k in RUNS_ON else 1.9)}",v[3],.4 if k in END_OF else 1.8] for k,v in V.items()}
END="पूरा वीडियो और फ़्री कोड हमारे यूट्यूब चैनल पर है — पाइथन फ़ॉर ए-आई।"
rs=[
dict(n=1,kind="hook",title="I wrote this Python app on my phone 📱🐍 #shorts",text="16 lines of Python, no laptop, nothing to install. It has a chart and lives inside a link. Free code, step by step in Hindi.",tags=["python","streamlit","mobilecoding","learntocode","pythonproject"],
 say=["पाइथन का यह ऐप सिर्फ़ फ़ोन पर बना है!","न लैपटॉप, न कुछ इंस्टॉल।","ब्राउज़र में लिखिए, रन दबाइए, और ऐप चालू।","ख़र्चा डालो, जोड़ और चार्ट ख़ुद बनते हैं।","लिमिट पार हुई, तो लाल चेतावनी।","सिर्फ़ सोलह लाइनें।","और पूरा ऐप एक लिंक में दोस्त को भेज सकते हैं।",END],
 screen=["Made only on a phone","No laptop, no installation","Type, Run, done","Total and chart by themselves","Over the limit: red","16 lines of Python","Send it as a link","Full video + free code"],
 shots=[["add"],["pad"],["one","start"],["three"],["over"],["code"],["friend"],["party"]]),
dict(n=2,kind="mistake",title="40 + 25 = 25?! Why my Streamlit app forgets 😵 #shorts",text="Streamlit runs the whole file again after every press. One small bag, session_state, repairs it.",tags=["streamlit","python","codingmistakes","sessionstate","learntocode"],
 say=["चालीस और पच्चीस, कुल पच्चीस?","पहले चालीस डाले। कुल चालीस, ठीक।","फिर पच्चीस डाले। और चालीस ग़ायब!","वजह? हर बटन पर स्ट्रीमलिट पूरी फ़ाइल फिर चलाता है।","तो यह लाइन लिस्ट को हर बार ख़ाली कर देती है।","इलाज है, सेशन स्टेट। यह एक थैला है, जो याद रखता है।","अब चालीस और पच्चीस, पूरे पैंसठ।",END],
 screen=["40 + 25 = 25 ?","First 40. Total 40","Then 25. The 40 is gone","Streamlit runs the whole file again","Line 6 empties the list","st.session_state remembers","65","Full video + free code"],
 shots=[["wrong"],["forty"],["wrong"],["line6"],["line6"],["bag"],["sixty"],["chart"]]),
dict(n=3,kind="trick",title="One line of Python = balloons 🎈 #shorts",text="st.balloons() makes your app celebrate. Change three words, and an expense app becomes a sales app with a goal.",tags=["streamlit","python","pythontricks","shop","learntocode"],
 say=["पाइथन की एक लाइन, और यह जश्न!","फ़ोन पर बना, पाइथन का यह ख़र्चे वाला ऐप लीजिए। तीन शब्द बदलेंगे।","टाइटल बदलिए, शॉप सेल्स।","लिमिट को गोल बनाइए।","चेतावनी की जगह लिखिए, एस-टी डॉट बलून्स।","सात सौ के समोसे, नौ सौ की चाय। बिक्री गोल के ऊपर गई, और बलून्स उड़ गए।","आप किस चीज़ का गोल रखेंगे?",END],
 screen=["One line: balloons","Take the expense app","Title: Shop sales","My limit → My goal","st.error → st.balloons()","Over the goal: party","What is your goal?","Full video + free code"],
 shots=[["party"],["over"],["m1"],["m2"],["m3"],["party"],["party"],["three"]])]
for r in rs: assert len(r['say'])==len(r['screen'])==len(r['shots'])==8
json.dump(dict(id="pfa_phone_python",views=views,reels=rs),open(R/'studio/reels/pfa_phone_python.json','w'),ensure_ascii=False,indent=1)
