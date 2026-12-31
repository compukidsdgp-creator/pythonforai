"""Ready file: a window with the photo on the left and a traffic light with your warning on the right."""
import base64
import io
import math
import struct
import sys
import threading
import tkinter
import wave
from tkinter import font

import cv2

import photo

LIGHT = {"red": "#ff3b30", "yellow": "#ffc400", "green": "#25c26e"}
DARK = {"red": "#4a1a1c", "yellow": "#4a3c12", "green": "#123f2a"}


def _picture(root, wide, high):
    if photo.last is None:
        return None
    h, w = photo.last.shape[:2]
    k = min(wide / w, high / h)
    small = cv2.resize(photo.last, (max(1, int(w * k)), max(1, int(h * k))), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
    return tkinter.PhotoImage(master=root, data=base64.b64encode(cv2.imencode(".png", small)[1].tobytes()))


def _siren():
    """Six short tones as a sound file in the memory."""
    out, rate = io.BytesIO(), 22050
    with wave.open(out, "wb") as w:
        w.setparams((1, 2, rate, 0, "NONE", ""))
        for tone in (988, 698) * 3:
            w.writeframes(b"".join(struct.pack("<h", int(9000 * math.sin(2 * math.pi * tone * i / rate) * min(1, i / 300, (4800 - i) / 300))) for i in range(4800)))
    return out.getvalue()


def _alarm(root):
    if sys.platform != "win32":
        return root.bell()
    import winsound

    def play():
        try:
            winsound.PlaySound(_siren(), winsound.SND_MEMORY)
        except RuntimeError:                           # a computer without a loudspeaker: the red light is enough
            pass
    threading.Thread(target=play, daemon=True).start()


def show(colour, headline, small=""):
    """colour = "red", "yellow" or "green". The program goes on when the window is closed (Enter, Esc or the X)."""
    if colour not in LIGHT:
        sys.exit(f'\n  sign.show knows "red", "yellow" and "green", not "{colour}".\n')
    root = tkinter.Tk()
    root.title("My UPI shield")
    s = min(root.winfo_screenwidth() / 1920, root.winfo_screenheight() / 1080)
    W, H = int(1500 * s), int(860 * s)
    root.geometry(f"{W}x{H}+{(root.winfo_screenwidth() - W) // 2}+{int(70 * s)}")
    root.resizable(False, False)
    root.attributes("-topmost", True)
    c = tkinter.Canvas(root, width=W, height=H, bg="#10151f", highlightthickness=0)
    c.pack()
    c.create_rectangle(0, 0, 600 * s, H, fill="#e9edf3", outline="")
    image = _picture(root, 540 * s, 800 * s)
    if image:
        c.create_image(300 * s, H / 2, image=image)
    c.create_rectangle(690 * s, 60 * s, 1410 * s, 270 * s, fill="#1c2433", outline="#313c52", width=3)
    for n, name in enumerate(LIGHT):
        x, y, r = (820 + 230 * n) * s, 165 * s, 78 * s
        if name == colour:
            c.create_oval(x - r - 12 * s, y - r - 12 * s, x + r + 12 * s, y + r + 12 * s, outline=LIGHT[name], width=5 * s)
        c.create_oval(x - r, y - r, x + r, y + r, fill=LIGHT[name] if name == colour else DARK[name], outline="")

    def words(text, y, size, high, weight, ink):       # large letters that always fit
        while True:
            f = font.Font(root=root, family="Segoe UI", size=-int(size * s), weight=weight)
            t = c.create_text(1050 * s, y * s, text=text, font=f, fill=ink, width=780 * s, justify="center")
            x0, y0, x1, y1 = c.bbox(t)
            if (y1 - y0 <= high * s and all(f.measure(w) <= 780 * s for w in text.split())) or size <= 16:
                return
            c.delete(t)
            size -= 4
    words(str(headline), 460, 104, 330, "bold", LIGHT[colour])
    words(str(small), 715, 44, 170, "normal", "#e8edf6")
    c.create_text(1050 * s, 828 * s, text="Close this window to go on", font=("Segoe UI", -int(20 * s)), fill="#8391aa")
    for k in ("<Return>", "<Escape>"):
        root.bind(k, lambda e: root.destroy())
    root.after(150, root.focus_force)
    if colour == "red":
        root.after(250, lambda: _alarm(root))
    root.mainloop()
