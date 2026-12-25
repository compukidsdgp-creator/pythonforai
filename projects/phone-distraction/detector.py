"""Look at one webcam frame with YOLO: is a person there, and is a phone in front of them?"""
from ultralytics import YOLO

PERSON, PHONE = 0, 67               # class numbers in the COCO dataset
model = YOLO("yolo26s.pt")          # "s" = small: finds more phones than "n" (nano); downloads once


def phone_in_use(people, phones):
    """True if the centre of any phone box is inside any person box."""
    for x1, y1, x2, y2 in phones:
        cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
        if any(a <= cx <= c and b <= cy <= d for a, b, c, d in people):
            return True
    return False


def look(frame, conf=0.35):
    """Return the frame with boxes drawn, and whether a phone is in use."""
    result = model(frame, classes=[PERSON, PHONE], conf=conf, verbose=False)[0]
    people, phones = [], []
    for box, cls in zip(result.boxes.xyxy.tolist(), result.boxes.cls.tolist()):
        (people if int(cls) == PERSON else phones).append(box)
    return result.plot(), phone_in_use(people, phones)
