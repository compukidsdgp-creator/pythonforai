"""Sends one mail with a PDF. Without secrets.toml it is only written into the folder outbox: the practice."""
import smtplib
import ssl
import tomllib
from email.message import EmailMessage
from email.utils import formatdate, make_msgid
from pathlib import Path

import shop

HERE = shop.FILE.parent


def settings():
    f = Path(__file__).with_name("secrets.toml")
    return tomllib.loads(f.read_text(encoding="utf-8-sig"))["mail"] if f.exists() else None


def send(to, subject, body, name, pdf):
    """An error is raised when the mail server says no."""
    s, m = settings(), EmailMessage()
    m["From"], m["To"], m["Subject"], m["Message-ID"] = s["address"] if s else "shop@example.com", to, subject, make_msgid(domain="quotation.local")
    m["Date"] = formatdate(localtime=True)
    m.set_content(body)
    m.add_attachment(pdf, maintype="application", subtype="pdf", filename=name)
    (HERE / "outbox").mkdir(exist_ok=True)
    (HERE / "outbox" / name).write_bytes(pdf)                  # your own copy, always
    if not s:
        (HERE / "outbox" / name.replace(".pdf", ".eml")).write_bytes(m.as_bytes())
        return
    with smtplib.SMTP(s.get("smtp", "smtp.gmail.com"), 587, timeout=20) as box:
        box.starttls(context=ssl.create_default_context())
        box.login(s["address"], s["app_password"])
        box.send_message(m)
