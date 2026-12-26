"""reels.py get <id> <file> | save <id> <folder> | built <id>   Used by reels.yml."""
import sys
from pathlib import Path
import apis, post
ROOT = post.ROOT; sys.path.insert(0, str(ROOT / "tools/drive")); import drive


def built(led, vid, ns):
    """New cuts always need a new approval. Reels that already went out keep their cut."""
    if any(p["id"] == vid and p["kind"] == "reel" for p in led["posts"]): raise SystemExit("Some of these reels are already out, so they stay as they are.")
    led["reels_built"][vid] = ns; led.setdefault("reels_approved", {}).pop(vid, None)


if __name__ == "__main__":
    what, vid = sys.argv[1:3]
    if what == "get":
        built(post.load()[1], vid, [])                       # stops here if a reel is already out
        tok, ids = apis.drive_files(); apis.drive_get(tok, ids[f"{vid}.mp4"], sys.argv[3])
    if what == "save":
        fs = sorted(Path(sys.argv[3]).glob(f"{vid}_reel*.mp4")); tok = drive.token(); store = post.Store()
        store.change(lambda led: built(led, vid, []), f"Reels: new cut of {vid}")      # old approval off first, then the files
        for f in fs: drive.upload(f, f.name, tok)
        store.change(lambda led: built(led, vid, list(range(1, len(fs) + 1))), f"Reels ready: {vid}"); print(len(fs), "reels saved to Drive")
