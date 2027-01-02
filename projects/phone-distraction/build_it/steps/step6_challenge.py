import time

from ultralytics import YOLO

from camera import Camera, show
from send import send

model = YOLO("yolo26s.pt")
camera = Camera("sample.mp4")
start, last, told = None, 0, False
pickups = 0

while True:
    picture = camera.read()
    result = model(picture, classes=[0, 67], verbose=False)[0]
    names = [model.names[int(n)] for n in result.boxes.cls]
    phone = "cell phone" in names
    now = time.time()
    if phone:
        pickups += start is None
        start, last = start or now, now
    elif now - last > 2:
        start, told = None, False
    seconds = now - start if start else 0
    if seconds > 5 and not told:
        send("Put me down! Back to study.")
        told = True
    if not show(result.plot(), f"{seconds:.0f} seconds"):
        break

print(f"Pickups: {pickups}")
