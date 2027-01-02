from ultralytics import YOLO

from camera import Camera, show

model = YOLO("yolo26s.pt")
camera = Camera("sample.mp4")

while True:
    picture = camera.read()
    result = model(picture, classes=[0, 67], verbose=False)[0]
    names = [model.names[int(n)] for n in result.boxes.cls]
    phone = "cell phone" in names
    if not show(result.plot(), "PHONE!" if phone else "No phone"):
        break
