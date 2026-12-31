print(sh("pm list packages | grep -i webapk")); pic("now"); sh("input swipe 540 1700 540 500 300"); time.sleep(2); pic("drawer"); print([x[0] for x in F.names(False)][-30:])
print(sh("dumpsys shortcut com.android.chrome | grep -i 'kharcha' | head -5"))
