"""Is everything ready?   python get_ready.py"""
import sys
from pathlib import Path

print("\n  Getting the lookup lesson ready\n")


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
print(f"  [x] openpyxl {openpyxl.__version__}, it reads Excel files")
if not Path("shop.xlsx").exists() or not Path("office").exists():
    stop("shop.xlsx or the folder office is not here.", "extract the whole ZIP, and open the folder build_it, not one file.")
print("  [x] shop.xlsx, and four office files of an invented shop")
print("\n  All ready. Open shop.xlsx: the three price columns are empty, you fill them.\n")
