"""Is everything ready?   python get_ready.py"""
import sys


def stop(problem, repair):
    print(f"\n  [ ] {problem}\n      DO THIS: {repair}\n")
    sys.exit(1)


print("\n  Getting your UPI shield ready\n")
if sys.version_info < (3, 9):
    stop(f"Python {sys.version.split()[0]} is too old.", "install Python 3.12 from python.org.")
print(f"  [x] Python {sys.version.split()[0]}")
try:
    import tkinter  # noqa: F401
except ImportError:
    stop("tkinter is missing. It opens the windows.", "Windows and Mac: install Python from python.org. Linux: sudo apt install python3-tk")
print("  [x] Windows can be opened")
try:
    import cv2  # noqa: F401
except ImportError:
    stop("OpenCV is missing. It reads the photos.", "python -m pip install -r requirements.txt")
print("  [x] OpenCV can read photos")
import photo  # noqa: E402

if not photo.read("photos/refund.png").startswith("upi://"):
    stop("The practice photo could not be read.", "unzip the project again and keep the folder photos.")
print("  [x] The practice photos can be read")
print("\n  All ready. Now make the empty file my_shield.py in this folder.\n")
