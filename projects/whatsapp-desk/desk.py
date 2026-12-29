"""The desk of the owner:  streamlit run desk.py --server.address localhost
Here a person answers what the bot must not answer."""
from datetime import datetime

import streamlit as st

import bot
import meta
import shop

st.set_page_config(page_title="WhatsApp desk", page_icon="🛎️", layout="wide")
if st.get_option("server.address") not in ("localhost", "127.0.0.1"):
    st.error("This page shows customer data. Start it only for this computer:  streamlit run desk.py --server.address localhost")
    st.stop()

con, turn = bot.connect(), st.session_state.get("turn", 0)
send = meta.send if not meta.missing() else None
chats = con.execute("SELECT h.*, c.name FROM chats h JOIN customers c ON c.id = h.customer_id ORDER BY (mode = 'person') DESC, last_in DESC").fetchall()


def show(chat):
    st.session_state.chat = chat


def mode(chat, to):
    c = bot.connect()
    with c:
        c.execute("UPDATE chats SET mode = ? WHERE id = ? AND mode != 'stop'", (to, chat))
    c.close()


st.title(f"WhatsApp desk · {shop.SHOP}")
box = st.columns(3)
box[0].metric("Waiting for a person", sum(c["mode"] == "person" for c in chats))
box[1].metric("Replies this month", f"{bot.sent_this_month(con)} of 1,000 free")
box[2].metric("Bot stops at", bot.MONTH_CAP)
if not send:
    st.info("Practice: no Meta account is set, so nothing can be sent from here.")
left, right = st.columns([2, 3], gap="large")
with left:
    for c in chats:
        with st.container(border=True):
            a, b = st.columns([3, 1])
            a.text({"person": "🔔 ", "bot": "🤖 ", "stop": "⛔ "}[c["mode"]] + c["name"])
            last = con.execute("SELECT text FROM chat_lines WHERE chat_id = ? AND by = 'customer' ORDER BY id DESC", (c["id"],)).fetchone()
            a.text(last["text"][:80] if last else "")
            b.button("Open", key=f"c{c['id']}", on_click=show, args=(c["id"],))
with right:
    c = next((c for c in chats if c["id"] == st.session_state.get("chat")), None)
    if not c:
        st.info("Open a chat on the left.")
        st.stop()
    hours = bot.left(c).total_seconds() / 3600
    st.text(f"{c['name']} · {c['number'] or 'no number, only a username'} · " + (f"{hours:.0f} hours left to answer freely" if hours else "24 hours are over: only an approved template"))
    with st.container(height=380):
        for x in con.execute("SELECT * FROM chat_lines WHERE chat_id = ? ORDER BY id", (c["id"],)):
            with st.chat_message("user" if x["by"] == "customer" else "assistant", avatar={"customer": "🙂", "bot": "🤖", "person": "🧑"}[x["by"]]):
                st.text(x["text"] + (" ⚠️ not sent" if x["status"] == "failed" else ""))
    if c["mode"] != "stop":
        with st.form(f"reply-{c['id']}-{turn}"):
            words = st.text_area("Your answer", max_chars=1000)
            if st.form_submit_button("Send", disabled=not send or not hours) and words.strip():
                with con:
                    con.execute("UPDATE chats SET mode = 'person' WHERE id = ? AND mode = 'bot'", (c["id"],))     # the bot keeps quiet while a person talks
                if bad := bot.say(con, c["id"], words.strip(), "person", send):
                    st.error(bad)
                else:
                    st.session_state.turn = turn + 1
                    st.rerun()
        if c["mode"] == "person":
            st.button("Finished: the bot may answer again", on_click=mode, args=(c["id"], "bot"))
con.close()
