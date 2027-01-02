"""The camera, and the window that shows its picture. A ready file, written by Claude (prompts.txt).
  camera = Camera("door.mp4")                        a sample video in the place of a camera: one free photo, and the camera turns slowly
  camera = Camera(0)                                 your webcam. 1 is a second camera
  camera = Camera("http://192.168.1.7:8080/video")   an old phone with the app IP Webcam, in the same Wi-Fi
It gives at most 10 pictures a second. That is enough for a door, and the computer stays cool."""
import sys
import threading
import time
from pathlib import Path

import cv2
import numpy as np

if hasattr(cv2, "setLogLevel"):
    cv2.setLogLevel(0)                                                       # our own message is easier to read

HERE, NAME = Path(__file__).resolve().parent, "My door guard"
WIDE = 1280
HELP = {"web": "The camera does not open. Close Zoom, Teams and other programs that use it. Windows: Settings, Privacy and security, Camera, on. No camera? Camera(\"door.mp4\")",
        "phone": "The phone does not answer. Is IP Webcam started, are phone and computer in the same Wi-Fi, and does the address end with /video? Name and password right?"}


class Camera:
    def __init__(self, source=0):
        self.kind = "web" if isinstance(source, int) else "phone" if "://" in source else "file"
        if self.kind == "file":
            path = HERE / source if (HERE / source).exists() else Path(source)
            if not path.exists():
                raise SystemExit(f"{source} is not here. Open the folder build_it in VS Code, not one file.")
            source = str(path)
        self.video = cv2.VideoCapture(source, cv2.CAP_DSHOW) if sys.platform == "win32" and self.kind == "web" else cv2.VideoCapture(source)
        if not self.video.isOpened():
            raise SystemExit(HELP.get(self.kind, "door.mp4 does not open. Extract the whole ZIP again."))
        self.begin, self.at, self.before, self.newest = None, 0, 0, None
        if self.kind == "phone":                                             # the phone sends faster than we look: always keep the newest picture
            threading.Thread(target=self.listen, daemon=True).start()

    def listen(self):
        while True:
            ok, self.newest = self.video.read()
            if not ok:
                return

    def read(self):
        """The newest picture."""
        time.sleep(max(0, self.before + .1 - time.time()))
        self.before = time.time()
        if self.kind == "file":                                              # a video runs by the clock, as a camera does
            self.begin = self.begin or time.time()
            want = int((time.time() - self.begin) * self.video.get(cv2.CAP_PROP_FPS)) % int(self.video.get(cv2.CAP_PROP_FRAME_COUNT))
            if want < self.at:                                               # from the start again
                self.video.set(cv2.CAP_PROP_POS_FRAMES, 0)
                self.at = 0
            while self.at < want:
                self.video.grab()
                self.at += 1
            self.at += 1
        for _ in range(1 if self.kind == "file" else 50):                    # a camera may need some seconds to wake up
            picture = self.newest if self.kind == "phone" else self.video.read()[1]
            if picture is not None:
                return picture
            time.sleep(.1)
        raise SystemExit("No picture comes from the camera any more. " + HELP.get(self.kind, ""))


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
    print("" if found else 'No camera was found. Use Camera("door.mp4")')
