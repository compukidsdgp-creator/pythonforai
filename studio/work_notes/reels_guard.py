import json
from pathlib import Path
R=Path(__file__).resolve().parents[2]
t={s['id']:s for s in json.load(open(R/'studio/build/pfa_person_alert/timeline.json'))['scenes']}
at=lambda s,i,f,d=1.9: round(t[s]['steps'][i]+min(t[s]['lens'][i]*f,max(0,t[s]['lens'][i]-d))-t[s]['start'],1)
V={"both":["hook",0,.55,[40,30,1860,900]],"msg":["hook",1,.2,[1390,20,500,500]],"door":["hook",1,.5,[40,30,1290,880]],"flood":["hook",2,.15,[1390,20,500,930]],"count":["flood",0,.6,[110,170,930,650]],"floodphone":["flood",0,.75,[1390,20,500,930]],"same":["flood",1,.95,[1240,30,680,560]],"foot":["foot",0,.6,[40,330,1000,660]],"footclose":["foot",0,.9,[40,480,700,520]],"edge":["foot",1,.6,[0,60,1000,770]],"why":["foot",1,.97,[1240,30,680,640]],"one":["one",1,.95,[0,220,960,440]],"ask":["one",1,.95,[1240,30,680,560]],"pause":["four",0,.95,[0,150,960,640]],"pausecard":["four",0,.97,[1240,30,680,720]],"quiet":["four",1,.4,[1390,20,500,500]],"wait":["five",0,.97,[1240,30,680,780]],"waitcode":["five",0,.97,[0,150,960,640]],"whole":["five",1,.55,[100,60,1100,900]],"phonecam":["six",0,.97,[600,110,1220,720]],"addr":["six",1,.7,[100,720,1720,240]]}
views={k:[f"{v[0]}+{at(*v[:3])}",v[3],1.8] for k,v in V.items()}
END="पूरा वीडियो और फ़्री कोड हमारे यूट्यूब चैनल पर है — पाइथन फ़ॉर ए-आई।"
rs=[
dict(n=1,kind="hook",title="AI sends a photo when someone is at my door 🚪 #shorts",text="24 lines of Python: YOLO finds the person, and one clear photo arrives on the phone. Free code and every step in the full video.",tags=["python","yolo","ai","homeautomation","learnpython"],
 say=["दरवाज़े पर कौन? फ़ोटो फ़ोन पर!","कैमरा दरवाज़े को देखता है, आप कुछ भी कर रहे हों।","योलो, एक फ़्री ए-आई मॉडल, उसमें इंसान ढूँढता है।","पाइथन एक साफ़ फ़ोटो का इंतज़ार करता है।","फिर एक मैसेज, सिर्फ़ एक।","कैमरा? पुराना एंड्रॉयड फ़ोन भी चलेगा।","आप किस दरवाज़े पर लगाएँगे?",END],
 screen=["Who is at the door?","The camera watches","AI finds the person","It waits for a good photo","One message","An old phone is enough","Where would you use it?","Full video + free code"],
 shots=[["msg"],["door"],["one"],["waitcode"],["msg"],["phonecam"],["both"],["whole"]]),
dict(n=2,kind="mistake",title="My Python robot sent 78 messages 😱 #shorts",text="One person at the door, 78 messages on the phone. The reason is one line, and so is the repair.",tags=["python","pythonmistakes","automation","yolo","coding"],
 say=["एक इंसान, और अठहत्तर मैसेज!","फ़ोन रुकने का नाम ही नहीं ले रहा।","वजह देखिए। कैमरा हर सेकंड कई तस्वीरें देता है।","हर तस्वीर में वही इंसान, और हर बार एक मैसेज।","इलाज, याद रखो, पिछला मैसेज कब गया था।","बीस सेकंड से ज़्यादा हुए, तभी अगला।","अब एक मुलाक़ात, एक मैसेज।",END],
 screen=["1 person, 78 messages!","It does not stop","Many pictures a second","Every picture: send","Remember the last one","20 seconds of quiet","One visit, one message","Full video + free code"],
 shots=[["floodphone"],["count"],["same"],["flood"],["pause"],["pausecard"],["quiet"],["whole"]]),
dict(n=3,kind="trick",title="My AI camera only caught a foot 🦶 #shorts",text="The AI is right, and the photo is useless. Count how many pictures in a row show the person, then take the photo.",tags=["python","ai","yolo","computervision","learnpython"],
 say=["ए-आई ने भेजा, सिर्फ़ एक पैर!","बताइए, दरवाज़े पर कौन था? पता ही नहीं चलता।","किनारे पर पैर दिखा, और ए-आई बोला, इंसान।","पहचान तो सही थी, पर ऐसी फ़ोटो किसी काम की नहीं।","तो पाइथन गिनता है, कितनी तस्वीरों में वो लगातार दिखा।","दस से ज़्यादा हो गईं, तभी फ़ोटो भेजता है।","और अब, फ़ोटो में पूरा इंसान है।",END],
 screen=["AI sent me a foot","Who is this?","First picture: a foot","Right, but useless","Count the pictures","More than 10? Now!","The whole person","Full video + free code"],
 shots=[["footclose"],["foot"],["edge"],["why"],["waitcode"],["wait"],["whole"],["both"]])]
json.dump(dict(id="pfa_person_alert",views=views,reels=rs),open(R/'studio/reels/pfa_person_alert.json','w'),ensure_ascii=False,indent=1)
