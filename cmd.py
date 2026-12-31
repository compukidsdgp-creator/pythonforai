import http.server, threading, functools
W="/home/runner/work/pythonforai/pythonforai/website"
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
threading.Thread(target=http.server.ThreadingHTTPServer(("",8010),functools.partial(Q,directory=W)).serve_forever,daemon=True).start()
import sys
open("/tmp/m.py","w").write('''
import time,collections
from playwright.sync_api import sync_playwright
CODE=open("/home/runner/work/pythonforai/pythonforai/projects/kharcha-python-app/steps/step1_screen.py").read(); CODE5=open("/home/runner/work/pythonforai/pythonforai/projects/kharcha-python-app/steps/step5_limit.py").read()
with sync_playwright() as p:
    b=p.chromium.launch(); 
    for name,code,rate in (("step1",CODE,1),("step1 again, cached",CODE,1),("step1, cpu 4x slower",CODE,4),("step5",CODE5,1)):
        if name!="step1 again, cached" : c=b.new_context(viewport=dict(width=412,height=915))
        g=c.new_page(); s=c.new_cdp_session(g); s.send("Network.enable"); sz=collections.Counter(); url={}
        s.on("Network.responseReceived",lambda e:url.__setitem__(e["requestId"],e["response"]["url"])); s.on("Network.loadingFinished",lambda e:sz.update({url.get(e["requestId"],"?"):e["encodedDataLength"]}))
        if rate>1: s.send("Emulation.setCPUThrottlingRate",dict(rate=rate))
        c.on("response",lambda r:None)
        g.goto("http://localhost:8010/pad/"); g.evaluate("t=>{const s=document.getElementById('src');s.value=t;s.dispatchEvent(new Event('input'))}",code); t=time.time(); g.click("#run"); g.wait_for_function("document.documentElement.dataset.ready",timeout=240000)
        print(name,round(time.time()-t,1),"s, page downloads MB",round(sum(sz.values())/1e6,1),flush=True)
        if name=="step1": print([ (k.split("/")[-1][:40],round(v/1e6,1)) for k,v in sz.most_common(8)])
''')
r=subprocess.run("pip install -q playwright --break-system-packages && python3 -m playwright install --with-deps chromium > /dev/null 2>&1; cat /proc/net/dev | grep eth0; python3 /tmp/m.py; cat /proc/net/dev | grep eth0",shell=True,capture_output=True,text=True); print(r.stdout[-2500:],r.stderr[-800:])
