"""Publishes the changed files in website/ to pythonforai.in, or puts everything back.

    python3 tools/site/publish.py check        show what would change; uploads nothing
    python3 tools/site/publish.py publish      upload, verify, and restore the old files if anything fails
Only files listed in website/known.json can be touched, and only while the live file is a version we know,
so an edit the owner made on GoDaddy is never overwritten. Nothing is ever deleted."""
import ftplib, hashlib, importlib.util, io, json, sys, time, urllib.error, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("pfa_site", HERE / "site.py"); site = importlib.util.module_from_spec(spec); spec.loader.exec_module(site)
WEB = HERE.parents[1] / "website"
sha = lambda b: hashlib.sha256(b).hexdigest()


def get(f, name):
    b = io.BytesIO(); f.retrbinary("RETR " + name, b.write); return b.getvalue()


def folder(f, name):
    """Make the folder a new file goes into, one level at a time. An existing folder is fine."""
    parts = name.split("/")[:-1]
    for i in range(len(parts)):
        try: f.mkd("/".join(parts[:i + 1]))
        except ftplib.error_perm: pass


def put(f, name, data):
    f.storbinary("STOR " + name, io.BytesIO(data))
    if get(f, name) != data:
        raise site.SiteError(f"{name} did not arrive correctly")


def order(name):
    """Styles, scripts and pictures first, then new posts, then the pages and lists that link to them."""
    return (2 if name.endswith((".json", ".xml")) or (name.endswith(".html") and not name.startswith(("blog/", "learn/")) and name != "tutorials.html") else 1 if name.endswith(".html") else 0), name


def plan(f, web, known):
    """[(name, live bytes, new bytes)], styles and scripts before pages. Stops if a live file is unknown."""
    todo, unknown = [], []
    for name in sorted(known, key=order):
        new = (web / name).read_bytes()
        try: live = get(f, name)
        except ftplib.error_perm: live = None        # a new file, not on the website yet
        if live == new: continue
        if live is not None and sha(live) not in known[name]: unknown.append(name)
        todo.append((name, live, new))
    if unknown:
        raise site.SiteError("these files were changed on GoDaddy since the last copy, so nothing was uploaded: " + ", ".join(unknown))
    return todo


def opens(name, new, fetch=None):
    """Can a visitor open the page, and is it the new one?"""
    fetch = fetch or (lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=40).read())
    mark = new[-400:].decode("utf-8", "ignore").split("</body>")[0].strip()[-60:], b"?v=20" in new
    for i in range(6):                                  # about 2 minutes, because GoDaddy sometimes turns GitHub away for a moment
        try:
            body = fetch(f"https://pythonforai.in/{name}?check={int(time.time())}").decode("utf-8", "ignore")
            if mark[0] in body and (not mark[1] or "?v=20" in body): return True
            why = f"an older or different page, {len(body)} characters"
        except urllib.error.HTTPError as e: why = f"answer {e.code}"
        except Exception as e: why = type(e).__name__
        print(f"checking {name}, try {i + 1}: {why}", flush=True)
        if i < 5: time.sleep(0 if fetch.__name__ == "fake" else 6 * (i + 1))
    return False


def publish(f, todo, reconnect, check=opens):
    done = []
    try:
        for name, live, new in todo:
            if live is None: folder(f, name)
            done.append((name, live)); put(f, name, new)
        for name, _, new in todo:
            if name.endswith(".html") and not check(name, new): raise site.SiteError(f"{name} did not open correctly for visitors")
    except Exception as e:
        f = reconnect()
        for name, live in reversed(done):
            if live is not None: put(f, name, live)      # a new file is left there unused, because nothing is ever deleted
        raise site.SiteError(f"{e if isinstance(e, site.SiteError) else type(e).__name__}. The old files were put back") from None


def main(argv):
    if argv not in (["check"], ["publish"]): raise site.SiteError("usage: publish.py check | publish")
    known = json.loads((WEB / "known.json").read_text())
    for i in range(4):                                  # GoDaddy sometimes turns GitHub away or cuts the line; nothing has been uploaded at this point
        try: f = site.connect(); todo = plan(f, WEB, known); break
        except (site.SiteError, OSError, EOFError, ftplib.Error) as e:
            if i == 3 or "changed on GoDaddy" in str(e) or "refused: check" in str(e): raise e if isinstance(e, site.SiteError) else site.SiteError(f"the connection broke ({type(e).__name__})")
            print(f"no connection, try {i + 1}: {e}", flush=True); time.sleep(45)
    for n, a, b in todo: print(f"{'will change' if argv == ['check'] else 'changing'}: {n} ({len(a) if a is not None else 'new'} to {len(b)} bytes)")
    if argv == ["publish"] and todo: publish(f, todo, site.connect); print(f"Published {len(todo)} files; every page opens")
    elif not todo: print("The website already matches")


if __name__ == "__main__":
    try: main(sys.argv[1:])
    except site.SiteError as e: sys.exit(f"Website publish: {e}")
