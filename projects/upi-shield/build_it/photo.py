"""Ready file: opens a photo and reads the QR code in it. Nothing is paid and nothing is sent anywhere."""
import sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
last = None                                            # the photo that was read last: sign.py shows it


def read(file):
    """The text inside the QR code. Without a code it says so."""
    global last
    path = Path(file)
    path = path if path.exists() else HERE / file
    if not path.exists():
        sys.exit(f"\n  I cannot find the photo {file}. Is it in the folder photos?\n")
    last = cv2.imdecode(np.frombuffer(path.read_bytes(), np.uint8), cv2.IMREAD_COLOR)
    if last is None:
        sys.exit(f"\n  {path.name} is not a photo that I can open. Use a .jpg or .png file.\n")
    reader, long_side = cv2.QRCodeDetectorAruco(), max(last.shape[:2])
    for want in (1000, 1600, 700, 2400, 450):          # small and large photos need another size
        size = want / long_side
        view = cv2.resize(last, None, fx=size, fy=size, interpolation=cv2.INTER_AREA if size < 1 else cv2.INTER_CUBIC)
        for picture in (view, cv2.cvtColor(view, cv2.COLOR_BGR2GRAY)):
            text = reader.detectAndDecode(picture)[0]
            if text:
                return text
    return "No QR code found. Take a straight, sharp photo."


def choose():
    """Opens a window where you choose a photo. Cancel ends the program."""
    import tkinter
    from tkinter import filedialog
    root = tkinter.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    file = filedialog.askopenfilename(parent=root, title="Choose a photo of a QR code", initialdir=HERE / "photos", filetypes=[("Photos", "*.png *.jpg *.jpeg *.webp *.bmp"), ("All files", "*.*")])
    root.destroy()
    if not file:
        sys.exit("  Stopped.")
    return file
