def typ(s, gap=.05):
    """⇥ end of line, ↓ next line, everything else is typed"""
    K={"\n":66," ":62,"⇥":123,"↓":20,"↑":19,"⌫":67,"⇤":122,"⎋":111}
    c=[]
    for ch in s:
        c.append(f"input keyevent {K[ch]}" if ch in K else "input text "+shlex.quote(ch)); c.append(f"sleep {gap}")
    r=adb("shell","; ".join(c))
    if r.strip(): print(r)
sh("input keyevent 4"); time.sleep(2); pic("back"); 
t(150,300,1.5); sh("input keyevent 123"); typ("⇥\n<script>"); time.sleep(.6); pic("s"); typ("\n"); time.sleep(.6); pic("s2"); typ("let items = [];\nfunction add() {"); time.sleep(.6); pic("s3"); typ("\n"); time.sleep(.6); pic("s4"); typ("items.push(Number(amount.value));"); time.sleep(.6); pic("s5")
