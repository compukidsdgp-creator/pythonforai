import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]
f=R/'studio/build/pfa_jarvis_control/timeline.json'
V={}
try:
    from views_hands import V
except ImportError: pass
views={}
if f.exists() and V:
    t={s['id']:s for s in json.load(open(f))['scenes']}
    at=lambda s,i,q,d=1.9: round(t[s]['steps'][i]+min(t[s]['lens'][i]*q,max(0,t[s]['lens'][i]-d))-t[s]['start'],1)
    if all(v[0] in t for v in V.values()): views={k:[f"{v[0]}+{at(*v[:3])}",v[3],1.8] for k,v in V.items()}
END="पूरा वीडियो और फ़्री कोड हमारे यूट्यूब चैनल पर है — पाइथन फ़ॉर ए-आई।"
rs=[
dict(n=1,kind="mistake",title="I said no. Jarvis did it anyway 😅 #shorts",text="I told my own Jarvis not to open Notepad, and he opened it. The reason is one missing check.",tags=["python","jarvis","voiceassistant","pythonmistakes","coding"],
 say=["जार्विस ने उल्टा काम कर दिया!","मैंने कहा, नोटपैड मत खोलो। और उसने खोल दिया।","कान ठीक थे। उसने मत साफ़ सुना था।","पर कोड सिर्फ़ नोटपैड शब्द ढूँढ रहा था।","इलाज, पहले मना करने वाले शब्द देखो।","अब वो कहता है, ठीक है, नहीं खोलता।","हाथ देने से पहले, रुकना सिखाइए।",END],
 screen=["Jarvis did the opposite!","“Do NOT open Notepad”","He heard it clearly","The code saw one word","First: look for “no”","“OK, I will not”","Teach him to stop first","Full video + free code"],
 shots=[["bad"],["not"],["heard"],["loop"],["no"],["good"],["order"],["files"]]),
dict(n=2,gap=0.24,kind="trick",title="Hindi word, English file name 🤯 #shorts",text="The file is called Resume, and Jarvis hears Hindi letters. So we compare the sound, not the letters.",tags=["python","hindi","jarvis","pythontricks","ai"],
 say=["फ़ाइल वहीं है, पर पाइथन को मिलती नहीं!","मैंने हिंदी में कहा, मेरा रिज़्यूमे खोलो।","फ़ाइल का नाम अंग्रेज़ी में है।","पाइथन के लिए एक भी अक्षर एक जैसा नहीं।","पर बोलिए, तो दोनों की आवाज़ एक है।","तो अक्षर नहीं, आवाज़ मिलाइए।","मिल गई! और गाना भी ऐसे ही मिलता है।",END],
 screen=["The file is there. Python?","“मेरा रिज़्यूमे खोलो”","Name: Resume.pdf","Not one letter is the same","But the same sound","Compare the sound","Found! Songs, too","Full video + free code"],
 shots=[["miss"],["ask"],["two"],["two2"],["same"],["code"],["files"],["song"]]),
dict(n=3,gap=0.24,kind="hook",title="My voice opens my apps 🎙️ #shorts",text="Twenty-two lines of Python: apps, files and songs open when you say so. Free, on your own computer.",tags=["python","jarvis","automation","learnpython","voicecontrol"],
 say=["बोलिए, और लैपटॉप ख़ुद खोल देगा!","कैलकुलेटर खोलो। और खुल गया।","मेरा रिज़्यूमे खोलो। वो भी मिल गया।","बारिश वाला गाना चलाओ। और गाना बज गया।","एक सूची, एक फ़ंक्शन, और आपकी आवाज़।","और यह कुछ भी डिलीट नहीं कर सकता।","सिर्फ़ बाईस लाइनें, आप ख़ुद लिख सकते हैं।",END],
 screen=["Say it, and it opens","“Open the calculator”","“Open my resume”","“Play the rain song”","One list, one function","It can never delete","Only 22 lines","Full video + free code"],
 shots=[["calc"],["calc2"],["files"],["song"],["list"],["safe"],["code21"],["files2"]])]
json.dump(dict(id="pfa_jarvis_control",views=views,reels=rs),open(R/'studio/reels/pfa_jarvis_control.json','w'),ensure_ascii=False,indent=1)
