"""Is everything ready?   python get_ready.py"""
import sys
from pathlib import Path

print("\n  Getting your dashboard ready\n")


def stop(problem, repair):
    print(f"  [ ] {problem}\n      DO THIS: {repair}\n")
    sys.exit(1)


if sys.version_info < (3, 9):
    stop(f"Python {sys.version.split()[0]} is too old.", "install Python 3.12 from python.org.")
print(f"  [x] Python {sys.version.split()[0]}")
try:
    import openpyxl
except ImportError:
    stop("The package openpyxl is missing.", "python -m pip install -r requirements.txt")
print(f"  [x] openpyxl {openpyxl.__version__}, it writes Excel files")
if not Path("data/sales.csv").exists():
    stop("data/sales.csv is not here.", "extract the whole ZIP, and open the folder build_it, not one file.")
print("  [x] data/sales.csv, 144 sales of an invented shop")
print("\n  All ready. Now make the empty file my_dashboard.py in this folder.\n")
