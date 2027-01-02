"""Is everything ready?   python get_ready.py"""
import sys
from pathlib import Path

print("\n  Getting your door guard ready\n")


def stop(problem, repair):
    print(f"  [ ] {problem}\n      DO THIS: {repair}\n")
    sys.exit(1)


if sys.version_info < (3, 9):
    stop(f"Python {sys.version.split()[0]} is too old.", "install Python 3.12 from python.org.")
print(f"  [x] Python {sys.version.split()[0]}")
try:
    import cv2
    import requests  # noqa: F401
    import ultralytics
except OSError as e:                                                             # a Windows file of PyTorch is missing
    stop(f"PyTorch does not start: {str(e)[:120]}", "Windows: install the Microsoft Visual C++ Redistributable (x64) from aka.ms/vs/17/release/vc_redist.x64.exe, then start this file again.")
except ImportError as e:
    stop(f"The package {e.name} is missing.", "python -m pip install -r requirements.txt")
ultralytics.settings.update({"sync": False})                                   # the package counts its users. Off: nothing is sent
print(f"  [x] ultralytics {ultralytics.__version__}, OpenCV {cv2.__version__}")
if not Path("door.mp4").exists():
    stop("door.mp4 is not here.", "extract the whole ZIP, and open the folder build_it, not one file.")
try:
    model = ultralytics.YOLO("yolo26s.pt")                                     # 20 MB, only the first time
    video = cv2.VideoCapture("door.mp4")
    video.set(cv2.CAP_PROP_POS_MSEC, 15000)
    people = len(model(video.read()[1], classes=[0], conf=0.5, verbose=False)[0].boxes)
except Exception as e:
    stop(f"The model did not come: {type(e).__name__}", "check the internet, and start this file again.")
print(f"  [x] the model yolo26s.pt is here. In the sample video it finds {people} person")
try:
    import tkinter  # noqa: F401
    print("  [x] the practice phone")
except ImportError:
    print("  [ ] The practice phone needs tkinter.\n      DO THIS (Linux): sudo apt install python3-tk. Mac with Homebrew: brew install python-tk")
print("\n  All ready. Now make the empty file my_guard.py in this folder.\n")
