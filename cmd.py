import json, urllib.request
adb("forward","tcp:9222","localabstract:chrome_devtools_remote")
t=[x for x in json.load(urllib.request.urlopen("http://localhost:9222/json")) if "app-pad" in x["url"]][0]
import sys, importlib, site; r=subprocess.run([sys.executable,"-m","pip","install","--user","-q","websocket-client","--break-system-packages"],capture_output=True,text=True); print(r.stderr[-300:]); sys.path.append(site.getusersitepackages()); importlib.invalidate_caches()
import websocket
ws=websocket.create_connection(t["webSocketDebuggerUrl"],suppress_origin=True); n=0
def js(e,wait=True):
    global n
    n+=1; ws.send(json.dumps(dict(id=n,method="Runtime.evaluate",params=dict(expression=e,awaitPromise=wait,returnByValue=True))))
    while True:
        r=json.loads(ws.recv())
        if r.get("id")==n: return r["result"].get("result",{}).get("value", r["result"])
print(js("import('https://cdn.jsdelivr.net/npm/@stlite/browser@1.16.0/build/stlite.js').then(m=>JSON.stringify(Object.keys(m))).catch(e=>String(e.stack||e))"))
print(js("(async()=>{const m=await import('https://cdn.jsdelivr.net/npm/@stlite/browser@1.16.0/build/stlite.js');const d=document.createElement('div');document.body.append(d);try{const c=(m.mount||m.default)({entrypoint:'app.py',files:{'app.py':'import streamlit as st\\nst.write(1)'}},d);return 'mounted '+Object.keys(c)}catch(e){return String(e.stack||e)}})()"))
