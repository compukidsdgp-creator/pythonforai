import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]
f=R/'studio/build/pfa_quotation/timeline.json'
V={}
try:
    from views_quote import V
except ImportError: pass
views={}
if f.exists() and V:
    t={s['id']:s for s in json.load(open(f))['scenes']}
    at=lambda s,i,q,d=1.9: round(t[s]['steps'][i]+min(t[s]['lens'][i]*q,max(0,t[s]['lens'][i]-d))-t[s]['start'],1)
    if all(v[0] in t for v in V.values()): views={k:[f"{v[0]}+{at(*v[:3])}",v[3],1.8] for k,v in V.items()}
END="पूरा वीडियो और फ़्री कोड हमारे यूट्यूब चैनल पर है — पाइथन फ़ॉर ए-आई।"
rs=[
dict(n=1,gap=.2,kind="mistake",title="100 T-shirts became 150 😱 #shorts",text="The AI read one number wrong, and the quotation was 10,000 rupees too high. The table looked perfect.",tags=["python","ai","ollama","pythonmistakes","smallbusiness"],
 say=["सौ टी-शर्ट, और कोटेशन डेढ़ सौ का!","ग्राहक ने लिखा, सौ, पचास एम, पचास एल।","ए-आई ने पढ़ा, सौ एम, और पचास एल।","दस हज़ार रुपये ज़्यादा, और कोई एरर नहीं।","इलाज, हर नंबर मैसेज से मिलाइए।","एक पचास टेबल में नहीं है। पकड़ा गया!","अब टेबल ठीक, और कोटेशन बीस हज़ार का।",END],
 screen=["100 became 150","“Need 100, 50 M, 50 L”","The AI: 100 M, 50 L","10,000 too much. No error","Compare every number","“50 is not in the table”","₹20,000 ✓","Full video + free code"],
 shots=[["wrong"],["text"],["table"],["total"],["code"],["red"],["right"],["live"]]),
dict(n=2,gap=.2,kind="trick",title="60 kurtas, two prices 🧮 #shorts",text="Price every size alone, and the customer pays 1,800 rupees too much. One line of Python repairs it.",tags=["python","learnpython","coding","business","pythontips"],
 say=["एक ही ऑर्डर के दो दाम निकले!","बीस कुर्ते एम, और चालीस एल।","अलग-अलग गिनो, तो सत्ताईस हज़ार।","साथ में गिनो, तो पच्चीस हज़ार दो सौ।","क्योंकि पचास से ऊपर दाम घटता है।","टुगेदर, एक ही चीज़ के सारे पीस जोड़ता है।","एक लाइन, और अठारह सौ का फ़र्क़!",END],
 screen=["One order, two prices","20 M + 40 L","Each alone: 27,000","Together: 25,200","From 50: a better price","together = sum(…)","One line: 1,800 rupees","Full video + free code"],
 shots=[["r27"],["items"],["r27b"],["r25"],["list"],["tog"],["both"],["live"]]),
dict(n=3,gap=.2,kind="hook",title="Message to order in one click 🧾 #shorts",text="A free AI reads the message, Python counts, and a yes becomes an order. The AI never sees a price.",tags=["python","automation","ollama","streamlit","freelancing"],
 say=["मैसेज से ऑर्डर तक, सिर्फ़ एक क्लिक!","ज़ोया ने लिखा, साठ कुर्ते चाहिए।","फ़्री ए-आई ने पढ़ा, और टेबल बन गई।","दाम पाइथन ने सूची से लगाया।","ए-आई को दाम दिखता ही नहीं।","एक बटन, और पी-डी-एफ़ तैयार।","ग्राहक ने हाँ कहा, और ऑर्डर बन गया!",END],
 screen=["Message → order","“60 kurte chahiye”","The AI fills the table","Python counts","The AI sees no price","A PDF with one button","The order is there ✓","Full video + free code"],
 shots=[["live"],["ask"],["fill"],["sum"],["flow"],["paper"],["order"],["live"]])]
json.dump(dict(id="pfa_quotation",views=views,reels=rs),open(R/'studio/reels/pfa_quotation.json','w'),ensure_ascii=False,indent=1)
