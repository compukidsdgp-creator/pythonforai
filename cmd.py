tap(170,600); time.sleep(2); pic("a")
sh("input keyevent 113 29"); 
sh("input keycombination 113 29"); time.sleep(1); sh("input keyevent 67"); time.sleep(2); pic("b")
sh("input text 'import%sstreamlit%sas%sst'"); sh("input keyevent 66"); time.sleep(1); pic("c")
sh("input text 'n%s=%sst.number_input(\"Amount\")'"); sh("input keyevent 66"); time.sleep(1)
sh("input text 'if%sst.button(\"Add\"):'"); sh("input keyevent 66"); time.sleep(1); sh("input text 'st.write(n)'"); time.sleep(2); pic("d")
