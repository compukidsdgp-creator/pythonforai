from ultralytics import YOLO

from camera import Camera, show

model = YOLO("yolo26s.pt")
camera = Camera("sample.mp4")

while True:
    picture = camera.read()
    result = model(picture, verbose=False)[0]
    if not show(result.plot()):
        break
