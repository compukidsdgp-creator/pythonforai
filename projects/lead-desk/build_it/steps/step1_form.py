import streamlit as st

st.title("Demo Kapda Ghar")
name = st.text_input("Your name")
need = st.text_area("What do you need?")

if st.button("Send"):
    st.success(f"Thank you, {name}! We call you today.")
