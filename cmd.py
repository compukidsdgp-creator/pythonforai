sh("cmd connectivity airplane-mode disable"); F.home(); sh("monkey -p com.foxdebug.acode -c android.intent.category.LAUNCHER 1"); time.sleep(16); pic("ac"); F.play(); F.home()
F.press("Chrome",pause=3); pic("ch"); F.press("More options|Customize and control Google Chrome", pause=1.8); pic("me")
if not F.press("Install app",4,must=False): F.press("Add to Home screen")
time.sleep(1.5); F.press("Install",pause=1)
for i in range(4): time.sleep(2); pic("i"); 
print([x[0] for x in F.names(False)][-30:])
