"""Is everything ready?   python get_ready.py"""
import sys


def stop(problem, repair):
    print(f"\n  [ ] {problem}\n      DO THIS: {repair}\n")
    sys.exit(1)


print("\n  Getting your customer diary ready\n")
if sys.version_info < (3, 10):
    stop(f"Python {sys.version.split()[0]} is too old.", "install Python 3.12 from python.org.")
print(f"  [x] Python {sys.version.split()[0]}")
try:
    import streamlit
except ImportError:
    stop("The package streamlit is missing.", "python -m pip install -r requirements.txt")
print(f"  [x] streamlit {streamlit.__version__}")
import sqlite3  # noqa: E402

print(f"  [x] The database SQLite {sqlite3.sqlite_version}: it is a part of Python")
try:
    import tkinter  # noqa: F401
    print("  [x] The practice phone")
except ImportError:
    print("  [ ] The practice phone needs tkinter.\n      DO THIS (Linux): sudo apt install python3-tk")
print("\n  All ready. Now make the empty file my_diary.py in this folder.\n")
