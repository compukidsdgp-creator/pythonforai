import time

from ultralytics import YOLO

from camera import Camera, show

model = YOLO("yolo26s.pt")
camera = Camera("sample.mp4")
start, last = None, 0

while True:
    picture = camera.read()
    result = model(picture, classes=[0, 67], verbose=False)[0]
    names = [model.names[int(n)] for n in result.boxes.cls]
    phone = "cell phone" in names
    now = time.time()
    if phone:
        start, last = start or now, now
    elif now - last > 2:
        start = None
    seconds = now - start if start else 0
    if not show(result.plot(), f"{seconds:.0f} seconds"):
        break
