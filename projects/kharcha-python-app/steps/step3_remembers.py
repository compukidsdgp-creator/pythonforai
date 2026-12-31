import streamlit as st

st.title("My expenses")
amount = st.number_input("Amount", 0)

if "items" not in st.session_state:
    st.session_state["items"] = []
items = st.session_state["items"]
if st.button("Add"):
    items.append(amount)

st.metric("Total", sum(items))
