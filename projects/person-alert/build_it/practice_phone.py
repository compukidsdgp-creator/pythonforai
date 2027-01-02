"""The practice phone: a window that shows the messages with their photos. send.py starts it and writes every message into a small file."""
import json
import os
import sys
import time
import tkinter as tk
from pathlib import Path

import cv2
import numpy as np

BOX = Path(sys.argv[1])
W, H, CARD = 480, 900, 410
w = tk.Tk()
w.title("Practice phone")
w.geometry(f"{W}x{H}+{w.winfo_screenwidth() - W - 40}+30")
w.resizable(False, False)
w.configure(bg="#0b1020")
w.attributes("-topmost", True)
F = "Segoe UI" if os.name == "nt" else "Helvetica"
tk.Label(w, text="PRACTICE PHONE", bg="#ffd43b", fg="#13213a", font=(F, 12, "bold"), pady=5).pack(fill="x")
count = tk.Label(w, text="", bg="#0b1020", fg="white", font=(F, 26, "bold"))
count.pack(pady=(10, 4))
desk = tk.Frame(w, bg="#0b1020")
desk.pack(fill="both", expand=True)
cards, state = [], dict(read=0)


def card(when, text, photo):
    c = tk.Frame(desk, bg="#1c2a4d", padx=14, pady=10)
    tk.Label(c, text=f"My door guard   {when}", bg="#1c2a4d", fg="#8fb4ff", font=(F, 11, "bold"), anchor="w").pack(fill="x")
    picture = cv2.imdecode(np.fromfile(photo, np.uint8), 1) if photo else None      # cv2.imread fails when a folder has Hindi letters
    if picture is not None:
        wide = W - 68
        picture = cv2.resize(picture, (wide, round(picture.shape[0] * wide / picture.shape[1])), interpolation=cv2.INTER_AREA)
        c.photo = tk.PhotoImage(data=cv2.imencode(".png", picture)[1].tobytes())
        tk.Label(c, image=c.photo, bg="#1c2a4d", bd=0).pack(pady=(6, 4))
    tk.Label(c, text=text, bg="#1c2a4d", fg="white", font=(F, 17, "bold"), anchor="w", justify="left", wraplength=W - 80).pack(fill="x")
    return c


def look():
    """New messages come from above and push the old ones down."""
    lines = BOX.read_text(encoding="utf-8").splitlines() if BOX.exists() else []
    for line in lines[state["read"]:]:
        c = card(*json.loads(line))
        c.place(x=20, y=-CARD, width=W - 40)
        cards.insert(0, [c, -CARD])
        w.bell()
    if len(lines) > state["read"]:
        state["read"] = len(lines)
        count.config(text=f"{len(lines)} message" + ("s" if len(lines) > 1 else ""), fg="#ff8f8f" if len(lines) > 3 else "white")
        for c, _ in cards[4:]:
            c.destroy()
        del cards[4:]
    y = 8
    for c in cards:
        c[1] += (y - c[1]) * .35
        c[0].place(y=round(c[1]))
        y += c[0].winfo_reqheight() + 12
    w.after(30, look)


look()
if "PHONE_SECONDS" in os.environ:                                            # only for the tests
    w.after(int(float(os.environ["PHONE_SECONDS"]) * 1000), lambda: (print(count["text"]), w.destroy()))
w.mainloop()
