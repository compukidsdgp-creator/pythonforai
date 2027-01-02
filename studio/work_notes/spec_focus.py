import json
from pathlib import Path
p=Path(__file__).resolve().parents[1]/"specs/pfa_phone_distraction.json"
S=lambda id,label,say,**k:dict(id=id,label=label,say=say,**k)
me=lambda t:{"me":t}
W=[[0,"whoosh"]]
scenes=[
S("hook","Put me down!",["फ़ोन हाथ में? पाँच सेकंड, और मैसेज आ गया। मुझे नीचे रखो!","कैमरे ने तस्वीर दी, ए-आई ने फ़ोन पहचाना, और पाइथन ने सेकंड गिने। यह फ़ोकस कोच आज आप लिखेंगे, सिर्फ़ तेईस लाइनें।","पर बीच में एक मज़ेदार गड़बड़ है। घड़ी बार-बार शून्य हो जाती है, और मैसेज कभी नहीं आता!"],sfx=[[0,"whoosh"]]),
S("intro","Python for AI",[],hold=1.8,sfx=[[0,"whoosh"],[.72,"impact"],[1.6,"whoosh"]]),
S("ready","Get ready",["पाइथन और वी-एस कोड चाहिए। डिस्क्रिप्शन से ज़िप लीजिए, खोलिए, और स्टार्ट हियर पर डबल क्लिक। पहली बार पाँच से दस मिनट लगते हैं, क्योंकि ए-आई मॉडल भी आता है।","वी-एस कोड में बिल्ड इट फ़ोल्डर खोलिए, और नई फ़ाइल, माय फ़ोकस डॉट पी-वाय। कोई अकाउंट नहीं। कैमरा भी अभी नहीं चाहिए, नमूना वीडियो साथ में है।"]),
S("one","Step 1: the AI sees",["पहला क़दम, ए-आई की आँख। योलो मॉडल लोड कीजिए, और कैमरा। अभी कैमरे की जगह नमूना वीडियो है।","फिर एक लूप। तस्वीर लो, मॉडल को दो, और नतीजा विंडो में दिखाओ। यही बार-बार।",me("चलाइए। इंसान मिल गया! और देखिए, जैकेट की टोपी को वो कुत्ता समझ रहा है। ए-आई ग़लत भी होता है।")],hold=4,sfx=W),
S("flow","The complete flow",["पूरा रास्ता देखिए। कैमरा तस्वीर देता है, और योलो उसमें फ़ोन ढूँढता है।","आपका पाइथन सेकंड गिनता है। पाँच से ज़्यादा हुए, तो सेंड मैसेज भेजता है, और आपका फ़ोन बजता है। तस्वीर कंप्यूटर से बाहर नहीं जाती।"],sfx=W),
S("two","Step 2: only the phone",["दूसरा क़दम, सिर्फ़ काम की चीज़ें। क्लासेज़ में शून्य, यानी इंसान, और सड़सठ, यानी सेल फ़ोन। फिर देखिए, नामों में सेल फ़ोन है या नहीं।","चलाइए। नो फ़ोन, और जैसे ही फ़ोन दिखा, फ़ोन! कुत्ता भी ग़ायब।"],hold=4,sfx=W),
S("three","Step 3: count the seconds",["तीसरा क़दम, घड़ी। फ़ोन दिखा, तो स्टार्ट में समय याद रखो। नहीं दिखा, तो स्टार्ट ख़ाली।","अभी का समय, घटा शुरू का समय। इतने सेकंड से फ़ोन हाथ में है। अब चलाइए।"],hold=4,sfx=W),
S("why","Why does it start again?",["दो, तीन, चार, और फिर शून्य! फ़ोन तो हाथ में ही है। फिर दो, तीन, और फिर शून्य।","यहाँ देखिए। हाथ हिला, तस्वीर धुंधली हुई, और मॉडल को एक पल के लिए फ़ोन नहीं दिखा। बस, घड़ी शुरू से।","तो पाँच सेकंड कभी पूरे नहीं होंगे, और मैसेज कभी नहीं जाएगा।"],sfx=[[0,"whoosh"],[1,"impact"]]),
S("four","Step 4: patience",["चौथा क़दम, थोड़ा सब्र। लास्ट में याद रखिए, फ़ोन आख़िरी बार कब दिखा। दो सेकंड से ज़्यादा ग़ायब रहे, तभी शून्य।","चलाइए। तस्वीर धुंधली हुई, पर घड़ी चलती रही। पाँच, छह, सात!"],hold=4,sfx=W),
S("five","Step 5: the message",["पाँचवाँ क़दम, मैसेज। पाँच सेकंड से ज़्यादा, और अभी तक बताया नहीं, तो सेंड। फिर टोल्ड को ट्रू कीजिए, वरना हर तस्वीर पर मैसेज आएगा।","और आ गया! यह प्रैक्टिस फ़ोन है, आपके कंप्यूटर की एक विंडो। असली टेलीग्राम भी जुड़ता है, तरीक़ा ज़िप में लिखा है।"],hold=4,sfx=W),
S("check","Is it really right?",["अब जाँच। चेक मी एक नक़ली कैमरा और नक़ली घड़ी लगाता है। दो मिनट की पढ़ाई, कुछ ही सेकंड में।","चार बार फ़ोन उठता है, और तस्वीर धुंधली भी होती है। सात में से छह, यानी आपका कोच सही है! सातवाँ आपका चैलेंज है।"],hold=2,sfx=W),
S("six","Step 6: your own camera",["छठा क़दम, अब आपका कैमरा। नमूना वीडियो हटाइए, और शून्य लिखिए। बस इतना ही। शून्य यानी लैपटॉप का अपना कैमरा।",me("फिर किताब खोलिए, फ़ोन पास रखिए, और देखिए, आप कितनी जल्दी पकड़े जाते हैं।")],hold=3,sfx=W),
S("help","If it does not work",["नहीं चला? ये पाँच बातें देखिए। और याद रखिए, ए-आई हर फ़ोन नहीं पकड़ता। हमारे टेस्ट में सौ में से क़रीब अस्सी मिले। और मेज़ पर रखा फ़ोन भी गिना जाता है।"],hold=5),
S("run","One catch from the inside",["एक पकड़, अंदर से देखिए। कैमरे ने तस्वीर दी। योलो को इंसान दिखा, और सेल फ़ोन भी।","पाइथन ने समय लिख लिया। अगली तस्वीर धुंधली थी, फ़ोन नहीं मिला। पर दो सेकंड का सब्र है, तो घड़ी चलती रही, और पाँच सेकंड पार।","सेंड ने मैसेज भेजा, और टोल्ड ट्रू हो गया। फ़ोन पर सिर्फ़ एक मैसेज, मुझे नीचे रखो।"],sfx=W),
S("own","Not only the phone",["सिर्फ़ फ़ोन ही नहीं। बोतल उनतालीस है, कप इकतालीस, किताब तिहत्तर। नंबर और नाम बदलिए, तो यही प्रोग्राम पानी पीने की याद दिला सकता है।","बस, इसे अपने ऊपर चलाइए, या उससे पूछकर, जो कैमरे के सामने है। यह पढ़ाई का साथी है, किसी पर नज़र रखने का औज़ार नहीं।"],sfx=W),
S("challenge","Your turn",["अब आपकी बारी। फ़ोन कितनी बार उठाया? जब स्टार्ट ख़ाली हो, और फ़ोन दिखे, तो पिकअप्स में एक जोड़िए, और आख़िर में प्रिंट कीजिए।","चेक मी में सात में से सात आए, तो कमेंट में लिखिए, एक घंटे में आपने फ़ोन कितनी बार उठाया।"],hold=4),
S("outro","The next step",[me("सबसे अच्छा कोच वो है, जिसकी एक दिन ज़रूरत न रहे। पढ़ते समय फ़ोन दूसरे कमरे में रखकर देखिए।"),"अगला क़दम, एक रोबोट, जो बारिश से पहले आपको मैसेज भेजता है। सब्सक्राइब कीजिए, मिलते हैं अगले प्रोजेक्ट में।"])]
if __name__=="__main__":
    d=json.loads(p.read_text(encoding="utf-8")); d["scenes"]=scenes
    T="Phone Distraction Detector in Python: YOLO Project (Hindi)"
    d["title"]=T.replace(" (Hindi)","")
    d["practical"]={"project":"phone-distraction","problem":"You want to study, and the phone is in your hand again. You do not notice how long.",
    "learn":"The student can let an AI model look at a camera picture, count how long a thing is there, survive pictures in which the model misses it, and send one message at the right moment.",
    "workflow":[["Look at everything that the model sees first","its mistakes show you what you must filter"],["Keep only the things that you need","less work and fewer false alarms"],["Give the program patience","a camera and a model miss something now and then"],["Remember what was already said","one message, not one in every picture"],["Test with a clock and a camera that you control","two minutes of study in a few seconds"]],
    "roles":{"see_it":["hook"],"setup":["ready","help"],"workflow":["one","flow","two","three","four","five","check","six","run"],"mistake":["why"],"limits":["help"],"your_own":["own","challenge"]},
    "setup":["python my_focus.py","python camera.py","python check_me.py"],
    "wins":[["hook","a phone is caught after five seconds"],["one","the AI finds a person, and a dog that is no dog"],["two","the window says PHONE!"],["three","the seconds run"],["why","he sees the blurred picture that resets the clock"],["four","the clock goes on"],["five","the message is on the phone"],["check","6 of 7 checks are done"],["six","his own camera works with one change"],["challenge","the pickups are counted"]],
    "loop":["hook","why","Why does the clock start again and again, although the phone is in the hand?"],"recap":"run","flow":{"map":"flow","run":"run","here":["two","three","four","five","six","check"]},
    "screens":"none: a full film of a real Windows screen with VS Code, the picture window of the program and the practice phone, studio/film/pfa_phone_distraction. The sample video is one CC0 photo with a moving camera",
    "your_own":"Your own webcam, Camera(0), and other things from the list of the model: bottle 39, cup 41, book 73."}
    d["seo"].update(title=T,keyword="phone distraction detector python",lead=["Build a phone distraction detector in Python: YOLO finds the phone in your hand, a clock counts the seconds, and after 5 seconds a message says: Put me down!",
    "Six steps for beginners, filmed on a real Windows computer, 23 lines that you type: load YOLO, find only the phone, count the seconds, repair the clock that starts again and again, send one message to a practice phone (or your own Telegram bot), and use your own webcam. No account and no key needed, and a sample video is in the free kit. The pictures stay on your computer."],
    tags=["phone distraction detector","phone distraction detector python","yolo project for beginners","python project hindi","phone detection python","yolo26","ultralytics yolo python","opencv webcam python","object detection python hindi","focus tracker python","study app python","telegram bot python hindi"],
    hi={"title":"पढ़ते समय फ़ोन उठाया? AI पकड़ लेगा | Python YOLO Project","lead":["Phone distraction detector Python में: YOLO आपके हाथ का फ़ोन पहचानता है, घड़ी सेकंड गिनती है, और पाँच सेकंड बाद मैसेज आता है: मुझे नीचे रखो!","छह क़दम, असली Windows स्क्रीन पर, 23 लाइनें जो आप ख़ुद लिखेंगे: YOLO मॉडल, सिर्फ़ फ़ोन पहचानना, सेकंड गिनना, बार-बार शून्य होने वाली घड़ी का इलाज, प्रैक्टिस फ़ोन या आपके Telegram bot पर एक मैसेज, और आपका अपना वेबकैम। कोई अकाउंट या key ज़रूरी नहीं। नमूना वीडियो फ़्री ज़िप में है। तस्वीरें आपके कंप्यूटर पर ही रहती हैं।"]})
    n=sum(len(x if isinstance(x,str) else x["me"]) for s in scenes for x in s["say"]); print(n,"signs, about",round((n*.067+sum(s.get("hold",0) for s in scenes))/60,1),"min")
    p.write_text(json.dumps(d,ensure_ascii=False,indent=1),encoding="utf-8")
