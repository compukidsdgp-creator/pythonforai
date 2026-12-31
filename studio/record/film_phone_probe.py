"""Second look: how a folder is opened, how a file is made, typed and run in the editor."""
import time
from phone import *
adb("install", "-g", "/tmp/acode.apk"); sh("mkdir -p /sdcard/Documents/kharcha")
def look(n, w=1.5): time.sleep(w); pic(n); print("==", n); names()
sh("monkey -p com.foxdebug.acode -c android.intent.category.LAUNCHER 1"); time.sleep(12)
press("Cancel"); look("start")
press("Open Folder", 4, False); look("folder1", 3)
for t in ("Add.*storage|Add a storage|Select document|add storage",):
    press(t, 3, False); look("folder2", 3)
sh("input keyevent 4"); look("back1"); sh("input keyevent 4"); look("back2")
press("New File", 4, False); look("newfile", 2)
sh("input text index.html"); look("named"); press("OK", 3, False); look("file", 2)
tap(500, 700); time.sleep(1.5); look("tapped")
sh("input text '<h1%sid=\"total\">'"); time.sleep(1); look("typed")
sh("input text '0</h1>'"); sh("input keyevent 66"); sh("input text '<button%sonclick=\"add()\">Add</button>'"); look("typed2")
