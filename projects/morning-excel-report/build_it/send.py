"""send(file, text): the report goes out.
Nothing filled in below: it arrives on the PRACTICE PHONE, a window on this computer. No account is needed, and nothing leaves the computer.
With your own Telegram bot: write its token and your chat id into bot.txt, one line each. Then it arrives in Telegram. READ_ME_FIRST.txt says how."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def bot():
    f = HERE / "bot.txt"
    lines = [x.strip() for x in f.read_text(encoding="utf-8").splitlines() if x.strip() and not x.startswith("#")] if f.exists() else []
    return lines if len(lines) == 2 else None


def send(file, text):
    file = Path(file).resolve()
    if not file.exists():
        raise SystemExit(f"{file.name} is not there. Make the report before you send it.")
    if not bot():
        subprocess.Popen([sys.executable, str(HERE / "practice_phone.py"), str(file), text], cwd=HERE)
        return "practice phone"
    import requests
    token, chat = bot()
    try:
        with open(file, "rb") as f:
            ok = requests.post(f"https://api.telegram.org/bot{token}/sendDocument", data={"chat_id": chat, "caption": text}, files={"document": f}, timeout=60).ok
    except requests.RequestException:                                        # the message of the error would show your token
        raise SystemExit("No internet, or Telegram does not answer. Try again.") from None
    if not ok:
        raise SystemExit("Telegram says no. Look at the two lines in bot.txt, and write one message to your bot first.")
    return "Telegram"
