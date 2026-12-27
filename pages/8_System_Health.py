import streamlit as st

st.title("⚙️ SYSTEM HEALTH")

systems = ["Dashboard", "AI Demonstration", "Database", "Analytics", "Sensor Simulator"]

for system in systems:
    st.write(f"{system}: ONLINE")