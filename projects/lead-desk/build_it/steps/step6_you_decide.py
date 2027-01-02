import csv
import streamlit as st
import ai

st.title("Who comes first?")
people = list(csv.reader(open("enquiries.csv", encoding="utf-8")))

for heat in ["hot", "warm", "cold"]:
    st.header(heat)
    for i, (name, need) in enumerate(people):
        if ai.sort(need) == heat:
            st.write(f"**{name}**: {need}")
            if heat != "cold" and st.button("Not a buyer", key=i):
                ai.decide(need, "cold")
                st.rerun()
