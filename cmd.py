typ('script>'); time.sleep(.6); pic("d"); t(274,422,2); print(sh("cat /sdcard/Download/kharcha/index.html")); t(283,63,5); 
def putin(v):
    b=find("amount"); tap((b[0]+b[2])/2,(b[1]+b[3])/2); time.sleep(1); typ(v); b=find("Add"); tap((b[0]+b[2])/2,(b[1]+b[3])/2); time.sleep(.8)
putin("40"); pic("r"); putin("25"); pic("r2"); print(names(False))
