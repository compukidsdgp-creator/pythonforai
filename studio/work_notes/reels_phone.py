import json
END="पूरा वीडियो और फ़्री कोड हमारे यूट्यूब चैनल पर है — पाइथन फ़ॉर ए-आई।"
VIEWS=json.load(open('/home/claude/work/views_phone.json')) if __import__('os').path.exists('/home/claude/work/views_phone.json') else {}
R=[
dict(n=1,kind="hook",title="No laptop: I wrote this app on my phone 📱 #shorts",text="25 lines, one free editor, your own icon. It opens in airplane mode too. Free code, step by step in Hindi.",tags=["appbanao","mobilecoding","javascript","androidapp","learntocode"],
 say=["यह ऐप फ़ोन पर ही लिखा गया है, लैपटॉप के बिना!","इसका अपना आइकन है।","एयरप्लेन मोड चालू है, और यह फिर भी खुलता है।","नया ख़र्चा जोड़िए, और पुराने भी याद रहते हैं।","कोड? सिर्फ़ पच्चीस लाइनें, एक फ़्री एडिटर में।","नया अकाउंट भी नहीं चाहिए, और पैसे भी नहीं।","आप अपने फ़ोन पर पहला ऐप किस काम का बनाएँगे?",END],
 screen=["Written on this phone","Its own icon","Airplane mode ON. It opens","It remembers every entry","25 lines in a free editor","₹0, no new account","Your first app?","Full video + free code"],
 shots=[["app"],["icon"],["air","app"],["app"],["code"],["code"],["app"],["orange"]]),
dict(n=2,kind="mistake",title="My app forgot everything after one reload 😱 #shorts",text="No error, and still every entry was gone. The reason is one line, and so is the repair: localStorage.",tags=["javascript","localstorage","codingmistakes","webdevelopment","learntocode"],
 say=["एक रीलोड, और ऐप सब कुछ भूल गया!","अभी यहाँ तीन ख़र्चे थे।","रीलोड किया, तो कुल शून्य। कोई एरर भी नहीं।","वजह यह लाइन है। पेज खुलते ही लिस्ट फिर ख़ाली।","इलाज है ब्राउज़र की डायरी, लोकल स्टोरेज।","हर ख़र्चे के बाद लिखो, और खुलते समय पढ़ो।","अब रीलोड कीजिए। सब अपनी जगह पर है।",END],
 screen=["One reload. Everything gone","Three entries","Total: 0. No error","Line 6 empties the list again","The repair: localStorage","Write after every entry, read at the start","Reload again: 215","Full video + free code"],
 shots=[["gone"],["three"],["gone"],["empty"],["store"],["store"],["still"],["app"]]),
dict(n=3,kind="trick",title="Any web page becomes an app icon on Android ✨ #shorts",text="Chrome, three dots, Install app. With a small file it even opens without internet.",tags=["androidtips","pwa","chrome","mobilecoding","javascript"],
 say=["आपका अपना वेब पेज, फ़ोन पर ऐप बन सकता है!","क्रोम में अपना पेज खोलिए।","ऊपर तीन डॉट, फिर इंस्टॉल ऐप।","अब होम स्क्रीन पर जोड़िए।","यह रहा आपका आइकन।","खुलता भी पूरी स्क्रीन पर है, ऐप की तरह, और प्ले स्टोर की ज़रूरत ही नहीं।","एक छोटी फ़ाइल जोड़ दें, तो बिना इंटरनेट भी चलता है।",END],
 screen=["Your page becomes an app","1. Open it in Chrome","2. Three dots, Install app","3. Add to home screen","Your own icon","Full screen, like an app","app.js: works offline too","Full video + free code"],
 shots=[["icon"],["chrome"],["menu"],["add"],["icon"],["app"],["air","app"],["orange"]])]
for r in R: assert len(r['say'])==len(r['screen'])==len(r['shots'])==8
json.dump(dict(id="pfa_phone_app",views=VIEWS,reels=R),open('/home/claude/pythonforai/studio/reels/pfa_phone_app.json','w'),ensure_ascii=False,indent=1)
