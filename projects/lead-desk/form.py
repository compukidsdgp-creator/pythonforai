"""The page for the customer:  streamlit run form.py
One form, many links: add ?from=instagram to the address, and the enquiry remembers where it came from."""
import streamlit as st

import leads
import shop

st.set_page_config(page_title=f"Ask {shop.SHOP}", page_icon="⚓", layout="centered")
st.title(shop.SHOP)
if st.session_state.get("thanks"):
    st.success("We have your enquiry. A person from the shop will contact you by the next working day.")
    if st.session_state.thanks == "mail":
        st.write("We have also sent you an email.")
    st.stop()
st.write("Tell us what you need. We answer by the next working day.")
source = st.query_params.get("from", "website")
with st.form("ask"):
    name = st.text_input("Your name", max_chars=60)
    tel = st.text_input("Mobile number", max_chars=20)
    email = st.text_input("Email (for an instant reply)", max_chars=100)
    message = st.text_area("What do you need?", max_chars=1000, placeholder="For example: 5 cotton kurtas for a wedding on 20 February")
    permission = st.checkbox(leads.PERMISSION)
    sent = st.form_submit_button("Send", type="primary")
if sent:
    bad = leads.check(name, tel, email, message, permission)
    for b in bad:
        st.error(b)
    if not bad:
        con = leads.connect()
        _, said, _ = leads.receive(con, name, tel, email, message, source)
        con.close()
        st.session_state.thanks = "mail" if said == "sent" else "yes"
        st.rerun()
