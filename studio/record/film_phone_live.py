"""Try things step by step on the Android system: runs the file cmd.py of the branch tmp-cmd each time it changes, and sends pictures and output to tmp-net. Only for building a lesson."""
import contextlib, io, os, shutil, subprocess, time, traceback
import phone
from phone import *
R = f"https://x-access-token:{os.environ['TOKEN']}@github.com/{os.environ['GITHUB_REPOSITORY']}"
g = lambda *a: subprocess.run(["git", *a], capture_output=True, text=True)
g("init", "-q", "/tmp/cmd"); old, end, NS = "", time.time() + 50 * 60, dict(vars(phone), time=time)
while time.time() < end:
    h = g("ls-remote", R, "refs/heads/tmp-cmd").stdout[:40]
    if h == old: time.sleep(3); continue
    old = h; g("-C", "/tmp/cmd", "fetch", "-q", R, "tmp-cmd"); code = g("-C", "/tmp/cmd", "show", "FETCH_HEAD:cmd.py").stdout
    if "STOP" in code[:10]: break
    shutil.rmtree(PICS); PICS.mkdir(); o = io.StringIO()
    with contextlib.redirect_stdout(o):
        try: exec(code, NS)
        except BaseException: traceback.print_exc(file=o)
    (PICS / "out.txt").write_text(o.getvalue().replace(os.environ["TOKEN"], "***")); (PICS / "id.txt").write_text(h)
    for c in (["init", "-q", "-b", "pics"], ["config", "user.name", "bot"], ["config", "user.email", "bot@example.com"], ["add", "."], ["commit", "-q", "-m", "test pictures [skip ci]"], ["push", "-q", "-f", R, "HEAD:refs/heads/tmp-net"]): g("-C", str(PICS), *c)
shutil.rmtree(PICS / ".git", ignore_errors=True)
