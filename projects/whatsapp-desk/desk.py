"""The desk of the owner:  streamlit run desk.py --server.address localhost
Here a person answers what the bot must not answer."""
import io
import math
import struct
import wave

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


@st.cache_data
def ding():
    """The bell: one second of sound, made with a little maths."""
    rate, f = 22050, io.BytesIO()
    with wave.open(f, "wb") as w:
        w.setparams((1, 2, rate, 0, "NONE", ""))
        w.writeframes(b"".join(struct.pack("<h", int(12000 * math.exp(-4 * i / rate) * math.sin(2 * math.pi * 1320 * i / rate))) for i in range(rate)))
    return f.getvalue()


def mode(chat, to):
    c = bot.connect()
    with c:
        c.execute("UPDATE chats SET mode = ? WHERE id = ? AND mode != 'stop'", (to, chat))
    c.close()


st.title(f"WhatsApp desk · {shop.SHOP}")
if not send:
    st.info("Practice: no Meta account is set in this window, so nothing can be sent from here.")
left, right = st.columns([2, 3], gap="large")


@st.fragment(run_every="5s")                                   # looks again every 5 seconds, and your half-written answer stays
def overview():
    c2 = bot.connect()
    chats = c2.execute("""SELECT h.*, c.name, (SELECT text FROM chat_lines WHERE chat_id = h.id AND by = 'customer' ORDER BY id DESC LIMIT 1) AS last
                          FROM chats h JOIN customers c ON c.id = h.customer_id ORDER BY (mode = 'person') DESC, last_in DESC LIMIT 100""").fetchall()
    waiting = {c["id"]: c["name"] for c in chats if c["mode"] == "person"}
    fresh = set(waiting) - st.session_state.get("rung", set())
    st.session_state.rung = set(waiting)
    if fresh:
        st.toast("🔔 " + ", ".join(waiting[i] for i in fresh))
        st.audio(ding(), format="audio/wav", autoplay=True)
    st.metric("Waiting for a person", len(waiting))
    st.metric("Replies this month", f"{bot.sent_this_month(c2)} of 1,000 free", f"the bot stops at {bot.MONTH_CAP}", delta_color="off")
    for c in chats:
        with st.container(border=True):
            a, b = st.columns([3, 1])
            a.text({"person": "🔔 ", "bot": "🤖 ", "stop": "⛔ "}[c["mode"]] + c["name"])
            a.text((c["last"] or "")[:80])
            if b.button("Open", key=f"c{c['id']}"):
                st.session_state.chat = c["id"]
                st.rerun()
    c2.close()


@st.fragment(run_every="5s")
def lines(chat):
    c2 = bot.connect()
    with st.container(height=380):
        for x in c2.execute("SELECT * FROM chat_lines WHERE chat_id = ? ORDER BY id", (chat,)):
            with st.chat_message("user" if x["by"] == "customer" else "assistant", avatar={"customer": "🙂", "bot": "🤖", "person": "🧑"}[x["by"]]):
                st.text(x["text"] + {"failed": " ⚠️ not sent", "sending": " ⏳ maybe sent"}.get(x["status"], ""))
    c2.close()


with left:
    overview()
with right:
    c = con.execute("SELECT h.*, c.name FROM chats h JOIN customers c ON c.id = h.customer_id WHERE h.id = ?", (st.session_state.get("chat"),)).fetchone()
    if not c:
        st.info("Open a chat on the left.")
        st.stop()
    hours = bot.left(c).total_seconds() / 3600
    st.text(f"{c['name']} · {c['number'] or 'no number, only a username'} · " + (f"{hours:.0f} hours left to answer freely" if hours else "24 hours are over: only an approved template"))
    lines(c["id"])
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
