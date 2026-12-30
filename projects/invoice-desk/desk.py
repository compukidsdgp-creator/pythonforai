"""The desk:  streamlit run desk.py --server.address localhost"""
from datetime import date

import pypdfium2
import streamlit as st

import invoice
import pdf
import post
import shop

st.set_page_config(page_title="Invoice desk", page_icon="🧾", layout="wide")
if st.get_option("server.address") not in ("localhost", "127.0.0.1"):
    st.error("This page shows customer data. Start it only for this computer:  streamlit run desk.py --server.address localhost")
    st.stop()
if bad := invoice.settings_ok():
    st.error(bad)
    st.stop()
con, S, m = invoice.connect(), st.session_state, invoice.money
st.subheader(f"Invoice desk · {shop.SHOP}")
if not post.settings():
    st.caption("Practice: no mailbox is connected. PDFs and mails go into the folder outbox, nothing is sent.")
if S.get("done"):
    st.success(S.pop("done"))
page = st.segmented_control("Page", ["Orders", "Invoices"], default="Orders", key="page", label_visibility="collapsed") or "Orders"
picture = lambda data: pypdfium2.PdfDocument(data)[0].render(scale=1.6).to_pil()


def tell(bad, good):
    if bad:
        S.wrong = bad
    else:
        S.done = good if post.settings() else good.replace("sent to", "lies in the folder outbox for")
    st.rerun()


if S.get("wrong"):
    st.error(S.pop("wrong"))

if page == "Orders":
    left, right = st.columns([1, 3], gap="large")
    all_ = invoice.waiting(con)
    with left:
        for o in all_:
            if st.button(f"{o['name']} · {m(o['total'])}", key=f"o{o['id']}", width="stretch"):
                S.order = o["id"]
        if not all_:
            st.info("Every order has its invoice.")
    with right:
        o = next((o for o in all_ if o["id"] == S.get("order")), None)
        if not o:
            st.info("Open an order on the left.")
            st.stop()
        st.markdown(f"**{o['number']} · {o['name']}** · {o['what']}")
        a, b = st.columns(2)
        names = list(invoice.STATES)
        state = a.selectbox("State where the goods go", names, names.index(shop.CLIENT["state"]), key=f"s{o['id']}")
        number = b.text_input("GST number of the customer, if he has one", key=f"g{o['id']}", max_chars=20)
        address = st.text_input("Address of the customer", key=f"a{o['id']}", max_chars=200)
        try:
            rows = invoice.lines(con, o["id"])
        except (ValueError, OSError) as x:
            st.error(str(x))
            st.stop()
        groups, total = invoice.calc(rows, state == shop.CLIENT["state"])
        tax = shop.CLIENT["gst"] == "regular"
        st.table([{"Product": r["product"], "Details": r["detail"], **({"HSN": r["hsn"]} if tax else {}), "Pieces": r["qty"], "Price": m(r["price"]), "Value": m(r["taxable"]), **({"GST": invoice.percent(r["rate"])} if tax else {})} for r in rows])
        for g in groups if tax else []:
            st.markdown(f"{m(g['taxable'])} at {invoice.percent(g['rate'])}:  " + (f"CGST {m(g['cgst'])} + SGST {m(g['sgst'])}" if state == shop.CLIENT["state"] else f"IGST {m(g['igst'])}"))
        st.markdown(f"**Total {m(total)}**")
        bad = invoice.problems(state, address, number, rows, o["name"])
        if number[:2].isdigit() and number[:2] != invoice.STATES[state]:
            st.info("The GST number belongs to another state than the goods. That is possible, but look again.")
        for x in bad:
            st.warning(x, icon="⚠️")
        if st.button(f"Make the {invoice.KINDS[shop.CLIENT['gst']].lower()}", type="primary", disabled=bool(bad)):
            try:
                i, _ = invoice.make(con, o["id"], state, address, number)
                S.open, S.done = i, f"{invoice.get(con, i)['number']} is made. It cannot be changed any more. Look at it on the page Invoices."
            except ValueError as x:
                S.wrong = str(x)
            st.rerun()

