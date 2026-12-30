"""The desk:  streamlit run desk.py --server.address localhost"""
import json
from datetime import date

import pypdfium2
import requests
import streamlit as st

import pdf
import post
import quote
import shop

st.set_page_config(page_title="Quotation desk", page_icon="🧾", layout="wide")
if st.get_option("server.address") not in ("localhost", "127.0.0.1"):
    st.error("This page shows customer data. Start it only for this computer:  streamlit run desk.py --server.address localhost")
    st.stop()
try:
    NAMES = list(quote.price_list())
except (ValueError, OSError) as x:
    st.error(str(x))
    st.stop()

con, S = quote.connect(), st.session_state
st.subheader(f"Quotation desk · {shop.SHOP}")
if not post.settings():
    st.caption("Practice: no mailbox is connected. PDFs and mails go into the folder outbox, nothing is sent.")
if S.get("done"):
    st.success(S.pop("done"))
page = st.segmented_control("Page", ["Drafts", "Sent", "Orders"], default="Drafts", key="page", label_visibility="collapsed") or "Drafts"
S.setdefault("n", 0)


def open_(q):
    """Opens a draft with fresh fields. What was changed before is already saved."""
    S.q, S.n = q, S.n + 1
    S.pop("base", None)
    S.pop("show", None)


few = lambda status: con.execute("SELECT q.*, c.name FROM quotations q JOIN customers c ON c.id = q.customer_id WHERE q.status = ? ORDER BY q.id", (status,)).fetchall()


@st.cache_data(max_entries=20)
def picture(data):
    return pypdfium2.PdfDocument(data)[0].render(scale=1.6).to_pil()


