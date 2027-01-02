import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]
f=R/'studio/build/pfa_whatsapp_bot/timeline.json'
V={}
try:
    from views_bot import V
except ImportError: pass
views={}
if f.exists() and V:
    t={s['id']:s for s in json.load(open(f))['scenes']}
    at=lambda s,i,q,d=1.9: round(t[s]['steps'][i]+min(t[s]['lens'][i]*q,max(0,t[s]['lens'][i]-d))-t[s]['start'],1)
    if all(v[0] in t for v in V.values()): views={k:[f"{v[0]}+{at(*v[:3])}",v[3],1.8] for k,v in V.items()}
END="पूरा वीडियो और फ़्री कोड हमारे यूट्यूब चैनल पर है — पाइथन फ़ॉर ए-आई।"
rs=[
dict(n=1,kind="mistake",title="The polite bot that loses a customer 😬 #shorts",text="The kurta is torn, and the bot sends the exchange rules. Every word is right, and the customer is gone.",tags=["python","chatbot","ai","pythonmistakes","smallbusiness"],
 say=["बॉट ने सही जवाब दिया, और ग्राहक चला गया!","ग्राहक ने लिखा, कुर्ता फटा हुआ निकला।","बॉट बोला, बिल लाइए, सात दिन में बदलिए।","न सॉरी, न कोई इंसान।","शिकायत सवाल नहीं होती।","इलाज, शिकायत के शब्द ए-आई से पहले देखिए।","अब दुकान का फ़ोन बजता है, और इंसान बात करता है।",END],
 screen=["Right answer. Lost customer","“Kurta fata hua nikla”","“Bring the bill…”","No sorry, no person","A complaint ≠ a question","TROUBLE before the AI","The phone rings ✓","Full video + free code"],
 shots=[["torn"],["ask"],["rules"],["torn2"],["card"],["code"],["phone"],["live"]]),
dict(n=2,kind="hook",title="A bot that cannot invent a price 💡 #shorts",text="The AI never writes to the customer. It only picks one of the answers that the owner wrote.",tags=["python","ai","chatbot","ollama","automation"],
 say=["यह ए-आई ग्राहक को एक शब्द भी नहीं लिखता!","ग्राहक पूछता है, संडे को खुला है?","ए-आई सिर्फ़ चुनता है, जवाब नंबर एक।","और जवाब मालिक का लिखा हुआ जाता है।","इसलिए वो कोई दाम मन से नहीं बना सकता।","कुछ न मिले, तो इंसान जवाब देगा।","फ़्री, और आपके अपने कंप्यूटर पर।",END],
 screen=["It never writes a word","“Sunday ko khula hai?”","It only picks","The owner’s words","No invented price","Nothing fits? A person","Free, on your laptop","Full video + free code"],
 shots=[["answers2"],["sunday"],["pick"],["sunday2"],["answers2"],["flow"],["free"],["live"]]),
dict(n=3,gap=0.34,kind="trick",title="STOP means stop 🤫 #shorts",text="Six lines of Python give a bot the best manners: it can be silent.",tags=["python","chatbot","learnpython","coding","bot"],
 say=["आपका बॉट चुप रहना जानता है?","मीरा ने मैसेज भेजा, स्टॉप।","पाइथन का सेट, हर नाम सिर्फ़ एक बार।","नाम क्वाइट में है, तो रिटर्न नन।","मीरा फिर कुछ पूछती है, और बॉट चुप।","बाक़ी ग्राहकों को जवाब मिलते रहेंगे।","भरोसा उसी पर, जो चुप रहना जानता हो।",END],
 screen=["Can your bot be silent?","“stop”","QUIET = set()","return None","Silence ✓","Only for Meera","Good manners in 6 lines","Full video + free code"],
 shots=[["quiet"],["stop"],["set"],["none"],["quiet2"],["sunday2"],["check"],["live"]])]
json.dump(dict(id="pfa_whatsapp_bot",views=views,reels=rs),open(R/'studio/reels/pfa_whatsapp_bot.json','w'),ensure_ascii=False,indent=1)
