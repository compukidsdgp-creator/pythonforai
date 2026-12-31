"""First look: which browser, does the editor run, where does it stop."""
import time
from phone import *
print(sh("wm size; wm density; pm list packages | grep -E 'chrome|acode|documentsui'"))
print(adb("install", "-g", "/tmp/acode.apk"))
pic("home")
sh("monkey -p com.foxdebug.acode -c android.intent.category.LAUNCHER 1"); time.sleep(14)
pic("acode"); names()
for t in ("Close|Skip|Got it|Ok|Allow|While using the app",) * 3:
    if press(t, 2, False): pic("after"); names()
sh("am start -a android.intent.action.VIEW -d https://pythonforai.in com.android.chrome"); time.sleep(10)
pic("chrome"); names()
for t in ("Use without an account|Accept & continue|No thanks|Got it|Not now",) * 4:
    if press(t, 3, False): pic("chrome")
time.sleep(5); pic("chrome_end"); names()
