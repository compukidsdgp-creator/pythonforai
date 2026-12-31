import streamlit as st

st.title("My expenses")
what = st.text_input("What for?")
amount = st.number_input("Amount", 0)

if "items" not in st.session_state:
    st.session_state["items"] = []
items = st.session_state["items"]
if st.button("Add"):
    items.append({"What": what, "Rs": amount})
if st.button("Undo") and items:
    items.pop()

total = sum(x["Rs"] for x in items)
st.metric("Total", total)
if items:
    st.bar_chart(items, x="What", y="Rs")

limit = st.slider("My limit", 100, 5000, 1000)
if total > limit:
    st.error("Over your limit!")
