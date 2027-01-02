import json
from pathlib import Path
p=Path(__file__).resolve().parents[1]/"specs/pfa_weather_alert.json"
S=lambda id,label,say,**k:dict(id=id,label=label,say=say,**k)
me=lambda t:{"me":t}
W=[[0,"whoosh"]]
scenes=[
S("hook","Take an umbrella!",["बाहर अभी सूखा है, और फ़ोन कहता है, छाता ले लो!","पाइथन ने मौसम सेवा से पूछा, आज बारिश कब होगी। सिर्फ़ बारिश वाले दिन मैसेज आता है। यह रेन अलर्ट आज आप लिखेंगे, सिर्फ़ बीस लाइनें।","पर एक ग़लती से यह साढ़े पाँच घंटे ग़लत बोलेगा, और कोई एरर भी नहीं आएगा।"],sfx=[[0,"whoosh"]]),
S("intro","Python for AI",[],hold=1.8,sfx=[[0,"whoosh"],[.72,"impact"],[1.6,"whoosh"]]),
S("ready","Get ready",["पाइथन और वी-एस कोड चाहिए। डिस्क्रिप्शन से ज़िप लीजिए, खोलिए, और स्टार्ट हियर पर डबल क्लिक।","वी-एस कोड में बिल्ड इट फ़ोल्डर खोलिए, और नई फ़ाइल, माय रेन डॉट पी-वाय। मौसम के लिए कोई अकाउंट नहीं, कोई चाबी नहीं।"]),
S("one","Step 1: ask the sky",["पहला क़दम, आसमान से पूछिए। शहर का नाम लिखिए। फ़ाइंड उसे नक़्शे के दो नंबरों में बदल देता है।","फिर सवाल में लिखिए, अभी का तापमान। रिक्वेस्ट्स गेट यह सवाल इंटरनेट पर भेजता है, और जवाब वापस लाता है।","चलाइए। यह कोलकाता का असली तापमान है, इसी समय का। ऐसी सेवा को ए-पी-आई कहते हैं।"],hold=4,sfx=W),
S("flow","The complete flow",["पूरा रास्ता देखिए। आपका पाइथन मौसम सेवा से पूछता है, और हर घंटे की संभावना वापस आती है।","बारिश है, तो सेंड आपके फ़ोन पर मैसेज भेजता है। और हर सुबह गिटहब यह सब शुरू करता है, लैपटॉप बंद हो, तब भी।"],sfx=W),
S("two","Step 2: what time is it there?",["दूसरा क़दम। जवाब में समय भी है। उसे नाओ में रखिए, और शहर और तापमान के साथ प्रिंट कीजिए।","चलाइए। अरे! नीचे विंडोज़ की घड़ी में सुबह है, और प्रोग्राम कहता है, अभी रात है!"],hold=4,sfx=W),
S("why","Five and a half hours wrong",[me("यह लंदन वाला समय है, यानी जी-एम-टी। भारत उससे साढ़े पाँच घंटे आगे है।"),"सोचिए, बारिश दोपहर ढाई बजे है, और आपका प्रोग्राम कहता है, सुबह नौ बजे। कोई एरर नहीं, बस ग़लत छाता।"],sfx=[[0,"whoosh"],[1,"impact"]]),
S("three","Step 3: the repair",["तीसरा क़दम, इलाज। सिर्फ़ एक नई लाइन, टाइमज़ोन बराबर ऑटो। पर गेट वाली लाइन से पहले, वरना सवाल बिना उसके चला जाएगा।","चलाइए। अब प्रोग्राम और घड़ी, दोनों साथ हैं।"],hold=4,sfx=W),
S("four","Step 4: when will it rain?",["चौथा क़दम, बारिश कब? सवाल में एक और चीज़, हर घंटे बारिश की संभावना। फिर ख़ाली लिस्ट, वेट।","ज़िप घंटा और संभावना साथ-साथ देता है। तीन शर्तें। घंटा अभी के बाद का हो, आज का हो, और संभावना कम से कम साठ हो।","चलाइए। ख़ाली लिस्ट, यानी कोलकाता में आज बारिश नहीं। जनवरी है, तो यह बिल्कुल सही है।"],hold=4,sfx=W),
S("five","Step 5: the message",["पाँचवाँ क़दम, मैसेज। अगर वेट में कुछ है, तो सेंड, पहले घंटे के साथ। नहीं तो सिर्फ़ एक प्रिंट। सूखे दिन फ़ोन चुप रहेगा।","अब जाँचिए। ऐसा शहर लिखिए, जहाँ आज सच में बारिश है, और चलाइए।","और छाता आ गया! यह प्रैक्टिस फ़ोन है, आपके कंप्यूटर की एक विंडो। असली टेलीग्राम भी जुड़ता है।"],hold=4,sfx=W),
S("check","Is it really right?",["पर बारिश तो रोज़ नहीं होती। इसलिए चेक मी एक नक़ली आसमान बनाता है, कभी सूखा, कभी गीला।","सुबह की पुरानी बारिश गिनी नहीं जानी चाहिए, कल की भी नहीं। सात में से छह, यानी आपका अलर्ट सही है! सातवाँ आपका चैलेंज है।"],hold=2,sfx=W),
S("six","Step 6: with the laptop off",["छठा क़दम, लैपटॉप बंद, फिर भी अलर्ट। इसके लिए गिटहब का फ़्री अकाउंट चाहिए, और आपका टेलीग्राम बॉट। ज़िप वाली रेन डॉट वाय-एम-एल में लिखा है, कब और क्या चलाना है।","यह फ़ाइल डॉट गिटहब, वर्कफ़्लोज़ फ़ोल्डर में रखिए। टोकन और चैट आई-डी सिर्फ़ सीक्रेट्स में, कभी फ़ाइल में नहीं। फिर रन वर्कफ़्लो दबाइए। हरा टिक, यानी चल गया।","एक बात। यहाँ भी समय लंदन का है। एक सत्रह वहाँ, यानी हमारे यहाँ सुबह छह सैंतालीस।"],hold=4,sfx=W),
S("help","If it does not work",["नहीं चला? ये पाँच बातें देखिए। और याद रखिए, पूर्वानुमान एक संभावना है, वादा नहीं। और सूखे दिन मैसेज न आना ही सही है।"],hold=5),
S("run","One rainy morning from the inside",["एक बारिश वाली सुबह, अंदर से देखिए। छह सैंतालीस हुए, और गिटहब ने आपका पाइथन जगाया। आपका लैपटॉप बंद है।","पाइथन ने मौसम सेवा से पूछा। हर घंटे की संभावना आई। पुराने घंटे और कल के घंटे हट गए, और एक गीला घंटा बचा।","सेंड ने मैसेज भेजा। फ़ोन बजा, और छाता आपके हाथ में है।"],sfx=W),
S("own","Not only rain",["यह सेवा और भी बहुत कुछ जानती है। एपेरेंट टेम्परेचर, यानी गर्मी कितनी महसूस होगी। यू-वी इंडेक्स, यानी धूप कितनी तेज़ है। सिर्फ़ शब्द और शर्त बदलिए।","किसान के लिए, दुकान के लिए, या मम्मी के कपड़े सुखाने के लिए। आपके घर में किसे यह मैसेज चाहिए?"],sfx=W),
S("challenge","Your turn",["अब आपकी बारी। मैसेज में सिर्फ़ पहला नहीं, सारे गीले घंटे आएँ। जॉइन पूरी लिस्ट को एक टेक्स्ट में जोड़ देता है।","चेक मी में सात में से सात आए, तो कमेंट में लिखिए, आपका शहर, और आज बारिश है या नहीं।"],hold=4),
S("outro","The next step",[me("अच्छा प्रोग्राम वो नहीं, जो बहुत बोलता है। अच्छा वो है, जो सही समय पर बोलता है, और बाक़ी समय चुप रहता है।"),"अगला क़दम, एक कैमरा, जो इंसान को देखते ही आपको मैसेज भेजता है। सब्सक्राइब कीजिए, मिलते हैं अगले प्रोजेक्ट में।"])]
if __name__=="__main__":
    d=json.loads(p.read_text(encoding="utf-8")); d["scenes"]=scenes
    T="Weather App in Python: Rain Alert with a Free API (Hindi)"
    d["title"]=T.replace(" (Hindi)","")
    d["practical"]={"project":"rain-alert","problem":"Nobody looks at the weather every morning, and then it rains without an umbrella.",
    "learn":"The student can ask a free API from Python, notice and repair a wrong time zone, find the rainy hours of today, send a message only when it matters, and let GitHub start it every morning.",
    "workflow":[["Ask for one thing first, and look at the answer","then you know what comes back"],["Compare the time in the answer with your own clock","a wrong time zone gives no error"],["Filter: after now, today, and likely enough","old hours and tomorrow would give wrong alarms"],["Be silent when nothing happens","a message every day is soon ignored"],["Test with a sky that you invent","it does not rain every day"]],
    "roles":{"see_it":["hook"],"setup":["ready","help"],"workflow":["one","flow","two","three","four","five","check","six","run"],"mistake":["why"],"limits":["help"],"your_own":["own","challenge"]},
    "setup":["python my_rain.py","python check_me.py"],
    "wins":[["hook","a message before it rains"],["one","the real temperature of his city"],["two","he sees that the time is wrong"],["why","he knows why: London"],["three","the right time with one line"],["four","the rainy hours of today"],["five","the umbrella is on the phone"],["check","6 of 7 checks are done"],["six","GitHub starts it with the laptop off"],["challenge","all rainy hours are in the message"]],
    "loop":["hook","why","Why is the alert five and a half hours wrong, without an error?"],"recap":"run","flow":{"map":"flow","run":"run","here":["two","three","four","five","six","check"]},
    "screens":"none: a full film of a real Windows screen with VS Code, the real forecast of the day, the practice phone and the public GitHub Actions page, studio/film/pfa_weather_alert",
    "your_own":"Your own city, and other questions for the same service: apparent_temperature, uv_index, wind_speed_10m."}
    d["seo"].update(title=T,keyword="weather app python",lead=["Build a weather app in Python that sends you a rain alert: it asks a free weather API about your city, and only when rain is likely today, a message says: Take an umbrella!",
    "Six steps for beginners, filmed on a real Windows computer with the real forecast of the day, 20 lines that you type: ask the free Open-Meteo API without a key, repair the time that is 5 hours and 30 minutes wrong, find the rainy hours, send the message to a practice phone or your own Telegram bot, and let GitHub Actions start it every morning while your laptop is off."],
    tags=["weather app python","weather api python","free weather api","python project hindi","rain alert python","open meteo api python","python api for beginners","telegram bot python hindi","github actions python","python requests tutorial hindi","weather project in python","python automation hindi"],
    hi={"title":"बारिश से पहले फ़ोन पर मैसेज | Weather App in Python","lead":["Weather app Python में: फ़्री weather API से आपके शहर का मौसम पूछिए, और सिर्फ़ बारिश वाले दिन मैसेज पाइए: छाता ले लो!","छह क़दम, असली Windows स्क्रीन और उस दिन का असली पूर्वानुमान, 20 लाइनें जो आप ख़ुद लिखेंगे: बिना key वाला Open-Meteo API, साढ़े पाँच घंटे ग़लत समय का इलाज, बारिश के घंटे, प्रैक्टिस फ़ोन या आपका Telegram bot, और GitHub Actions, जो हर सुबह लैपटॉप बंद होने पर भी चलता है।"]})
    n=sum(len(x if isinstance(x,str) else x["me"]) for s in scenes for x in s["say"]); print(n,"signs, about",round((n*.067+sum(s.get("hold",0) for s in scenes))/60,1),"min")
    p.write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding="utf-8")
