import streamlit as st

st.title("🧠 AI INTELLIGENCE CENTER")
st.write("This module demonstrates AI-based event classification using predefined sample scenarios.")

event = st.selectbox("Select a demonstration event", ["Normal Activity", "Environmental Change", "Sensor Maintenance", "Unusual Simulated Activity"])

if st.button("Analyse Event"):
    if event == "Normal Activity":
        st.success("Classification: NORMAL")
    elif event == "Environmental Change":
        st.info("Classification: ENVIRONMENTAL")
    elif event == "Sensor Maintenance":
        st.warning("Classification: MAINTENANCE")
    else:
        st.warning("Classification: REVIEW REQUIRED. Human verification is necessary.")