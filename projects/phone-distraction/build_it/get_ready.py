"""Is everything ready?   python get_ready.py"""
import sys
from pathlib import Path

print("\n  Getting your focus coach ready\n")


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
if not Path("sample.mp4").exists():
    stop("sample.mp4 is not here.", "extract the whole ZIP, and open the folder build_it, not one file.")
try:
    model = ultralytics.YOLO("yolo26s.pt")                                     # 20 MB, only the first time
    _, picture = cv2.VideoCapture("sample.mp4").read()
    names = [model.names[int(n)] for n in model(picture, verbose=False)[0].boxes.cls]
except Exception as e:
    stop(f"The model did not come: {type(e).__name__}", "check the internet, and start this file again.")
print("  [x] the model yolo26s.pt is here. In the sample picture it sees: " + ", ".join(dict.fromkeys(names)) + "  (right or wrong? The video tells you)")
try:
    import tkinter  # noqa: F401
    print("  [x] the practice phone")
except ImportError:
    print("  [ ] The practice phone needs tkinter.\n      DO THIS (Linux): sudo apt install python3-tk. Mac with Homebrew: brew install python-tk")
print("\n  All ready. Now make the empty file my_focus.py in this folder.\n")
