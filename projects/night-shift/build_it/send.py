"""send(text): a message goes to your phone.
No bot: it arrives on the PRACTICE PHONE, a window on this computer. No account is needed, and nothing leaves the computer.
With your own Telegram bot: make the file bot.txt here, line 1 its token, line 2 your chat id. Then it arrives in Telegram. READ_ME_FIRST.txt says how.
On GitHub there is no screen: there it takes the two Secrets BOT_TOKEN and CHAT_ID."""
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE, OPEN = Path(__file__).resolve().parent, []


def bot():
    if os.environ.get("BOT_TOKEN") and os.environ.get("CHAT_ID"):
        return [os.environ["BOT_TOKEN"].strip(), os.environ["CHAT_ID"].strip()]
    f = HERE / "bot.txt"
    lines = [x.strip() for x in f.read_text(encoding="utf-8-sig", errors="replace").splitlines() if x.strip() and not x.startswith("#")] if f.exists() else []
    if f.exists() and len(lines) != 2:
        print("bot.txt needs two lines: the token, then your chat id. Until then the practice phone is used.")
    return lines if len(lines) == 2 else None


def telegram(token, chat, text):
    import requests
    try:
        ok = requests.post(f"https://api.telegram.org/bot{token}/sendMessage", data={"chat_id": chat, "text": text}, timeout=20).ok
        problem = "" if ok else "Telegram says no. Check the token and the chat id, and write one message to your bot first."
    except requests.RequestException:                                        # the message of the error would show your token
        problem = "No internet, or Telegram does not answer."
    if problem and os.environ.get("GITHUB_ACTIONS"):
        raise SystemExit(problem)                                            # a red cross on GitHub, not a green tick
    if problem:
        print(problem)


def send(text):
    mine = bot()
    if mine:
        telegram(*mine, str(text))
        return "Telegram"
    if os.environ.get("GITHUB_ACTIONS"):
        raise SystemExit("GitHub has no BOT_TOKEN and CHAT_ID yet: Settings, Secrets and variables, Actions.")
    if not OPEN or OPEN[0][0].poll() is not None:                            # one phone for all messages
        box = Path(tempfile.mkdtemp()) / "inbox.txt"
        box.touch()
        OPEN[:] = [(subprocess.Popen([sys.executable, str(HERE / "practice_phone.py"), str(box)], cwd=HERE), box)]
    with OPEN[0][1].open("a", encoding="utf-8") as f:
        f.write(json.dumps([time.strftime("%H:%M"), str(text)]) + "\n")
    return "practice phone"


if __name__ == "__main__":
    print(send(" ".join(sys.argv[1:]) or "Hello from Python"))
