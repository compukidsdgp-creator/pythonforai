"""The page for the owner:  streamlit run board.py --server.port 8502 --server.address localhost
It shows customer data, so it opens only on this computer."""
from datetime import date

import streamlit as st

import leads
import shop

st.set_page_config(page_title="Lead desk", page_icon="⚓", layout="wide")
if st.get_option("server.address") not in ("localhost", "127.0.0.1"):
    st.error("This page shows customer data. Start it only for this computer:  streamlit run board.py --server.port 8502 --server.address localhost")
    st.stop()


def change(what, enquiry, key=None):
    """Runs at the moment of the click, so no choice gets lost while the AI is sorting."""
    c = leads.connect()
    value = st.session_state.get(key)
    if what == "heat" and value:
        leads.set_heat(c, enquiry, value, "person")
    elif what == "day" and value:
        leads.follow_up(c, enquiry, value)
    elif what == "done":
        leads.done(c, enquiry, "contacted")
    c.close()


con = leads.connect()
rows, today = leads.board(con), date.today()


@st.fragment(run_every="5s")                                   # a new enquiry, or a new answer of the AI? Then show the page again
def watch(shown):
    c2 = leads.connect()
    if shown != [(e["id"], e["heat"], e["reply"]) for e in leads.board(c2)]:
        c2.close()
        st.rerun()
    c2.close()


watch([(e["id"], e["heat"], e["reply"]) for e in rows])
if any(e["heat"] == "new" and not e["heat_by"] for e in rows) and not leads.busy.locked():
    leads.sort_later()
st.title(f"Lead desk · {shop.SHOP}")
a, b, c = st.columns(3)
a.metric("Open", len(rows))
b.metric("Hot", sum(e["heat"] == "hot" for e in rows))
c.metric("Follow up today", len(leads.due(con)))
ICON = {"new": "⚪ New", "hot": "🔴 Hot", "warm": "🟠 Warm", "cold": "🔵 Cold"}
left, right = st.columns([3, 2], gap="large")
with left:
    for e in rows:
        with st.container(border=True):
            x, y = st.columns([3, 2])
            x.markdown(f"**{ICON[e['heat']]}**")
            x.text(e["message"])                                # text, so nothing that a stranger types can run here
            x.text(f"{e['name']} · {e['phone'] or ''} {e['email'] or ''}")
            x.text(f"From {leads.SOURCES[e['source']]}" + (f" · AI: {e['why']}" if e["heat_by"] == "ai" and e["why"] else " · your choice" if e["heat_by"] == "person" else ""))
            if e["reply"] == "failed":
                x.warning("The instant reply did not go out. Please write or call.")
            h, d = f"h{e['id']}{e['heat']}", f"d{e['id']}{e['follow_up']}"
            y.segmented_control("Heat", ["hot", "warm", "cold"], default=e["heat"] if e["heat"] != "new" else None, format_func=str.title, key=h, on_change=change, args=("heat", e["id"], h))
            y.date_input("Follow up on", date.fromisoformat(e["follow_up"]), key=d, on_change=change, args=("day", e["id"], d))
            y.button("Done", key=f"x{e['id']}", on_click=change, args=("done", e["id"]))
    if not rows:
        st.info("No open enquiries.")
with right:
    st.subheader("Where do they come from?")
    s = leads.by_source(con)
    if s:
        st.bar_chart([{"Source": k, "Enquiries": n, "Which": w} for k, (all_, hot) in s.items() for n, w in ((hot, "hot"), (all_ - hot, "others"))], x="Source", y="Enquiries", color="Which", horizontal=True)
con.close()
