"""The page, ready to use:  streamlit run page.py
It asks YOUR functions in my_quote.py: quote(items) for the sums and, as soon as you have written it, doubts(items, message) for the warnings."""
import importlib
import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ai  # noqa: E402
import my_quote  # noqa: E402
import orders  # noqa: E402
import paper  # noqa: E402

importlib.reload(my_quote)                                     # you saved a change? It counts at once
S = st.session_state
st.markdown("<style>.block-container{padding-top:2.2rem}</style>", unsafe_allow_html=True)
st.title("Quotation desk")
name = st.text_input("Customer")
message = st.text_area("What did the customer write?")
if st.button("Read the message") and message.strip():
    S.lines, S.text = ai.read(message), message
    S.other, S.turn = list(ai.other), S.get("turn", 0) + 1
if S.get("text") and S.text == message:
    table = st.data_editor([dict(product=p, size=s, pieces=n) for p, s, n in S.lines] or [dict(product="", size="", pieces=0)], num_rows="dynamic", key=f"t{S.turn}", use_container_width=True)
    items = [(r["product"], r["size"] or "", int(r["pieces"])) for r in table if r.get("product") in my_quote.PRICES and r.get("pieces")]
    for x in S.other:
        st.warning(f"Not in your price list: {x}")
    for x in my_quote.doubts(items, message) if hasattr(my_quote, "doubts") else []:
        st.error(x)
    if items:
        rows, total = my_quote.quote(items)
        st.table([dict(zip(("Product", "Size", "Pieces", "Each", "Amount"), map(str, r))) for r in rows])
        st.header(f"Total {paper.rupees(total)}")
        a, b = st.columns(2)
        a.download_button("PDF for the customer", paper.make(name, rows, total), f"quotation {name}.pdf".replace("/", " "), "application/pdf", use_container_width=True)
        if b.button("The customer said yes", type="primary", use_container_width=True):
            orders.add(name, rows, total)
            S.text = ""
            st.rerun()
if book := orders.every():
    st.subheader("Orders")
    for n, who, what, total, step in book:
        x, y = st.columns([4, 1])
        x.markdown(f"**{n}. {who}**, {what}, {paper.rupees(total)}")
        if y.button(step, key=f"o{n}"):
            orders.forward(n)
            st.rerun()
