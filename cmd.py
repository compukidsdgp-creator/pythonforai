def line(t):
    sh("input text '"+t.replace(" ","%s").replace("(","\\(").replace(")","\\)").replace('"','\\"')+"'"); time.sleep(.6)
tap(500,700); time.sleep(3); pic("kb")
for i,t in enumerate(['import streamlit as st','','n = st.number_input("Amount", 0)','if st.button("Add"):','st.write("You typed", n)']):
    if i: sh("input keyevent 66"); time.sleep(.6)
    if t: line(t)
time.sleep(1); pic("typed"); press("▶ Run"); 
for i in range(5): time.sleep(9); pic(f"r{i}")
