import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]
f=R/'studio/build/pfa_mini_crm/timeline.json'
V={}
try:
    from views_diary import V
except ImportError: pass
views={}
if f.exists() and V:
    t={s['id']:s for s in json.load(open(f))['scenes']}
    at=lambda s,i,q,d=1.9: round(t[s]['steps'][i]+min(t[s]['lens'][i]*q,max(0,t[s]['lens'][i]-d))-t[s]['start'],1)
    if all(v[0] in t for v in V.values()): views={k:[f"{v[0]}+{at(*v[:3])}",v[3],1.8] for k,v in V.items()}
END="पूरा वीडियो और फ़्री कोड हमारे यूट्यूब चैनल पर है — पाइथन फ़ॉर ए-आई।"
rs=[
dict(n=1,gap=.26,kind="mistake",title="Saved, but on no list 😱 #shorts",text="The order is in the database, and no list shows it. An empty date is never smaller than today.",tags=["python","sqlite","sql","crm","pythonmistakes"],
 say=["ऑर्डर सेव है, पर दिखता कहीं नहीं!","नेहा, शेरवानी, चौदह हज़ार पाँच सौ।","दुकानदार तारीख़ लिखना भूल गया।","ख़ाली तारीख़ आज से न छोटी है, न बड़ी।","हर शर्त उसे चुपचाप छोड़ देती है।","इलाज, शर्त में एक बात जोड़िए, डे इज़ नल।","और नेहा आज की लिस्ट में वापस आ गई!",END],
 screen=["Saved. But where?","Neha, 14,500","No date written","Empty is not ≤ today","Every list skips her","day IS NULL OR …","Neha is back ✓","Full video + free code"],
 shots=[["nolist"],["neha"],["nodate"],["sql"],["skip"],["fix"],["back"],["phone"]]),
dict(n=2,gap=0.36,kind="hook",title="Your page forgets everything 🫥 #shorts",text="Save, reload, gone. A page only shows. A database remembers, and it comes with Python.",tags=["python","streamlit","sqlite","database","learnpython"],
 say=["सेव दबाया, और ग्राहक ग़ायब!","रवि, तीन साड़ियाँ। पेज पर दिख गया।","पेज ताज़ा किया, और रवि नहीं रहा।","पेज सिर्फ़ दिखाता है, याद नहीं रखता।","याद रखता है डेटाबेस, जो पाइथन में ही है।","इंसर्ट से जोड़िए, और कमिट मत भूलिए।","अब ताज़ा कीजिए। रवि यहीं है।",END],
 screen=["Save… and gone!","Ravi, 3 sarees","Reload: nobody","A page only shows","SQLite remembers","INSERT, then commit","Ravi stays ✓","Full video + free code"],
 shots=[["gone"],["ravi"],["gone2"],["page"],["db"],["insert"],["stays"],["phone"]]),
dict(n=3,kind="trick",title="Who must I call today? 📞 #shorts",text="One question to the database every morning, and the answer comes to the phone of the shop.",tags=["python","smallbusiness","automation","crm","freelancing"],
 say=["आज किस ग्राहक को फ़ोन करना है?","हर खुले ऑर्डर को एक अगला क़दम दीजिए।","और एक तारीख़। बिना तारीख़ सेव ही मत होने दीजिए।","सुबह एक सवाल, आज किसकी बारी है?","जवाब दुकानदार के फ़ोन पर।","बात हो गई? एक क्लिक, दो दिन बाद फिर।","पच्चीस लाइनों का सी-आर-एम, आप ख़ुद लिखेंगे।",END],
 screen=["Who do I call today?","One next step","No day? Not saved","One question","On the phone","One click: +2 days","A CRM in 25 lines","Full video + free code"],
 shots=[["today"],["step"],["refuse"],["sql"],["phone"],["again"],["code"],["flow"]])]
json.dump(dict(id="pfa_mini_crm",views=views,reels=rs),open(R/'studio/reels/pfa_mini_crm.json','w'),ensure_ascii=False,indent=1)
