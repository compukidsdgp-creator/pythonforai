import http.server, threading, functools, os
W="/home/runner/work/pythonforai/pythonforai/website"; print(os.path.exists(W+"/python-app-pad.html"))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
threading.Thread(target=http.server.ThreadingHTTPServer(("",8000),functools.partial(Q,directory=W)).serve_forever,daemon=True).start()
adb("reverse","tcp:8000","tcp:8000")
sh('am start -a android.intent.action.VIEW -d "http://localhost:8000/python-app-pad.html" com.android.chrome'); time.sleep(12)
press("Use without an account",must=False); time.sleep(3); press("No thanks",must=False); time.sleep(6)
pic("a"); names()
