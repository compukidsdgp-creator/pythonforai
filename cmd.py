import shutil
F=reload(); adb("uninstall","com.foxdebug.acode"); adb("shell","pm clear com.android.chrome"); F.before(); rec=F.begin()
try:
    F.ready(); F.s1(); F.s2(); F.s3(); F.s4(); F.s5(); F.install(); F.offline(); F.yours(); F.check()
finally:
    F.end(rec); shutil.copy(F.OUT/"film.mp4", PICS); shutil.copy(F.OUT/"log.json", PICS)
