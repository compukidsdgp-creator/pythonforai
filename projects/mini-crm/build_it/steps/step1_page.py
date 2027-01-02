import streamlit as st

st.title("My customers")
name = st.text_input("Name")
what = st.text_input("What do they want?")
if st.button("Save"):
    st.write(f"**{name}**: {what}")
