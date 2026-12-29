"""The desk of the owner:  streamlit run desk.py --server.address localhost
It shows customer data, so it opens only on this computer."""
from datetime import date

import streamlit as st

import brief
import crm
import shop

st.set_page_config(page_title="Mini CRM", page_icon="🚆", layout="wide")
if st.get_option("server.address") not in ("localhost", "127.0.0.1"):
    st.error("This page shows customer data. Start it only for this computer:  streamlit run desk.py --server.address localhost")
    st.stop()

con, now = crm.connect(), date.today()
KIND = {"enquiry": "✉️ wrote", "talk": "📞 talk", "deal": "🚩 deal", "mail": "📤 mail", "permission": "✅ permission", "sorted": "🤖 sorted", "done": "☑️ done"}


def day(iso):
    d = (date.fromisoformat(iso[:10]) - now).days
    return {0: "today", 1: "tomorrow", -1: "yesterday"}.get(d, f"{-d} days ago" if d < 0 else f"in {d} days")


def show(customer):
    st.session_state.card = customer


def link(what, a, b):
    c = crm.connect()
    (crm.join if what == "join" else crm.different)(c, a, b)
    c.close()


def apart(customer):
    c = crm.connect()
    crm.separate(c, customer)
    c.close()


def save(work):
    """Do it, or show the reason in plain words. Nothing is saved halfway."""
    try:
        work()
    except ValueError as x:
        st.error(str(x))
    else:
        st.rerun()


n = crm.numbers(con)
st.title(f"Mini CRM · {shop.SHOP}")
box = st.columns(4)
box[0].metric("To do today", len(crm.today(con)), f"{n['late']} late" if n["late"] else None, delta_color="inverse")
box[1].metric("Open deals", sum(n["stages"][s][0] for s in crm.OPEN))
box[2].metric("Prices given", crm.rupees(n["stages"]["price"][1]))
box[3].metric("Sold this month", crm.rupees(n["month"][1]))
left, right = st.columns([2, 3], gap="large")

with left:
    work, people, same = st.tabs(["Today", "People", "Same person?"])
    with work:
        for d in crm.today(con):
            with st.container(border=True):
                a, b = st.columns([3, 1])
                a.text(d["next_step"])
                a.caption(("🔴 " if d["next_on"] < str(now) else "🟢 ") + day(d["next_on"]))
                a.text(f"{d['name']} · {crm.rupees(d['value'])}")          # text, so nothing that a stranger typed can run here
                b.button("Open", key=f"t{d['id']}", on_click=show, args=(d["customer_id"],))
        for e in crm.waiting(con):
            with st.container(border=True):
                a, b = st.columns([3, 1])
                a.text(e["message"])
                a.caption("⚪ new enquiry, no deal yet")
                a.text(e["name"])
                b.button("Open", key=f"e{e['id']}", on_click=show, args=(e["customer_id"],))
    with people:
        for c in crm.find(con, st.text_input("Search by name, phone or email")):
            st.button(f"{c['name']} · {c['phone'] or c['email']}", key=f"p{c['id']}", on_click=show, args=(c["id"],), width="stretch")
        with st.form("add", clear_on_submit=False):
            st.markdown("**Add a customer by hand**")
            name, tel, mail = st.text_input("Name"), st.text_input("Mobile number"), st.text_input("Email")
            what, step, on = st.text_input("What does the customer want?"), st.text_input("Next step"), st.date_input("On", crm.in_days(1))
            if st.form_submit_button("Add"):
                save(lambda: show(crm.add(con, name, tel, mail, what, step, on)))
    with same:
        pairs = crm.maybe_same(con)
        for a, b, why in pairs:
            with st.container(border=True):
                st.caption(f"The same {why}. Ask the customer when you are not sure.")
                for x in (a, b):
                    r = con.execute("SELECT * FROM customers WHERE id = ?", (x,)).fetchone()
                    st.text(f"{r['name']} · {r['phone'] or 'no phone'} · {r['email'] or 'no email'}")
                x, y = st.columns(2)
                x.button("One person: join", key=f"j{a}-{b}", on_click=link, args=("join", a, b))
                y.button("Two people", key=f"d{a}-{b}", on_click=link, args=("different", a, b))
        if not pairs:
            st.info("No pairs to check.")
    if st.button("Save a copy of shop.db"):
        st.success(f"Saved: backup/{crm.backup(con).name}")

with right:
    if "card" not in st.session_state:
        st.info("Open a customer on the left.")
        st.stop()
    ids = crm.cards(con, st.session_state.card)
    all_ = [con.execute("SELECT * FROM customers WHERE id = ?", (i,)).fetchone() for i in ids]
    st.header(all_[0]["name"], divider="gray")
    for i, r in enumerate(all_):
        a, b = st.columns([4, 1])
        a.text(" · ".join(x for x in (r["name"], r["phone"], r["email"]) if x))
        if i:
            b.button("Separate", key=f"s{r['id']}", on_click=apart, args=(r["id"],))

    if st.button("🤖 Three notes before the call"):
        try:
            with st.spinner("The AI on this computer is reading …"):
                for x in brief.before_call(con, ids[0]):
                    st.text(f"{day(x['at'])}: {x['note']}")
            st.caption("The AI only chose the notes. The words are yours. It can miss one: the whole story is below.")
        except Exception as x:                                          # no AI, no problem: the story is right below
            st.warning(f"The AI did not answer ({type(x).__name__}). The whole story is below.")
    st.subheader("The whole story")
    with st.container(height=300):
        for s in crm.story(con, ids[0]):
            a, b = st.columns([1, 4])
            a.caption(day(s["at"]))
            b.text(f"{KIND.get(s['kind'], s['kind'])}: {s['note']}")

    for e in [e for e in crm.waiting(con) if e["customer_id"] in ids]:
        with st.form(f"new{e['id']}"):
            st.text(f"New enquiry: {e['message']}")
            what = st.text_input("What does the customer want?", e["message"][:200])
            a, b = st.columns(2)
            step, on = a.text_input("Next step", "Call"), b.date_input("On", now)
            a, b = st.columns(2)
            if a.form_submit_button("Start a deal"):
                save(lambda: crm.start(con, e["customer_id"], what, step, on, enquiry=e["id"]))
            if b.form_submit_button("Only a question: answered"):
                save(lambda: crm.answered(con, e["id"]))

    for d in crm.deals(con, ids[0]):
        if d["stage"] not in crm.OPEN:
            st.text(f"{'🏁' if d['stage'] == 'won' else '⏸️'} {crm.STAGES[d['stage']]}: {d['what']} · {crm.rupees(d['value']) if d['stage'] == 'won' else d['why']}")
            continue
        with st.form(f"deal{d['id']}"):
            st.text(f"{d['what']} · {crm.STAGES[d['stage']]} · {crm.rupees(d['value'])}")
            st.text(f"Next: {d['next_step']}, {day(d['next_on'])}")
            said = st.text_area("What was said?", height=80)
            stage = st.segmented_control("Where does it stand?", list(crm.STAGES), default=d["stage"], format_func=crm.STAGES.get)
            a, b, c = st.columns([2, 1, 1])
            step, on, price = a.text_input("Next step"), b.date_input("On", crm.in_days(2)), c.text_input("Price in rupees")
            why = st.text_input("Not now? Why?")
            if st.form_submit_button("Save the talk"):
                save(lambda: crm.talked(con, d["id"], said, stage, step, on, crm.paise(price), why))

con.close()