else:
    all_ = con.execute("SELECT * FROM invoices ORDER BY id DESC").fetchall()
    if not all_:
        st.info("No invoice yet.")
        st.stop()
    left, right = st.columns([1, 3], gap="large")
    with left:
        for x in all_:
            if st.button(f"{ {'open': '🟡', 'paid': '✅', 'cancelled': '⛔'}[x['status']]} {x['number']} · {x['buyer'].split()[0]}", key=f"i{x['id']}", width="stretch"):
                S.open = x["id"]
        month = st.selectbox("Month", sorted({x["day"][:7] for x in all_}, reverse=True))
        st.download_button("List for the accountant", invoice.month_csv(con, month).encode("utf-8"), f"invoices-{month}.csv", "text/csv", width="stretch")
    with right:
        d = invoice.get(con, S.get("open") or all_[0]["id"])
        st.markdown(f"**{d['number']} · {d['buyer']}** · total {m(d['total'])} · " + {"open": f"**still open {m(d['rest'])}**", "paid": "**paid ✅**", "cancelled": f"cancelled: {d['reason']}"}[d["status"]])
        data = pdf.make(d)
        a, b, c = st.columns(3)
        a.download_button("Save the PDF", data, d["number"].replace("/", "-") + ".pdf", "application/pdf", width="stretch")
        if d["status"] != "cancelled" and b.button("Send again" if d["sent"] else "Send by email", type="secondary" if d["sent"] else "primary", width="stretch"):
            tell(invoice.send(con, d["id"], data, d["number"], *invoice.letter(d), post.send), f"{d['number']} sent to {d['buyer']}.")
        if d["status"] == "open" and not d["paid"] and not d["sent"]:
            with c.popover("Cancel it", width="stretch"):
                why = st.text_input("Why?", key=f"w{d['id']}", max_chars=120)
                if st.button("Cancel this invoice", disabled=len(why.strip()) < 5):
                    invoice.cancel(con, d["id"], why)
                    S.done = f"{d['number']} is cancelled. The number stays in the list, and the order can get a new invoice."
                    st.rerun()
        if d["status"] == "open":
            with st.form(f"p{d['id']}{len(d['payments'])}", border=True):
                a, b, c, e = st.columns([2, 2, 3, 2], vertical_alignment="bottom")
                amount, how, ref = a.text_input("Money came in: rupees", f"{d['rest'] / 100:.2f}"), b.selectbox("How", ["UPI", "Cash", "Bank", "Card"]), c.text_input("Reference")
                if e.form_submit_button("Write it down", type="primary", width="stretch"):
                    try:
                        invoice.pay(con, d["id"], invoice.paise(amount), how, ref)
                        S.done = "The payment is written down, and the receipt is ready."
                    except ValueError as x:
                        S.wrong = str(x)
                    st.rerun()
        for p in d["payments"]:
            if p["reason"]:
                st.caption(f"⛔ {p['number']} · {m(p['amount'])} · cancelled: {p['reason']}")
                continue
            a, b, c, e = st.columns([5, 2, 2, 2], vertical_alignment="center")
            a.markdown(f"{p['number']} · **{m(p['amount'])}** · {p['how']} {p['ref']} · {invoice.day(p['day'])}")
            r = pdf.receipt(d, p)
            b.download_button("Save", r, p["number"].replace("/", "-") + ".pdf", "application/pdf", key=f"r{p['id']}", width="stretch")
            if c.button("Send", key=f"m{p['id']}", width="stretch"):
                tell(invoice.send(con, d["id"], r, p["number"], f"Receipt {p['number']} from {shop.SHOP}", f"Hello {d['buyer'].split()[0]},\n\nthank you, {m(p['amount'])} has arrived. The receipt is attached.\n\n{shop.CLIENT.get('sign', shop.SHOP)}", post.send), f"{p['number']} sent to {d['buyer']}.")
            with e.popover("Typed wrong", width="stretch"):
                why = st.text_input("Why?", key=f"u{p['id']}", max_chars=120)
                if st.button("Cancel this receipt", key=f"v{p['id']}", disabled=len(why.strip()) < 5):
                    invoice.unpay(con, p["id"], why)
                    st.rerun()
        st.image(picture(data), width="stretch")
con.close()
