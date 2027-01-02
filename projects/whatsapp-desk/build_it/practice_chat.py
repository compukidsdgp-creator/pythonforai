"""The practice chat:  python practice_chat.py
You are the customer. Your words go to reply(who, text) in my_bot.py, and what it gives back appears here. Nothing leaves this computer, and it is not WhatsApp."""
import os
import queue
import sys
import threading
import time
import tkinter as tk
import traceback

WHO = sys.argv[1] if len(sys.argv) > 1 else "Asha"
W, H, BG = 620, 860, "#101a30"
F = "Segoe UI" if os.name == "nt" else "Helvetica"
news = queue.Queue()
try:
    import my_bot
except ModuleNotFoundError as e:
    raise SystemExit(f"{e}. Is my_bot.py in this folder, and is it saved?") from None
if not hasattr(my_bot, "reply"):
    raise SystemExit("my_bot.py has no def reply(who, text): yet. Is the file saved?")

w = tk.Tk()
w.title("Practice chat")
w.geometry(f"{W}x{H}+{w.winfo_screenwidth() - W - 20}+20")
w.configure(bg=BG)
w.resizable(False, False)
tk.Label(w, text="Demo Kapda Ghar", bg="#ffd43b", fg="#13213a", font=(F, 20, "bold"), pady=8).pack(fill="x")
tk.Label(w, text=f"PRACTICE CHAT, you are {WHO}", bg="#1c2a4d", fg="#b7c7de", font=(F, 11, "bold"), pady=4).pack(fill="x")
bar = tk.Frame(w, bg="#1c2a4d", padx=12, pady=12)
bar.pack(side="bottom", fill="x")
line = tk.Entry(bar, font=(F, 18), relief="flat", bg="white", fg="#13213a")
line.pack(side="left", fill="x", expand=True, ipady=8)
desk = tk.Frame(w, bg=BG)
desk.pack(fill="both", expand=True)
bubbles = []


def bubble(mine, text, colour=None):
    f = tk.Frame(desk, bg=BG)
    tk.Label(f, text=text, bg=colour or ("#2f6fdb" if mine else "#253456"), fg="white", font=(F, 17), wraplength=430, justify="left", padx=16, pady=10).pack(anchor="e" if mine else "w", padx=16)
    f.pack(fill="x", pady=7)
    bubbles.append(f)
    w.update_idletasks()
    while len(bubbles) > 1 and sum(b.winfo_reqheight() + 14 for b in bubbles) > H - 190:       # the oldest goes up and away
        bubbles.pop(0).destroy()
    return f


def think(text):
    try:
        news.put(("says", my_bot.reply(WHO, text)))
    except Exception as e:
        traceback.print_exc()
        news.put(("problem", f"{type(e).__name__}: {e}"))


def ask(_=None):
    text = line.get().strip()
    if text:
        line.delete(0, "end")
        bubble(True, text)
        state["wait"] = bubble(False, "…")
        state["since"] = time.time()
        threading.Thread(target=think, args=(text,), daemon=True).start()


state = dict(wait=None, since=0)


def look():
    while not news.empty():
        kind, text = news.get()
        if state["wait"] in bubbles:
            bubbles.remove(state["wait"])
            state["wait"].destroy()
        if text is not None:
            bubble(False, text, "#8a2f3b" if kind == "problem" else None)
        print(f"{time.time() - state['since']:.1f} s", "|", "silent" if text is None else text, flush=True)
        if "CHAT_LOG" in os.environ:                           # only for our film
            with open(os.environ["CHAT_LOG"], "a", encoding="utf-8") as f:
                f.write(f"{time.time() - state['since']:.1f}|{kind}|{text}\n")
    w.after(60, look)


line.bind("<Return>", ask)
line.focus_force()
look()
if "CHAT_TEST" in os.environ:                                                # only for the tests: one sentence, then the end
    line.insert(0, os.environ["CHAT_TEST"])
    ask()
    w.after(2500, w.destroy)
w.mainloop()
