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
print(js("navigator.userAgent"))
js("setTimeout(()=>location.reload(),300)"); time.sleep(6)
POLY="""(()=>{const P=Object.getPrototypeOf(Object.getPrototypeOf([][Symbol.iterator]()));const d=(k,f)=>{if(!P[k])Object.defineProperty(P,k,{value:f,writable:true,configurable:true})};
d('toArray',function(){return [...this]});d('map',function*(f){let i=0;for(const x of this)yield f(x,i++)});d('filter',function*(f){let i=0;for(const x of this)if(f(x,i++))yield x});d('some',function(f){for(const x of this)if(f(x))return true;return false});d('every',function(f){for(const x of this)if(!f(x))return false;return true});d('find',function(f){for(const x of this)if(f(x))return x});d('forEach',function(f){let i=0;for(const x of this)f(x,i++)});d('reduce',function(f,...a){return [...this].reduce(f,...a)});d('take',function*(n){for(const x of this){if(n--<=0)return;yield x}});d('drop',function*(n){for(const x of this)if(n--<=0)yield x});d('flatMap',function*(f){for(const x of this)yield* f(x)})})()"""
VER="1.16.0"
print(js(POLY+";(async()=>{window.__e=[];addEventListener('error',e=>__e.push(e.message));const m=await import('https://cdn.jsdelivr.net/npm/@stlite/browser@"+VER+"/build/stlite.js?x=1');const d=document.createElement('div');d.id='zz';d.style.cssText='position:fixed;inset:0;z-index:99;background:#fff';document.body.append(d);try{const c=m.mount({entrypoint:'app.py',files:{'app.py':'import streamlit as st\\nst.title(\"It works\")\\nst.bar_chart([1,2,3])'}},d);return 'mounted '+Object.keys(c)}catch(e){return String(e.stack||e)}})()"))
for i in range(5): time.sleep(11); pic(f"s{i}")
print(js("JSON.stringify(__e)"), js("document.getElementById('zz').innerText"))
