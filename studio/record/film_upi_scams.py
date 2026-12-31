"""Films the lesson 'Build a scam detector with me' on a real Windows computer (film-windows.yml): an empty file, every line typed, every run real, with the real alarm sound."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import win  # noqa: E402
from win import command, edit_to, editor, event, goto, gone, key, same, saved, shot, terminal, window, write  # noqa: E402

KIT, FILE = "upi-shield/build_it", "my_shield.py"
STEP = {p.stem[4]: p.read_text(encoding="utf-8") for p in (win.ROOT / "projects" / KIT / "steps").glob("step*.py")}
SIGN, BOX = "My UPI shield", "Choose a photo of a QR code"


def sign(name, look=6):
    window(SIGN)
    event(f"{name}: sign")
    time.sleep(1.2)
    shot(name)
    time.sleep(look)
    window(SIGN)
    key("enter", .3)
    gone(SIGN)
    event(f"{name}: closed")


def choose(name, file):
    window(BOX)
    event(f"{name}: choose")
    time.sleep(2.5)
    shot(f"{name}_box")
    write(file)
    time.sleep(.6)
    key("enter", .2)
    gone(BOX)


def stop(name):
    window(BOX)
    time.sleep(.8)
    key("esc", .3)
    gone(BOX)
    event(f"{name}: stopped")


def step(n, name=None):
    editor()
    event(f"{name or n}: typing")
    edit_to(FILE, STEP[n])
    time.sleep(1.5)


def lesson():
    code = win.WORK / FILE
    # the finished shield, before the lesson: the opening of the video
    code.write_text(STEP["7"], encoding="utf-8")
    command("python my_shield.py", "a")
    choose("a1", "refund.png")
    sign("a1", 8)
    choose("a2", "lucky_offer.png")
    sign("a2", 6)
    stop("a")
    code.unlink()
    time.sleep(1.5)
    # the setup, and a look at the photo of the scam
    command(".\\start_here.bat", "0")
    begin = time.time()
    while "All ready" not in log_of_ready() and time.time() - begin < 100:
        time.sleep(1)
    time.sleep(14)
    event("0: ready")
    shot("0r")
    time.sleep(4)
    key("enter")                                               # the file waits for a key
    time.sleep(1)
    command("code photos\\refund.png", "0p")
    time.sleep(7)
    shot("0p")
    event("0p: end")
    # 1 read
    command("code my_shield.py", "1n")
    time.sleep(5)
    editor()
    event("1: typing")
    write(STEP["1"].rstrip("\n"))
    same(FILE, STEP["1"])
    command("python my_shield.py", "1")
    time.sleep(8)
    shot("1")
    # 2 take it apart
    step("2")
    command("python my_shield.py", "2")
    time.sleep(8)
    shot("2")
    # 3 the big warning
    step("3")
    command("python my_shield.py", "3")
    sign("3", 8)
    # 4 my shop: the name. The real code is green, and the sticker of the stranger is green too
    step("4")
    command("python my_shield.py", "4")
    sign("4", 6)
    editor()
    event("4b: typing")
    edit_to(FILE, STEP["4"].replace("shop_1", "shop_2"))
    command("python my_shield.py", "4b")
    sign("4b", 10)
    # 5 the repair: compare the UPI ID
    step("5")
    command("python my_shield.py", "5")
    sign("5", 8)
    editor()
    event("5b: typing")
    edit_to(FILE, STEP["5"].replace("shop_2", "shop_1"))
    command("python my_shield.py", "5b")
    sign("5b", 5)
    # 6 any photo, again and again
    editor()
    event("6: typing")
    a = 1 + saved(FILE).split("\n").index('text = photo.read("photos/shop_1.png")')
    goto(a)
    write("while True:\n")
    goto(a + 1)
    key("shift+ctrl+end", .8)
    key("tab", 1.2)
    event("6: moved")
    edit_to(FILE, STEP["6"])
    time.sleep(1.5)
    command("python my_shield.py", "6")
    for n, f in enumerate(("electricity.png", "shop_2.png", "shop_1.png", "refund.png"), 1):
        choose(f"6{n}", f)
        sign(f"6{n}", 5)
    stop("6")
    time.sleep(2)
    # the proof
    terminal()
    key("f10", 1)                                              # the terminal as large as the window
    command("python check_me.py", "c")
    time.sleep(3)
    event("c: result")
    time.sleep(9)
    shot("c")
    # your own words: the sign in Hindi
    terminal()
    key("f10", 1)
    editor()
    event("8: typing")
    edit_to(FILE, STEP["6"].replace('"You will PAY " + cost', '"पैसे कटेंगे: " + cost'))
    time.sleep(1.5)
    command("python my_shield.py", "8")
    choose("8", "refund.png")
    sign("8", 7)
    stop("8")


def log_of_ready():
    """start_here.bat writes to the terminal only. The packages are there already, so this asks the same question once more."""
    import subprocess
    return subprocess.run([sys.executable, "get_ready.py"], cwd=win.WORK, capture_output=True, text=True).stdout


if __name__ == "__main__":
    win.film("pfa_upi_scams", KIT, "C:/shield", lesson, FILE)
