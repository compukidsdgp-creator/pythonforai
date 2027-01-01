"""The practice phone: a window that shows what arrives. It opens the file when you click on it."""
import os
import subprocess
import sys
import time
import tkinter as tk
from pathlib import Path

file, text = Path(sys.argv[1]), sys.argv[2]
w = tk.Tk()
w.title("Practice phone")
W, H = 460, 820
w.geometry(f"{W}x{H}+{w.winfo_screenwidth() - W - 60}+60")
w.resizable(False, False)
w.configure(bg="#0b1020")
w.attributes("-topmost", True)
F = "Segoe UI" if os.name == "nt" else "Helvetica"
tk.Label(w, text="PRACTICE PHONE", bg="#ffd43b", fg="#13213a", font=(F, 12, "bold"), pady=5).pack(fill="x")
tk.Label(w, text=time.strftime("%H:%M"), bg="#0b1020", fg="white", font=(F, 46)).pack(pady=(34, 0))
tk.Label(w, text=time.strftime("%A, %d %B"), bg="#0b1020", fg="#b7c7de", font=(F, 15)).pack()
card = tk.Frame(w, bg="#1c2a4d", padx=20, pady=16)


def open_file(_=None):
    if os.name == "nt":
        os.startfile(file)
    else:
        subprocess.Popen(["open" if sys.platform == "darwin" else "xdg-open", str(file)])


tk.Label(card, text="My report bot      now", bg="#1c2a4d", fg="#8fb4ff", font=(F, 12, "bold"), anchor="w").pack(fill="x")
tk.Label(card, text=text, bg="#1c2a4d", fg="white", font=(F, 17, "bold"), anchor="w", justify="left", wraplength=W - 100).pack(fill="x", pady=(8, 12))
doc = tk.Frame(card, bg="#1d7a46", padx=14, pady=12, cursor="hand2")
doc.pack(fill="x")
tk.Label(doc, text=file.name, bg="#1d7a46", fg="white", font=(F, 15, "bold"), anchor="w").pack(fill="x")
tk.Label(doc, text=f"{max(1, round(file.stat().st_size / 1024))} KB, click to open", bg="#1d7a46", fg="#d6f5e3", font=(F, 11), anchor="w").pack(fill="x")
for part in (doc, *doc.winfo_children()):
    part.bind("<Button-1>", open_file)


def arrive(step=0):
    """The message slides in."""
    card.place(x=24 + round((1 - min(1, step / 12)) ** 3 * W), y=300, width=W - 48)
    if step < 12:
        w.after(18, arrive, step + 1)
    else:
        w.bell()


w.after(500, arrive)
if "PHONE_SECONDS" in os.environ:                                            # only for the tests
    w.after(int(float(os.environ["PHONE_SECONDS"]) * 1000), w.destroy)
w.mainloop()
