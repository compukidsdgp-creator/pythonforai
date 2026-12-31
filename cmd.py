sh('am start -a android.intent.action.VIEW -d "https://edit.share.stlite.net/" com.android.chrome')
time.sleep(45)
pic("a"); time.sleep(30); pic("b")
print(sh("getprop ro.build.version.release"))
