"""The camera, and the window that shows its picture. A ready file, written by Claude (prompts.txt).
  camera = Camera(0)               your webcam. 1 is a second camera
  camera = Camera("sample.mp4")    a sample video in the place of a camera: one free photo, and the picture moves like a camera in a hand
  python camera.py                 which cameras does this computer have?"""
import sys
import time
from pathlib import Path

import cv2
import numpy as np

if hasattr(cv2, "setLogLevel"):
    cv2.setLogLevel(0)                                                       # our own message is easier to read

HERE, NAME = Path(__file__).resolve().parent, "My focus coach"
WIDE = 1280


class Camera:
    def __init__(self, source=0):
        self.file = isinstance(source, str)
        if self.file and not (HERE / source).exists() and not Path(source).exists():
            raise SystemExit(f"{source} is not here. Open the folder build_it in VS Code, not one file.")
        where = str(HERE / source if (HERE / source).exists() else source) if self.file else source
        self.video = cv2.VideoCapture(where, cv2.CAP_DSHOW) if sys.platform == "win32" and not self.file else cv2.VideoCapture(where)
        if not self.video.isOpened():
            raise SystemExit("The camera does not open. Close Zoom, Teams and other programs that use it. Windows: Settings, Privacy and security, Camera, on. No camera? Camera(\"sample.mp4\")")
        self.begin, self.at = None, 0

    def read(self):
        """The newest picture."""
        if self.file:                                                        # a video runs by the clock, as a camera does
            self.begin = self.begin or time.time()
            want = int((time.time() - self.begin) * self.video.get(cv2.CAP_PROP_FPS)) % int(self.video.get(cv2.CAP_PROP_FRAME_COUNT))
            if want < self.at:                                               # from the start again
                self.video.set(cv2.CAP_PROP_POS_FRAMES, 0)
                self.at = 0
            while self.at < want:
                self.video.grab()
                self.at += 1
            self.at += 1
        ok, picture = self.video.read()
        for _ in range(0 if self.file else 20):                              # some cameras need two seconds to wake up
            if ok:
                break
            time.sleep(.1)
            ok, picture = self.video.read()
        if not ok:
            raise SystemExit("No picture comes from the camera. Is another program using it?")
        return picture if self.file else cv2.flip(picture, 1)                # your own camera is a mirror


def show(picture, text=""):
    """The picture in a window, the text in large letters. False when you close the window or press Q."""
    picture = cv2.resize(picture, (WIDE, round(picture.shape[0] * WIDE / picture.shape[1])))
    if text:
        bar = np.full((110, WIDE, 3), (61, 33, 19), np.uint8)
        cv2.putText(bar, str(text), (34, 78), cv2.FONT_HERSHEY_DUPLEX, 2, (59, 212, 255), 3, cv2.LINE_AA)
        picture = np.vstack([bar, picture])
    if not getattr(show, "open", False):
        cv2.namedWindow(NAME)
        cv2.moveWindow(NAME, 40, 40)
        show.open = True
    elif cv2.getWindowProperty(NAME, cv2.WND_PROP_VISIBLE) < 1:              # the cross of the window was pressed
        return False
    cv2.imshow(NAME, picture)
    return cv2.waitKey(1) & 0xFF not in (27, ord("q"), ord("Q"))


if __name__ == "__main__":
    found = []
    for n in range(3):
        v = cv2.VideoCapture(n, cv2.CAP_DSHOW) if sys.platform == "win32" else cv2.VideoCapture(n)
        ok, p = v.read()
        if ok:
            found.append(n)
            print(f"Camera({n})  works, {p.shape[1]} x {p.shape[0]}")
        v.release()
    print("" if found else 'No camera was found. Use Camera("sample.mp4")')
