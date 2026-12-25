"""Find people in a camera frame with YOLO and decide when to alert."""
import time

import cv2
from ultralytics import YOLO

model = YOLO("yolo26n.pt")          # small, fast model; downloads once (about 5 MB)


def find_people(frame, conf=0.5):
    """Return the frame with boxes drawn, and how many people were found."""
    result = model(frame, classes=[0], conf=conf, verbose=False)[0]   # class 0 = person
    return result.plot(), len(result.boxes)


class Cooldown:
    """Allow one alert, then stay quiet for `seconds`."""

    def __init__(self, seconds=60):
        self.seconds, self.last = seconds, 0.0

    def ready(self):
        now = time.time()
        if now - self.last >= self.seconds:
            self.last = now
            return True
        return False


def to_jpg(frame):
    ok, buf = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 85])
    return buf.tobytes()
