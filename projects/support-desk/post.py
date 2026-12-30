"""The postman. With secrets.toml: Gmail. Without it, the practice: mails lie as files in the folder inbox, answers go into the folder outbox.
Both ways use the same code after this file."""
import email
import email.policy
import html
import imaplib
import re
import smtplib
import ssl
import tomllib
from datetime import datetime
from email.message import EmailMessage
from email.utils import make_msgid, parseaddr, parsedate_to_datetime
from pathlib import Path

import shop

HERE = shop.FILE.parent
MOST = 20_000                                                  # letters of one mail. More is not read


def settings():
    f = Path(__file__).with_name("secrets.toml")
    return tomllib.loads(f.read_text(encoding="utf-8-sig"))["mail"] if f.exists() else None


def words(m):
    """The text that the customer wrote now, without the old mails below it."""
    part = m.get_body(("plain", "html"))
    try:
        t = part.get_content() if part else ""
    except (LookupError, ValueError):                          # a strange alphabet
        t = part.get_payload(decode=True).decode("utf-8", "replace")
    if part and part.get_content_subtype() == "html":
        t = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"(?is)<(style|script).*?</\1>|<br\s*/?>|</p>|</div>", "\n", t)))
    new = []
    for line in t[:MOST].replace("\r", "").split("\n"):
        if re.match(r"\s*(On .{5,200} wrote:|-----Original Message-----|_{20,})\s*$", line):
            break
        if not line.lstrip().startswith(">"):
            new.append(line.strip())
    t = re.sub(r"\n{3,}", "\n\n", "\n".join(new)).strip()
    files = [f for f in m.iter_attachments()]
    return t + (f"\n\n({len(files)} file(s) attached: look at them in Gmail)" if files else "")


def when(m):
    """The time in the mail, as local time. A strange or future time becomes now."""
    try:
        at, now = parsedate_to_datetime(str(m["Date"])), datetime.now()
        at = at.astimezone().replace(tzinfo=None) if at.tzinfo else at
        return min(at, now) if (now - at).days < 14 else now
    except (TypeError, ValueError, OverflowError, OSError):
        return datetime.now()


def read(raw):
    """One mail as a small dictionary, or None when no person wrote it."""
    m = email.message_from_bytes(raw, policy=email.policy.default)
    name, address = parseaddr(str(m["From"] or ""))
    if m["Reply-To"] and shop.email(parseaddr(str(m["Reply-To"]))[1]):      # a form on a website sends for the customer: he stands in Reply-To
        address = parseaddr(str(m["Reply-To"]))[1]
        name = parseaddr(str(m["Reply-To"]))[0] or (name if address == parseaddr(str(m["From"] or ""))[1] else "")
    robot = str(m["Auto-Submitted"] or "no").lower() != "no" or str(m["Precedence"] or "").lower() in ("bulk", "junk", "list") or m["List-Unsubscribe"] or re.match(r"(mailer-daemon|postmaster|no-?reply)", address, re.I)
    if robot or not shop.email(address):                       # two robots must never write to each other
        return None
    return {"id": str(m["Message-ID"] or "").strip(), "name": (name or address.split("@")[0])[:60], "email": shop.email(address), "subject": " ".join(str(m["Subject"] or "(no subject)").split())[:150],
            "text": words(m) or "(no text)", "at": when(m), "old": re.findall(r"<[^<>\s]+>", f"{m['In-Reply-To'] or ''} {m['References'] or ''}")}


def fetch(save):
    """Hands every new mail to save(). A mail counts as read only after it is safe in our file."""
    s, n = settings(), 0
    if not s:
        for f in sorted((HERE / "inbox").glob("*.eml")):
            n += save(read(f.read_bytes()))
        return n
    box = imaplib.IMAP4_SSL(s.get("imap", "imap.gmail.com"), timeout=30)
    try:
        box.login(s["address"], s["app_password"])
        box.select("INBOX")
        for i in box.search(None, "UNSEEN")[1][0].split()[-200:]:
            mail = read(box.fetch(i, "(BODY.PEEK[])")[1][0][1])  # PEEK: only looking, the mail stays unread
            if mail:                                           # newsletters and robots stay as they are
                n += save(mail)
                box.store(i, "+FLAGS", "\\Seen")
    finally:
        box.logout()
    return n


def send(to, subject, body, answers_to):
    """Sends one mail in the same thread. Returns its id. An error is raised when Gmail says no."""
    s, m = settings(), EmailMessage()
    m["From"], m["To"], m["Subject"], m["Message-ID"] = s["address"] if s else "shop@example.com", to, subject, make_msgid(domain="support.local")
    if answers_to:
        m["In-Reply-To"] = m["References"] = answers_to
    m.set_content(body)
    if not s:
        (HERE / "outbox").mkdir(exist_ok=True)
        (HERE / "outbox" / f"{m['Message-ID'].strip('<>').split('@')[0]}.eml").write_bytes(m.as_bytes())
        return m["Message-ID"]
    with smtplib.SMTP(s.get("smtp", "smtp.gmail.com"), 587, timeout=20) as box:
        box.starttls(context=ssl.create_default_context())
        box.login(s["address"], s["app_password"])
        box.send_message(m)
    return m["Message-ID"]
