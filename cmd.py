import http.server, threading, functools, os, json, urllib.request, sys, importlib, site
W="/home/runner/work/pythonforai/pythonforai/website"
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
    def end_headers(self): self.send_header("Cache-Control","no-store"); super().end_headers()
threading.Thread(target=http.server.ThreadingHTTPServer(("",8000),functools.partial(Q,directory=W)).serve_forever,daemon=True).start()
adb("reverse","tcp:8000","tcp:8000")
subprocess.run([sys.executable,"-m","pip","install","--user","-q","websocket-client","--break-system-packages"],capture_output=True); sys.path.append(site.getusersitepackages()); importlib.invalidate_caches()
import websocket
S=W+"/../projects/kharcha-python-app/steps/"
def go(url="http://localhost:8000/pad/"):
    sh(f'am start -a android.intent.action.VIEW -d "{url}" com.android.chrome')
go(); time.sleep(12)
press("Use without an account",must=False); time.sleep(3); press("No thanks",must=False); time.sleep(5)
adb("forward","tcp:9222","localabstract:chrome_devtools_remote")
ws=None; n=0
def link(part="/pad"):
    global ws
    t=[x for x in json.load(urllib.request.urlopen("http://localhost:9222/json")) if part in x["url"]][0]
    ws=websocket.create_connection(t["webSocketDebuggerUrl"],suppress_origin=True)
def js(e):
    global n
    n+=1; ws.send(json.dumps(dict(id=n,method="Runtime.evaluate",params=dict(expression=e,awaitPromise=True,returnByValue=True))))
    while True:
        r=json.loads(ws.recv())
        if r.get("id")==n: return r["result"].get("result",{}).get("value", r["result"])
link()
def code(name):
    js("_s=document.getElementById('src');_s.value="+json.dumps(open(S+name).read())+";_s.dispatchEvent(new Event('input'));1")
def ready(sec=150):
    a=time.time()
    while time.time()-a<sec:
        r=js("document.documentElement.dataset.ready||''")
        if r: return r
        time.sleep(1)
js("var _s=document.getElementById('src');1")
code("step2_adds.py"); pic("code"); press("▶ Run"); time.sleep(3); pic("wait"); print("first run ms",ready()); time.sleep(1); pic("app"); names()
