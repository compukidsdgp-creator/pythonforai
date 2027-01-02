import time

from ultralytics import YOLO

from camera import Camera, show
from send import send

model = YOLO("yolo26s.pt")
camera = Camera("door.mp4")
last = 0

while True:
    picture = camera.read()
    result = model(picture, classes=[0], conf=0.5, verbose=False)[0]
    people = len(result.boxes)
    now = time.time()
    if people and now - last > 20:
        name = time.strftime("photos/%H-%M-%S.jpg")
        result.save(name)
        send(f"{people} at the door", name)
        last = now
    if not show(result.plot(), f"{people} at the door"):
        break
