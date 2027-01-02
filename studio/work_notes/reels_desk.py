import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]
f=R/'studio/build/pfa_lead_form/timeline.json'
V={}
try:
    from views_desk import V
except ImportError: pass
views={}
if f.exists() and V:
    t={s['id']:s for s in json.load(open(f))['scenes']}
    at=lambda s,i,q,d=1.9: round(t[s]['steps'][i]+min(t[s]['lens'][i]*q,max(0,t[s]['lens'][i]-d))-t[s]['start'],1)
    if all(v[0] in t for v in V.values()): views={k:[f"{v[0]}+{at(*v[:3])}",v[3],1.8] for k,v in V.items()}
END="पूरा वीडियो और फ़्री कोड हमारे यूट्यूब चैनल पर है — पाइथन फ़ॉर ए-आई।"
rs=[
dict(n=1,gap=.3,kind="mistake",title="One line in the wrong place ⏳ #shorts",text="The customer waits for an AI that he does not need. Move one line, and the answer comes at once.",tags=["python","streamlit","ai","pythonmistakes","webdevelopment"],
 say=["सेंड दबाया, और ग्राहक इंतज़ार करता रहा!","कोड में कोई एरर नहीं। हर लाइन सही है।","पर जवाब से पहले ए-आई सोच रहा है।","और ग्राहक को ए-आई से कुछ चाहिए ही नहीं।","इलाज, जवाब वाली लाइन ऊपर ले जाइए।","सेव, जवाब, और तब सोचना।","अब जवाब उसी पल आता है।",END],
 screen=["Send… and silence","No error at all","The AI thinks first","Who waits for whom?","Move one line up","Save, answer, think","Answer at once ✓","Full video + free code"],
 shots=[["wait"],["code3"],["code3b"],["map"],["code4"],["rule"],["fast"],["phone"]]),
dict(n=2,kind="hook",title="The AI called a wrong number HOT 🔥 #shorts",text="We tested a free AI on 30 messages of customers. 24 were right. One mistake was very funny.",tags=["ai","python","ollama","automation","smallbusiness"],
 say=["ए-आई ने रॉन्ग नंबर को हॉट ग्राहक कह दिया!","कबीर ने लिखा था, रॉन्ग नंबर, सॉरी।","ए-आई बोला, इसे पहले फ़ोन करो!","तीस में से चौबीस बार उसने हमारे जैसा जवाब दिया।","मदद लीजिए, पर आख़िरी फ़ैसला अपने पास रखिए।","एक बटन, नॉट अ बायर।","अब ए-आई इसे कभी नहीं बदल सकता।",END],
 screen=["AI: “hot customer!”","“Wrong number sorry”","hot?!","24 of 30 right","You decide","Not a buyer","Your click wins ✓","Full video + free code"],
 shots=[["hot"],["kabir"],["hot2"],["card"],["board"],["button"],["moved"],["phone"]]),
dict(n=3,gap=.24,kind="trick",title="Which customer first? 📋 #shorts",text="A form, a file, a free AI on your own computer, and the phone of the shop rings for the right customer.",tags=["python","freelancing","ai","leadgeneration","streamlit"],
 say=["दस ग्राहक! पहले किसे फ़ोन करें?","फ़ॉर्म में लिखी हर बात सेव होती है।","ग्राहक को जवाब उसी पल मिलता है।","फिर फ़्री ए-आई पढ़ता है, हॉट, वॉर्म या कोल्ड।","हॉट यानी, जल्दी ख़रीदना चाहता है। फ़ोन पर मैसेज।","और बोर्ड पर सब अपने क्रम से।","सब आपके कंप्यूटर पर, बिना किसी बिल के।",END],
 screen=["Who comes first?","Every enquiry saved","Answered at once","hot, warm or cold","The phone rings","The board in order","Free, on your laptop","Full video + free code"],
 shots=[["board"],["form"],["fast"],["code3"],["phone"],["board2"],["flow"],["live"]])]
json.dump(dict(id="pfa_lead_form",views=views,reels=rs),open(R/'studio/reels/pfa_lead_form.json','w'),ensure_ascii=False,indent=1)
