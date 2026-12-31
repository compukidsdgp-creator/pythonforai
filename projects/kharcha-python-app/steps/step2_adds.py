import streamlit as st

st.title("My expenses")
amount = st.number_input("Amount", 0)

items = []
if st.button("Add"):
    items.append(amount)

st.metric("Total", sum(items))