if page == "Drafts":
    left, right = st.columns([1, 3], gap="large")
    with left:
        for d in few("draft"):
            if st.button(f"{d['number']} · {d['name']}", key=f"d{d['id']}", width="stretch"):
                open_(d["id"])
        k = S.setdefault("form", 0)
        with st.expander("New request"), st.form(f"new{k}"):
            name, mail, text = st.text_input("Name", max_chars=60, key=f"name{k}"), st.text_input("Email", key=f"mail{k}"), st.text_area("What the customer wrote", max_chars=4000, key=f"text{k}")
            if st.form_submit_button("Read it"):
                if not name.strip() or not shop.email(mail) or not text.strip():
                    st.error("Name, a right email address and the message are needed.")
                else:
                    with st.spinner("The AI reads. Up to a minute."):
                        try:
                            items, when, bad = quote.check(quote.ask(text, NAMES), text)
                        except (requests.RequestException, KeyError, ValueError):
                            items, when, bad = [], "", ["No AI. Is Ollama running? Fill in the table yourself."]
                    open_(quote.draft(con, name.strip(), shop.email(mail), None, text.strip(), items, when, bad))
                    S.form += 1
                    st.rerun()
    with right:
        now = con.execute("SELECT id FROM quotations WHERE id = ? AND status = 'draft'", (S.get("q"),)).fetchone()
        if not now:
            st.info("Open a draft on the left.")
            st.stop()
        try:
            d = quote.get(con, S.q)
        except ValueError as x:
            st.error(str(x))
            st.stop()
        base, key = S.setdefault("base", d), f"{d['id']}_{S.n}"
        st.markdown(f"**{d['number']} · {d['name']}**")
        with st.chat_message("user", avatar="🙂"):
            st.text(d["request"])
        warn = json.loads(d["warnings"])
        for w in warn:
            st.warning(w, icon="⚠️")
        table = st.data_editor([{"Product": r["product"], "Details": r["detail"], "Pieces": r["qty"]} for r in base["rows"]] or [{"Product": NAMES[0], "Details": "", "Pieces": 1}], num_rows="dynamic", width="stretch", key=f"t{key}",
                               column_config={"Product": st.column_config.SelectboxColumn(options=NAMES, required=True), "Pieces": st.column_config.NumberColumn(min_value=1, max_value=99999, step=1, required=True)})
        a, b = st.columns(2)
        when = a.text_input("Needed", base["needed_by"], key=f"w{key}", max_chars=80)
        less = b.number_input("Discount in rupees", 0, 10_000_000, base["discount"] // 100, key=f"l{key}")
        items = [{"product": r["Product"], "detail": (r.get("Details") or "").strip()[:80], "qty": int(r["Pieces"])} for r in table if r.get("Product") and r.get("Pieces")]
        try:
            rows, goods, delivery, total = quote.calc(items, less * 100)
        except ValueError as x:
            st.error(str(x))
            st.stop()
        if items and not quote.same(d, items, when.strip(), less * 100):
            quote.change(con, d["id"], items, when.strip(), less * 100)      # every change is saved at once
            S.pop("show", None)                                              # and the old picture of the PDF disappears
        st.table([{"Product": r["product"], "Details": r["detail"], "Pieces": r["qty"], "Price": quote.money(r["price"]), "Amount": quote.money(r["amount"])} for r in rows])
        st.markdown(f"Delivery {quote.money(delivery) if delivery else 'free'} · **Total {quote.money(total)}**")
        sure = st.checkbox("I have checked every ⚠️ point", key=f"s{key}") if warn else True
        a, b = st.columns(2)
        if a.button("Show the PDF", disabled=not items):
            S.show = d["id"]
        if b.button("Send to the customer", type="primary", disabled=not sure or not items):
            if bad := quote.send(con, d["id"], pdf.make):
                st.error(bad)
            else:
                S.done = f"{d['number']} sent to {d['name']}." if post.settings() else f"Practice: {d['number']}.pdf lies in the folder outbox."
                st.rerun()
        if S.get("show") == d["id"]:
            try:
                st.image(picture(pdf.make(quote.get(con, d["id"]))), width="stretch")
            except ValueError as x:
                st.error(str(x))

elif page == "Sent":
    for d in few("sent") or [None]:
        if d is None:
            st.info("Nothing waits for an answer.")
            break
        old = d["valid_until"] < str(date.today())
        with st.container(border=True):
            a, b, c = st.columns([3, 2, 2], vertical_alignment="center")
            a.markdown(f"**{d['number']} · {d['name']}** · {quote.money(d['total'])}")
            a.caption(("🔴 not valid any more since " if old else "🟢 valid until ") + quote.day(d["valid_until"]))
            how = b.selectbox("How did the customer say yes?", ["by email", "on WhatsApp", "on the phone", "in the shop"], key=f"h{d['id']}")
            if c.button("Yes from the customer → order", key=f"y{d['id']}", type="primary", disabled=old, width="stretch"):
                o, new = quote.accept(con, d["id"], how)
                S.done = f"Order {con.execute('SELECT number FROM orders WHERE id = ?', (o,)).fetchone()[0]} is made from {d['number']}."
                st.rerun()
            if c.button("New version", key=f"v{d['id']}", width="stretch"):
                open_(quote.new_version(con, d["id"]))
                S.done = "The old one cannot be ordered any more. The new version lies in Drafts."
                st.rerun()

else:
    all_ = quote.orders(con)
    if not all_:
        st.info("No order yet.")
    for o in all_:
        with st.container(border=True):
            a, b, c = st.columns([4, 2, 2], vertical_alignment="center")
            a.markdown(f"**{o['number']} · {o['name']}** · {quote.money(o['total'])}")
            a.caption(f"{o['what']}" + (f" · needed: {o['needed_by']}" if o["needed_by"] else "") + f" · from {o['quotation']}")
            b.markdown({"new": "⚪ new", "in work": "🟡 in work", "ready": "🟢 ready", "delivered": "✅ delivered", "cancelled": "⛔ cancelled"}[o["status"]])
            if o["status"] in quote.STEPS[:3]:
                to = quote.STEPS[quote.STEPS.index(o["status"]) + 1]
                if c.button(f"→ {to}", key=f"n{o['id']}", width="stretch"):
                    quote.step(con, o["id"], to)
                    st.rerun()
con.close()
