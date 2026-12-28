"""Face: our own ring of light. It changes with what Jarvis is doing."""
import math
import tkinter as tk

SIZE = 460
LOOK = {"sleep": ("#3b5b8c", "Say: Jarvis …"), "listen": ("#22d3ff", "Listening"), "think": ("#ffd43b", "Thinking"), "speak": ("#58c17c", "Speaking")}


class Face:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("My Jarvis")
        self.root.configure(bg="#13213a")
        self.c = tk.Canvas(self.root, width=SIZE, height=SIZE, bg="#13213a", highlightthickness=0)
        self.c.pack()
        self.words = tk.Label(self.root, text="", bg="#13213a", fg="#eef3fb", font=("Nirmala UI", 15), wraplength=420, height=4)
        self.words.pack(padx=18, pady=(0, 14))
        self.state, self.text, self.t = "sleep", "", 0
        self.draw()

    def show(self, state, text=None):
        """Called from the listening thread: only sets values, the window reads them."""
        self.state = state
        if text is not None:
            self.text = text

    def draw(self):
        color, label = LOOK[self.state]
        speed = {"sleep": .03, "listen": .12, "think": .2, "speak": .16}[self.state]
        self.t += speed
        self.c.delete("all")
        m = SIZE / 2
        for i in range(48):                         # 48 short lines around a circle
            a = i * math.pi / 24
            wave = abs(math.sin(self.t + i * (.52 if self.state == "speak" else .26)))
            long = 14 + (46 if self.state in ("listen", "speak") else 18) * wave
            if self.state == "think":
                long = 14 + 46 * ((i / 48 - self.t / 6) % 1)
            x, y = math.cos(a), math.sin(a)
            self.c.create_line(m + 118 * x, m + 118 * y, m + (118 + long) * x, m + (118 + long) * y, fill=color, width=6, capstyle="round")
        r = 92 + 5 * math.sin(self.t)
        self.c.create_oval(m - r, m - r, m + r, m + r, outline=color, width=4)
        self.c.create_text(m, m, text=label, fill="#eef3fb", font=("Segoe UI", 17, "bold"))
        self.words.config(text=self.text)
        self.root.after(40, self.draw)

    def run(self):
        self.root.mainloop()
