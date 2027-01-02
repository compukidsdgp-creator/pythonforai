"""send(text, photo): a message with a photo goes to your phone.
No bot: it arrives on the PRACTICE PHONE, a window on this computer. No account is needed, and nothing leaves the computer.
With your own Telegram bot: make the file bot.txt here, line 1 its token, line 2 your chat id. Then text and photo go to Telegram. READ_ME_FIRST.txt says how."""
import json
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE, OPEN = Path(__file__).resolve().parent, []


def bot():
    f = HERE / "bot.txt"
    lines = [x.strip() for x in f.read_text(encoding="utf-8-sig", errors="replace").splitlines() if x.strip() and not x.startswith("#")] if f.exists() else []
    if f.exists() and len(lines) != 2:
        print("bot.txt needs two lines: the token, then your chat id. Until then the practice phone is used.")
    return lines if len(lines) == 2 else None


def telegram(token, chat, text, photo):
    import requests
    try:
        if photo:
            r = requests.post(f"https://api.telegram.org/bot{token}/sendPhoto", data={"chat_id": chat, "caption": text}, files={"photo": ("photo.jpg", photo)}, timeout=30)
        else:
            r = requests.post(f"https://api.telegram.org/bot{token}/sendMessage", data={"chat_id": chat, "text": text}, timeout=20)
        if r.status_code == 429:
            print("Telegram says: too many messages. Wait, and give your guard a pause.")
        elif not r.ok:
            print("Telegram says no. Look at the two lines in bot.txt, and write one message to your bot first.")
    except requests.RequestException:                                        # the message of the error would show your token
        print("No internet, or Telegram does not answer.")


def send(text, photo=None):
    if photo and not Path(photo).exists():
        raise SystemExit(f"send: the photo {photo} is not there. Save it first: result.save(name)")
    mine = bot()
    if mine:                                                                 # the camera does not wait for the internet
        threading.Thread(target=telegram, args=(*mine, str(text), Path(photo).read_bytes() if photo else None)).start()
        return "Telegram"
    if not OPEN or OPEN[0][0].poll() is not None:                            # one phone for all messages
        box = Path(tempfile.mkdtemp()) / "inbox.txt"
        box.touch()
        OPEN[:] = [(subprocess.Popen([sys.executable, str(HERE / "practice_phone.py"), str(box)], cwd=HERE), box)]
    with OPEN[0][1].open("a", encoding="utf-8") as f:
        f.write(json.dumps([time.strftime("%H:%M:%S"), str(text), str(Path(photo).resolve()) if photo else ""]) + "\n")
    return "practice phone"


if __name__ == "__main__":
    print(send(" ".join(sys.argv[1:]) or "Hello from Python"))
