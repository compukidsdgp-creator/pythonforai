"""The page for the owner:  streamlit run board.py --server.port 8502 --server.address localhost
It shows customer data, so it opens only on this computer."""
from datetime import date

import streamlit as st

import leads
import shop

st.set_page_config(page_title="Lead desk", page_icon="⚓", layout="wide")
con = leads.connect()
rows, today = leads.board(con), date.today()
if any(e["heat"] == "new" for e in rows) and not leads.busy.locked():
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
            x.caption(f"From {leads.SOURCES[e['source']]}" + (f" · AI: {e['why']}" if e["heat_by"] == "ai" and e["why"] else " · your choice" if e["heat_by"] == "person" else ""))
            if e["reply"] == "failed":
                x.warning("The instant reply did not go out. Please write or call.")
            pick = y.segmented_control("Heat", ["hot", "warm", "cold"], default=e["heat"] if e["heat"] != "new" else None, format_func=lambda h: ICON[h].split()[0], key=f"h{e['id']}{e['heat']}")
            if pick and pick != e["heat"]:
                leads.set_heat(con, e["id"], pick, "person")
                st.rerun()
            day = y.date_input("Follow up on", date.fromisoformat(e["follow_up"]), key=f"d{e['id']}{e['follow_up']}")
            if str(day) != e["follow_up"]:
                leads.follow_up(con, e["id"], day)
                st.rerun()
            if y.button("Done", key=f"x{e['id']}"):
                leads.done(con, e["id"], "contacted")
                st.rerun()
    if not rows:
        st.info("No open enquiries.")
with right:
    st.subheader("Where do they come from?")
    s = leads.by_source(con)
    if s:
        st.bar_chart([{"Source": k, "Enquiries": n, "Which": w} for k, (all_, hot) in s.items() for n, w in ((hot, "hot"), (all_ - hot, "others"))], x="Source", y="Enquiries", color="Which", horizontal=True)
con.close()
