import streamlit as st

st.title("My expenses")
what = st.text_input("What for?")
amount = st.number_input("Amount", 0)

if "items" not in st.session_state:
    st.session_state["items"] = []
items = st.session_state["items"]
if st.button("Add"):
    items.append({"What": what, "Rs": amount})

total = sum(x["Rs"] for x in items)
st.metric("Total", total)
if items:
    st.bar_chart(items, x="What", y="Rs")
