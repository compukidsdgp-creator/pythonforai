print(js("[...document.querySelectorAll('#app [data-testid]')].map(e=>e.dataset.testid).join(' ')"))
pic("now")
def tapname(w):
    b=find(w,8); 
    if not b: print("missing",w); return
    tap((b[0]+b[2])/2,(b[1]+b[3])/2); time.sleep(1)
def amount(v):
    b=[x for x in names(False) if x[1]=="EditText" and x[2][1]>600]
    print(b[:2])
    q=b[-1][2]; tap(q[0]+80,(q[1]+q[3])/2); time.sleep(1.5); sh("input keyevent 123"); [sh("input keyevent 67") for _ in range(5)]; sh(f"input text {v}"); time.sleep(.5)
amount(40); pic("typed"); tapname("Add"); time.sleep(3); pic("add1"); tapname("Add") ; time.sleep(3); pic("add2")
amount(25); tapname("Add"); time.sleep(4); pic("add3")
t=time.time(); code("step5_limit.py"); js("delete document.documentElement.dataset.ready"); press("▶ Run"); print("again",ready(60),round(time.time()-t,1)); time.sleep(3); pic("again")
press("✓ Check"); time.sleep(6); pic("check"); print(js("document.querySelector('#res pre').innerText"))
