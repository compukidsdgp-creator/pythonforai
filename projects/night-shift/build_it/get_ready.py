"""Is everything ready?   python get_ready.py"""
import sys
from pathlib import Path

print("\n  Getting your night watch ready\n")


def stop(problem, repair):
    print(f"  [ ] {problem}\n      DO THIS: {repair}\n")
    sys.exit(1)


if sys.version_info < (3, 9):
    stop(f"Python {sys.version.split()[0]} is too old.", "install Python 3.12 from python.org.")
print(f"  [x] Python {sys.version.split()[0]}")
try:
    import requests
except ImportError:
    stop("The package requests is missing.", "python -m pip install -r requirements.txt")
print(f"  [x] requests {requests.__version__}")
if not Path("sites.csv").exists():
    stop("sites.csv is not here.", "extract the whole ZIP, and open the folder build_it, not one file.")
print("  [x] the list of websites")
try:
    import tkinter  # noqa: F401
    print("  [x] the practice internet and the practice phone")
except ImportError:
    print("  [ ] The practice internet needs tkinter.\n      DO THIS (Linux): sudo apt install python3-tk")
print("\n  All ready. Now make the empty file my_watch.py in this folder.\n")
