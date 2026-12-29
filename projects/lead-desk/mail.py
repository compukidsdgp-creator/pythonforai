"""Sends one email. Without secrets.toml it only writes the mail into the folder outbox: the practice mode."""
import smtplib
import ssl
import tomllib
from email.message import EmailMessage
from email.utils import make_msgid
from pathlib import Path

HERE = Path(__file__).resolve().parent


def settings():
    f = HERE / "secrets.toml"
    return tomllib.loads(f.read_text(encoding="utf-8"))["mail"] if f.exists() else None


def send(to, subject, body, outbox=None):
    """Returns 'sent' or 'practice'. Raises an error when the mail server says no."""
    s, m = settings(), EmailMessage()
    m["From"], m["To"], m["Subject"], m["Message-ID"] = s["address"] if s else "shop@example.com", to, subject, make_msgid(domain="shop.local")
    m["Auto-Submitted"] = "auto-replied"                     # other robots must not answer this mail
    m.set_content(body)
    if not s:
        box = Path(outbox or HERE / "outbox")
        box.mkdir(exist_ok=True)
        (box / f"{m['Message-ID'].strip('<>').split('@')[0]}.eml").write_bytes(m.as_bytes())
        return "practice"
    with smtplib.SMTP(s.get("server", "smtp.gmail.com"), s.get("port", 587), timeout=20) as box:
        if s.get("tls", True):
            box.starttls(context=ssl.create_default_context())
            box.login(s["address"], s["app_password"])
        box.send_message(m)
    return "sent"
