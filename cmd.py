js("var s_=document.getElementById('src');s_.value="+json.dumps(STEP["1"])+";s_.dispatchEvent(new Event('input'));1")
for n in "2345":
    t=time.time()
    try: step(n); print(n,"ok",round(time.time()-t))
    except SystemExit as e: print(n,e); break
yt=STEP["5"].replace("My expenses", "Shop sales").replace('st.error("Over your limit!")', "st.balloons()").replace("My limit", "My goal")
step("8",yt); run("8"); add(700,"Samosa",700); add(900,"Chai",1600); time.sleep(1); pic("party"); time.sleep(1); pic("party2")
