subprocess.run(["git","fetch","-q","--depth","1",R,"main"],cwd=W); open(W+"/python-app-pad.html","w").write(subprocess.run(["git","show","FETCH_HEAD:website/python-app-pad.html"],cwd=W,capture_output=True,text=True).stdout)
C='''import streamlit as st

st.title("My expenses")
items = []
n = st.number_input("Amount", 0)
if st.button("Add"):
    items.append(n)
st.metric("Total", sum(items))
st.bar_chart(items)
'''
import base64
js("localStorage.setItem('app-pad',"+json.dumps(C)+");setTimeout(()=>location.reload(),300)"); time.sleep(7); pic("code")
press("▶ Run")
for i in range(12):
    time.sleep(8); r=js("document.documentElement.dataset.ready||''")
    if r: break
print("ready ms",r); time.sleep(3); pic("run")
press("▶ Run")
js("delete document.documentElement.dataset.ready")
for i in range(20):
    time.sleep(3); r=js("document.documentElement.dataset.ready||''")
    if r: break
print("second ms",r); time.sleep(3); pic("run2"); names()
