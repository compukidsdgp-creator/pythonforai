import importlib, sys, os
top=subprocess.run(["git","rev-parse","--show-toplevel"],capture_output=True,text=True).stdout.strip()
U=f"https://x-access-token:{os.environ['TOKEN']}@github.com/{os.environ['GITHUB_REPOSITORY']}"
def reload():
    subprocess.run(["git","-C",top,"fetch","-q",U,"main"]); subprocess.run(["git","-C",top,"reset","-q","--hard","FETCH_HEAD"])
    sys.path.insert(0, top+"/studio/record"); import phone; importlib.reload(phone); import film_phone_app; return importlib.reload(film_phone_app)
F=reload()
def t(x,y,w=1.5):
    tap((x%342-6)*3.273,(y-6)*3.273); time.sleep(w)
F.before(); F.ready(); F.tap(500,900,1.5)
F.typ('<script>\nlet items = [];\nfunction add() {}\n')
F.typ('list.innerHTML = ""',.8); time.sleep(1.5); pic("pop"); F.typ(';'); time.sleep(1); pic("semi"); F.typ('\nite',.8); time.sleep(1.5); pic("ite"); F.typ('\n'); time.sleep(1); pic("enter")
