"""The morning check: opens every website in sites.csv, writes report.md and history.csv, and sends a message only when something changed.
    python check_sites.py                 check the list
    python check_sites.py --break         also check a page that does not exist, to see what a bad morning looks like"""
import csv, http.client, os, socket, ssl, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
WAIT, SLOW, CERT_DAYS = 5, 3.0, 14          # seconds before the second try, seconds that count as slow, days before a certificate ends


def fetch(url):
    """(status, seconds, text). A site that does not answer gives status 0."""
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "night-shift/1.0 (daily check)"}), timeout=20) as r:
            return r.status, time.perf_counter() - start, r.read(2_000_000).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, time.perf_counter() - start, ""
    except (OSError, ValueError, http.client.HTTPException):        # no internet, a typing mistake in the address, a broken answer
        return 0, time.perf_counter() - start, ""


def days_left(url, now=None):
    """Days until the HTTPS certificate ends. None if there is none to read."""
    u = urllib.parse.urlsplit(url)
    if u.scheme != "https":
        return None
    try:
        with socket.create_connection((u.hostname, u.port or 443), 10) as s, ssl.create_default_context().wrap_socket(s, server_hostname=u.hostname) as t:
            end = ssl.cert_time_to_seconds(t.getpeercert()["notAfter"])
        return int((end - (now or time.time())) // 86400)
    except (OSError, KeyError, ValueError):
        return None


def check(site, fetch=fetch, wait=WAIT):
    """One website. A single failed try can be bad luck, so we look twice before we call it a problem."""
    for attempt in (1, 2):
        status, seconds, text = fetch(site["url"])
        problem = ("no answer" if status == 0 else f"error {status}" if status >= 400 else
                   f"the words “{site['must_have']}” are missing" if site["must_have"].lower() not in text.lower() else "")
        if not problem:
            break
        if attempt == 1:
            time.sleep(wait)
    return {"name": site["name"], "url": site["url"], "ok": not problem, "seconds": round(seconds, 2), "note": problem or ("slow" if seconds > SLOW else "")}


def before(path):
    """{name: was it fine last time?} from the history file."""
    if not path.exists():
        return {}
    with path.open(encoding="utf-8", newline="") as f:
        return {r["name"]: r["ok"] == "yes" for r in csv.DictReader(f)}


def news(rows, last):
    """Only what changed since the last check. No change means no message, so nobody is woken up for nothing."""
    out = [f"🔴 {r['name']}: {r['note']}" for r in rows if not r["ok"] and last.get(r["name"], True)]
    out += [f"🟢 {r['name']} is back" for r in rows if r["ok"] and last.get(r["name"]) is False]
    return out + [f"🟡 {r['name']}: the certificate ends in {r['days']} days" for r in rows if r.get("days") is not None and r["days"] in (CERT_DAYS, 7, 3, 1, 0)]


def report(rows, now):
    good = sum(r["ok"] for r in rows)
    lines = [f"# Morning report\n\n**{good} of {len(rows)} websites are fine.** Checked on {now:%d %B %Y, %H:%M} UTC.\n", "| | Website | Time | Certificate | Note |", "|---|---|---|---|---|"]
    lines += [f"| {'✅' if r['ok'] else '❌'} | [{r['name']}]({r['url']}) | {r['seconds']:.2f} s | {'–' if r.get('days') is None else str(r['days']) + ' days'} | {r['note']} |" for r in rows]
    return "\n".join(lines) + "\n"


def telegram(text):
    """True = sent, None = Telegram is not set up, False = it did not work. Errors never print the token."""
    token, chat = os.environ.get("BOT_TOKEN"), os.environ.get("CHAT_ID")
    if not (token and chat):
        return None
    try:
        data = urllib.parse.urlencode({"chat_id": chat, "text": text}).encode()
        return urllib.request.urlopen(f"https://api.telegram.org/bot{token}/sendMessage", data, timeout=20).status == 200
    except (urllib.error.URLError, OSError):
        return False


def main(folder=HERE, extra=(), fetch=fetch, wait=WAIT, days=days_left):
    with (folder / "sites.csv").open(encoding="utf-8-sig", newline="") as f:          # -sig: files saved by Excel work too
        sites = list(csv.DictReader(f)) + list(extra)
    now, history = datetime.now(timezone.utc), folder / "history.csv"
    rows = [dict(check(s, fetch, wait), days=days(s["url"])) for s in sites]
    message = news(rows, before(history))
    sent = telegram("Night shift\n" + "\n".join(message)) if message else None
    if sent is False:                                      # nothing is saved, so the next check sends the news again, and GitHub marks this run red
        sys.exit("::error::Telegram did not take the message. It is sent again at the next check.")
    (folder / "report.md").write_text(report(rows, now), encoding="utf-8")
    new = not history.exists()
    with history.open("a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["time", "name", "ok", "seconds", "note"])
        w.writerows([now.isoformat(timespec="seconds"), r["name"], "yes" if r["ok"] else "no", r["seconds"], r["note"]] for r in rows)
    for r in rows:
        print("OK  " if r["ok"] else "BAD ", f"{r['name']:15}{r['seconds']:5.2f} s  {r['note']}")
    if message:
        print("Message:", " | ".join(message), "(sent)" if sent else "(Telegram is not set up)")
    else:
        print("Nothing changed, so no message.")
    return rows, message


if __name__ == "__main__":
    broken = [{"name": "Broken page", "url": "https://pythonforai.in/this-page-is-missing", "must_have": "Python"}]
    main(extra=broken if "--break" in sys.argv else ())
