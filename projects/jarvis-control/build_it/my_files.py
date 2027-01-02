"""Your files, ready to use:  for file in my_files.all_files(): ...
Gives your documents, pictures, songs and videos, the newest first. It never gives programs, so Jarvis cannot start one by accident.
Read it later, you do not need to change it."""
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KINDS = {".pdf", ".txt", ".docx", ".xlsx", ".pptx", ".csv", ".jpg", ".jpeg", ".png", ".mp3", ".wav", ".m4a", ".mp4"}
NAMES = {"Desktop": "Desktop", "Documents": "Personal", "Downloads": "{374DE290-123F-4565-9164-39C4925E467B}", "Music": "My Music"}


def place(name):
    """Where is this folder really? On many Windows computers it is inside OneDrive, so we ask Windows."""
    if sys.platform == "win32":
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders") as k:
                return Path(os.path.expandvars(winreg.QueryValueEx(k, NAMES[name])[0]))
        except OSError:
            pass
    return Path.home() / name


FOLDERS = [HERE / "practice"] + [place(n) for n in NAMES]      # add a folder of your own:  FOLDERS.append(Path("D:/School"))


def all_files():
    found = []
    for top in FOLDERS:
        for here, folders, files in os.walk(top):              # also the folders inside; what cannot be read is left out
            folders[:] = [f for f in folders if not f.startswith((".", "$")) and f not in ("node_modules", "__pycache__")]
            found += [Path(here) / f for f in files if Path(f).suffix.lower() in KINDS and not f.startswith((".", "~$"))]
    when = {}
    for f in found:
        try:
            when[f] = f.stat().st_mtime
        except OSError:                                        # gone in this moment
            pass
    return sorted(when, key=when.get, reverse=True)


if __name__ == "__main__":
    for f in all_files()[:20]:
        print(f.name)
