import shlex
def keys(s, gap=.05):
    """types one sign after the other in one adb shell"""
    c=[]
    for ch in s:
        c.append("input keyevent 66" if ch=="\n" else "input keyevent 62" if ch==" " else "input text "+shlex.quote(ch.replace("%","%%")))
        c.append(f"sleep {gap}")
    sh("; ".join(c))
t(146,320,2); pic("name"); a=time.time(); keys("index.html"); print("sec",time.time()-a); t(233,429,1); pic("n2"); time.sleep(2); pic("n3")
