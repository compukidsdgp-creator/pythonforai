"""The desk where a person reads, changes and sends:  streamlit run desk.py --server.address localhost"""
import json
from datetime import datetime, timedelta

import streamlit as st

import post
import support

st.set_page_config(page_title="Support desk", page_icon="🎧", layout="wide")
if st.get_option("server.address") not in ("localhost", "127.0.0.1"):
    st.error("This page shows customer data. Start it only for this computer:  streamlit run desk.py --server.address localhost")
    st.stop()

con, now = support.connect(), datetime.now()
WORDS = {"damaged": "Damaged", "wrong_item": "Wrong item", "late": "Late parcel", "refund": "Money back", "exchange": "Exchange", "question": "Question", "other": "Other"}


def clock(t):
    """How much time is left, in words and a colour."""
    if not t["due"]:
        return "⚪ not sorted yet"
    due = datetime.fromisoformat(t["due"])
    left = due - now
    if left < timedelta(0):
        return f"🔴 too late since {due:%d %b %H:%M}"
    return ("🟠" if left < timedelta(hours=2) else "🟢") + (f" today until {due:%H:%M}" if due.date() == now.date() else f" until {due:%d %b %H:%M}")


todo = support.board(con)
a, b = st.columns([4, 1], vertical_alignment="center")
a.subheader(f"Support desk · {support.NAME}")
late, done = sum(bool(t["due"]) and t["due"] < now.isoformat() for t in todo), con.execute("SELECT count(*) FROM tickets WHERE answered >= ?", (str(now.date()),)).fetchone()[0]
a.text(f"{len(todo)} open · {late} too late · {done} answered today")
if b.button("Look for new mail"):
    with st.spinner("Fetching, sorting, writing drafts. Up to a minute for each new mail."):
        support.run(con)
    st.rerun()
if not post.settings():
    st.caption("Practice: no mailbox is connected. Answers are written into the folder outbox, nothing is sent.")

left, right = st.columns([2, 3], gap="large")
with left:
    for i, t in enumerate(todo):
        with st.container(border=True):
            x, y = st.columns([3, 1], vertical_alignment="center")
            x.text(f"{i + 1}. {t['name']} · {WORDS.get(t['kind'], '?')}\n{clock(t)}" + (f" · “{t['urgent']}”" if t["urgent"] else ""))
            if y.button("Open", key=f"t{t['id']}"):
                st.session_state.ticket = t["id"]
    if not todo:
        st.success("Nobody is waiting.")

with right:
    if st.session_state.get("done"):
        st.success(st.session_state.pop("done"))
    t = next((t for t in todo if t["id"] == st.session_state.get("ticket")), None)
    if not t:
        st.info("Open a ticket on the left. The one on top is next.")
        st.stop()
    st.subheader(f"Ticket {t['id']} · {t['name']}")
    kind = st.selectbox("Kind (change it if the AI is wrong)", list(WORDS), index=list(WORDS).index(t["kind"]) if t["kind"] else None, format_func=WORDS.get, key=f"k{t['id']}-{t['kind']}")
    if kind and kind != t["kind"]:
        support.set_kind(con, t["id"], kind)
        st.rerun()
    for x in con.execute("SELECT * FROM ticket_lines WHERE ticket_id = ? ORDER BY id", (t["id"],)):
        with st.chat_message("user" if x["by"] == "customer" else "assistant", avatar="🙂" if x["by"] == "customer" else "🧑"):
            st.text(x["text"])
    seen, shown = support.last(con, t["id"])["id"], st.session_state.get("shown")
    draft = con.execute("SELECT * FROM drafts WHERE ticket_id = ? AND line_id = ?", (t["id"], support.last(con, t["id"])["id"])).fetchone()
    warn = json.loads(draft["warnings"]) if draft else []
    for w in warn:
        st.warning(w, icon="⚠️")
    if draft:
        for title, text in json.loads(draft["used"]):
            st.caption(f"📄 From your documents · {title}")
            st.text(text)
    with st.form(f"answer-{t['id']}"):
        words = st.text_area("Your answer" if not draft else "Draft of the AI. Read it, change it", draft["text"] if draft else "", height=170, max_chars=3000, key=f"words-{t['id']}-{draft['line_id'] if draft else 0}")
        sure = st.checkbox("I have checked every ⚠️ point") if warn else True
        if t["channel"] == "whatsapp":
            st.caption("This customer wrote on WhatsApp. Copy the text and send it from the WhatsApp desk.")
        if st.form_submit_button("Send", type="primary", disabled=t["channel"] == "whatsapp"):
            if not sure and (points := support.check_again(con, t["id"], words)):
                st.error("Still to check:\n\n" + "\n\n".join(points))
            elif bad := support.answer(con, t["id"], words, seen=shown[1] if shown and shown[0] == t["id"] else seen):
                st.error(bad)
            else:
                st.session_state.done = f"Sent to {t['name']}." if post.settings() else f"Practice: the answer to {t['name']} lies in the folder outbox."
                st.rerun()
    st.session_state.shown = (t["id"], seen)                   # what the person can read now. Send compares it with the newest mail
    if st.button("Close without an answer"):
        support.close(con, t["id"])
        st.rerun()
con.close()
