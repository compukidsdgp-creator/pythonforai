"""Every morning:  python remind.py
One mail to the owner with all follow-ups of today. Nobody is contacted by this file."""
import sys

import leads
import mail
import shop


def text(rows):
    mark = {"hot": "HOT ", "warm": "warm", "cold": "cold", "new": "NEW "}
    return "\n".join([f"{len(rows)} to contact today", ""] + [f"[{mark[e['heat']]}] {e['name']}, {e['phone'] or e['email']}: {' '.join(e['message'].split())[:90]}" for e in rows])


def main():
    con = leads.connect()
    leads.sort_waiting()
    rows = leads.due(con)
    if not rows:
        print("Nothing to do today.")
        return
    body, s = text(rows), mail.settings()
    how = mail.send(s.get("owner", s["address"]) if s else "owner@example.com", f"{len(rows)} follow-ups today - {shop.SHOP}", body)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")               # an old Windows terminal cannot show Hindi
    print(body)
    with con:
        shop.log(con, "morning list", True, f"{len(rows)} rows, {how}")


if __name__ == "__main__":
    main()
