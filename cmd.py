import importlib, sys
top=subprocess.run(["git","rev-parse","--show-toplevel"],capture_output=True,text=True).stdout.strip()
U=f"https://x-access-token:{os.environ['TOKEN']}@github.com/{os.environ['GITHUB_REPOSITORY']}" if "os" in globals() else None
import os
U=f"https://x-access-token:{os.environ['TOKEN']}@github.com/{os.environ['GITHUB_REPOSITORY']}"
def reload():
    subprocess.run(["git","-C",top,"fetch","-q",U,"main"]); subprocess.run(["git","-C",top,"reset","-q","--hard","FETCH_HEAD"])
    sys.path.insert(0, top+"/studio/record"); import phone; importlib.reload(phone); import film_phone_app; return importlib.reload(film_phone_app)
F=reload()
adb("uninstall","com.foxdebug.acode")
F.before()
