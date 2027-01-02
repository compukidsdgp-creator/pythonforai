"""The window of Jarvis, ready to use:  face.show("You", text)
It shows the ring and the last lines of the talk. The black terminal often breaks Hindi letters, this window does not.
Close it, and Jarvis stops. It runs as a small program of its own, so your own program stays simple."""
import json
import math
import os
import queue
import re
import signal
import subprocess
import sys
import threading

BG, INK = "#0d1b33", "#eef3fb"
LOOK = {"loading": ("#5b6f92", "Loading"), "listening": ("#22d3ff", "Listening"), "thinking": ("#ffd43b", "Thinking"), "speaking": ("#4ade80", "Speaking")}
_window = None


def alive():
    """Ends your program, quietly, when the window has been closed."""
    if _window is not None and _window.poll() is not None:
        print("Jarvis has stopped.")
        sys.exit()


def _send(**what):
    global _window
    alive()
    if _window is None:
        _window = subprocess.Popen([sys.executable, __file__], stdin=subprocess.PIPE)
    try:
        _window.stdin.write((json.dumps(what) + "\n").encode())
        _window.stdin.flush()
    except OSError:
        pass                                                   # closed just now: the next call of alive() ends the program
    if os.environ.get("JARVIS_LOG"):
        with open(os.environ["JARVIS_LOG"], "a", encoding="utf-8") as f:
            f.write(json.dumps(what, ensure_ascii=False) + "\n")


def clean(text):
    """AI answers bring stars and smileys. Nobody can speak them."""
    return " ".join(re.sub(r"[*#_`>~]|[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]", " ", text).split())


def show(who, text):
    """One line of the talk. who is "You" or "Jarvis"."""
    _send(who=who, text=clean(text))


def state(name):
    """loading, listening, thinking or speaking. ears.py and mouth.py call this."""
    _send(state=name)


def _main():
    import tkinter as tk
    signal.signal(signal.SIGINT, signal.SIG_IGN)               # Ctrl + C is meant for your program, not for the window
    if sys.platform == "win32":                                # sharp letters on large screens
        import ctypes
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    news, talk = queue.Queue(), []

    def read():
        for line in sys.stdin.buffer:
            news.put(json.loads(line))
        news.put({"end": True})
    threading.Thread(target=read, daemon=True).start()
    root = tk.Tk()
    root.title("My Jarvis")
    root.configure(bg=BG)
    w, h = 760, 600
    root.geometry(f"{w}x{h}+{root.winfo_screenwidth() - w - 30}+{root.winfo_screenheight() - h - 100}")
    root.attributes("-topmost", True)
    c = tk.Canvas(root, width=w, height=h, bg=BG, highlightthickness=0)
    c.pack()
    now = {"state": "loading", "t": 0.0}
    font = "Nirmala UI" if sys.platform == "win32" else "Noto Sans Devanagari"

    def draw():
        while not news.empty():
            n = news.get()
            if "state" in n:
                now["state"] = n["state"]
            elif "who" in n:
                talk.append((n["who"], n["text"]))
            else:                                              # the program has ended
                root.after(6000, root.destroy)
                now["state"] = "loading" if not talk else now["state"]
        color, label = LOOK[now["state"]]
        now["t"] += {"loading": .04, "listening": .12, "thinking": .22, "speaking": .17}[now["state"]]
        c.delete("all")
        x, y, r = w / 2, 128, 62
        for i in range(48):
            a, wave = i * math.pi / 24, abs(math.sin(now["t"] + i * (.52 if now["state"] == "speaking" else .26)))
            long = 8 + (34 if now["state"] in ("listening", "speaking") else 12) * wave if now["state"] != "thinking" else 8 + 30 * ((i / 48 - now["t"] / 6) % 1)
            c.create_line(x + (r + 8) * math.cos(a), y + (r + 8) * math.sin(a), x + (r + 8 + long) * math.cos(a), y + (r + 8 + long) * math.sin(a), fill=color, width=5, capstyle="round")
        c.create_oval(x - r, y - r, x + r, y + r, outline=color, width=4)
        c.create_text(x, y, text=label, fill=INK, font=("Segoe UI", 13, "bold"))
        bottom = h - 22
        for who, text in reversed(talk[-6:]):                  # the newest line stands at the bottom
            me = who == "You"
            newest = bottom == h - 22
            for size in (19, 16, 14, 12, 10, 8):               # a long answer gets smaller letters
                t = c.create_text(w - 44 if me else 44, bottom - 14, text=text, anchor="se" if me else "sw", fill="#0d1b33" if me else INK, font=(font, size), width=w - 170, justify="left")
                x0, y0, x1, y1 = c.bbox(t)
                if y0 >= 250 or not newest or size == 8:
                    break
                c.delete(t)
            if y0 < 250 and not newest:
                c.delete(t)
                break
            b = c.create_rectangle(x0 - 18, y0 - 10, x1 + 18, y1 + 10, fill="#ffd43b" if me else "#1f3a68", outline="")
            c.tag_raise(t, b)
            bottom = y0 - 26
        root.after(40, draw)
    draw()
    root.mainloop()
    os._exit(0)


if __name__ == "__main__":
    _main()
