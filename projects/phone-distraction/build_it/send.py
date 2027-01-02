"""send(text): a message goes to your phone.
No bot: it arrives on the PRACTICE PHONE, a window on this computer. No account is needed, and nothing leaves the computer.
With your own Telegram bot: make the file bot.txt here, line 1 its token, line 2 your chat id. Then it arrives in Telegram. READ_ME_FIRST.txt says how.
Only the text is sent, never a picture."""
import subprocess
import sys
import threading
from pathlib import Path

HERE, OPEN = Path(__file__).resolve().parent, []


def bot():
    f = HERE / "bot.txt"
    lines = [x.strip() for x in f.read_text(encoding="utf-8").splitlines() if x.strip() and not x.startswith("#")] if f.exists() else []
    return lines if len(lines) == 2 else None


def telegram(token, chat, text):
    import requests
    try:
        ok = requests.post(f"https://api.telegram.org/bot{token}/sendMessage", data={"chat_id": chat, "text": text}, timeout=20).ok
        print("" if ok else "Telegram says no. Look at the two lines in bot.txt, and write one message to your bot first.", end="\n" if not ok else "")
    except requests.RequestException:                                        # the message of the error would show your token
        print("No internet, or Telegram does not answer.")


def send(text):
    if bot():
        threading.Thread(target=telegram, args=(*bot(), str(text))).start()  # the camera does not wait for the internet
        return "Telegram"
    for old in OPEN:                                                         # one phone is enough
        old.terminate()
    OPEN[:] = [subprocess.Popen([sys.executable, str(HERE / "practice_phone.py"), str(text)], cwd=HERE)]
    return "practice phone"


if __name__ == "__main__":
    print(send(" ".join(sys.argv[1:]) or "Hello from Python"))
