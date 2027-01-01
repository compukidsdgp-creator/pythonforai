"""Is everything ready?   python get_ready.py"""
import sys
from pathlib import Path

print("\n  Getting your morning report ready\n")


def stop(problem, repair):
    print(f"  [ ] {problem}\n      DO THIS: {repair}\n")
    sys.exit(1)


if sys.version_info < (3, 9):
    stop(f"Python {sys.version.split()[0]} is too old.", "install Python 3.12 from python.org.")
print(f"  [x] Python {sys.version.split()[0]}")
try:
    import openpyxl
    import pandas
    import requests
except ImportError as e:
    stop(f"The package {e.name} is missing.", "python -m pip install -r requirements.txt")
print(f"  [x] pandas {pandas.__version__}, openpyxl {openpyxl.__version__}, requests {requests.__version__}")
if not Path("sales.csv").exists():
    stop("sales.csv is not here.", "extract the whole ZIP, and open the folder build_it, not one file.")
print("  [x] sales.csv, 41 sales of an invented shop")
try:
    import tkinter  # noqa: F401
    print("  [x] the practice phone")
except ImportError:
    print("  [ ] The practice phone needs tkinter.\n      DO THIS (Linux): sudo apt install python3-tk")
print("\n  All ready. Now make the empty file my_report.py in this folder.\n")
