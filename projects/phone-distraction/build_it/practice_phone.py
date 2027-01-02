"""The practice phone: a window that shows the message."""
import os
import sys
import time
import tkinter as tk

text = sys.argv[1]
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

tk.Label(card, text="My focus coach      now", bg="#1c2a4d", fg="#8fb4ff", font=(F, 12, "bold"), anchor="w").pack(fill="x")
tk.Label(card, text=text, bg="#1c2a4d", fg="white", font=(F, 21, "bold"), anchor="w", justify="left", wraplength=W - 100).pack(fill="x", pady=(10, 6))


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
