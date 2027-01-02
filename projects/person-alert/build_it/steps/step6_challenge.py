import time

from ultralytics import YOLO

from camera import Camera, show
from send import send

model = YOLO("yolo26s.pt")
camera = Camera("door.mp4")
last = 0
seen = 0

while True:
    picture = camera.read()
    result = model(picture, classes=[0], conf=0.5, verbose=False)[0]
    people = len(result.boxes)
    if people:
        seen = seen + 1
    else:
        seen = 0
    now = time.time()
    hour = time.localtime().tm_hour
    night = hour >= 22 or hour < 6
    if night and seen > 10 and now - last > 20:
        name = time.strftime("photos/%H-%M-%S.jpg")
        result.save(name)
        send(f"{people} at the door", name)
        last = now
    if not show(result.plot(), f"{people} at the door"):
        break
