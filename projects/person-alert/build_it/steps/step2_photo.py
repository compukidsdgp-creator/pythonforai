import time

from ultralytics import YOLO

from camera import Camera, show

model = YOLO("yolo26s.pt")
camera = Camera("door.mp4")

while True:
    picture = camera.read()
    result = model(picture, classes=[0], conf=0.5, verbose=False)[0]
    people = len(result.boxes)
    if people:
        name = time.strftime("photos/%H-%M-%S.jpg")
        result.save(name)
    if not show(result.plot(), f"{people} at the door"):
        break
