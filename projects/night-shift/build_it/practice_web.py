"""The practice internet: three small websites on your own computer, and a window in which you can break them.
  python practice_web.py        then open a second terminal (the plus sign) for my_watch.py
Only this computer can see them. Close the window, and they are gone."""
import os
import threading
import tkinter as tk
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SITES = {"shop": ("Shop", "#ff9d6b", "Fresh mangoes from Ratnagiri"), "school": ("School", "#7ee7ff", "Admission is open"), "blog": ("Blog", "#b79bff", "My travel diary")}
STATES = ("Fine", "For sale", "No answer")
state = dict.fromkeys(SITES, "Fine")
SALE = "This web address is for sale. Call us today!"


class Web(BaseHTTPRequestHandler):
    def do_GET(self):
        name = self.path.strip("/")
        if name in SITES and state[name] == "No answer":
            self.close_connection = True                                     # the line is cut, no answer at all
            return self.connection.close()
        title, colour, words = SITES.get(name, ("Nothing here", "#999", "404"))
        if name in SITES and state[name] == "For sale":
            title, colour, words = "For sale", "#888", SALE
        page = f"<!doctype html><meta charset=utf-8><title>{title}</title><body style='font:40px sans-serif;text-align:center;margin-top:20vh;background:{colour}'><h1>{title}</h1><p>{words}</p>".encode()
        self.send_response(200 if name in SITES else 404)                    # also the page "For sale" says 200: as in real life
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.end_headers()
        self.wfile.write(page)

    def log_message(self, *a):
        pass


class Server(ThreadingHTTPServer):
    daemon_threads = True

    def handle_error(self, *a):                                              # a cut line is no error here
        pass


def start(port=8000):
    try:
        s = Server(("127.0.0.1", port), Web)
    except OSError:
        raise SystemExit("The practice internet runs already, or another program uses the number 8000. Close that window first.")
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


def main():
    start()
    W, H = 600, 440
    w = tk.Tk()
    w.title("Practice internet")
    w.geometry(f"{W}x{H}+{w.winfo_screenwidth() - W - 30}+30")
    w.resizable(False, False)
    w.configure(bg="#0b1020")
    w.attributes("-topmost", True)
    F = "Segoe UI" if os.name == "nt" else "Helvetica"
    tk.Label(w, text="PRACTICE INTERNET: three websites", bg="#7ee7ff", fg="#13213a", font=(F, 13, "bold")).place(x=0, y=0, width=W, height=36)
    buttons = {}

    def paint():
        for (n, s), b in buttons.items():
            on = state[n] == s
            b.config(bg=("#58c17c" if s == "Fine" else "#ff6b6b") if on else "#1c2a4d", fg="#08131f" if on else "#dbe6f5")
    for i, (n, (title, colour, words)) in enumerate(SITES.items()):
        y = 50 + i * 128
        box = tk.Frame(w, bg="#13213a")
        box.place(x=14, y=y, width=W - 28, height=118)
        tk.Label(box, text=title, bg="#13213a", fg=colour, font=(F, 20, "bold"), anchor="w").place(x=14, y=4)
        tk.Label(box, text=f"127.0.0.1:8000/{n}", bg="#13213a", fg="#8fa3c4", font=(F, 12), anchor="e").place(x=230, y=14, width=326)
        for j, s in enumerate(STATES):
            b = tk.Button(box, text=s, font=(F, 15, "bold"), bd=0, relief="flat", command=lambda n=n, s=s: (state.update({n: s}), paint()))
            b.place(x=14 + j * 184, y=54, width=174, height=50)
            buttons[n, s] = b
    paint()
    print("The practice internet is on. Close its window to stop it.", flush=True)
    if "WEB_SECONDS" in os.environ:                                          # only for the tests
        w.after(int(float(os.environ["WEB_SECONDS"]) * 1000), w.destroy)
    w.mainloop()


if __name__ == "__main__":
    main()
