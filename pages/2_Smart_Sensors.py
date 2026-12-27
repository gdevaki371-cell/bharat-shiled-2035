import streamlit as st
import random

st.title("📡 SMART SENSOR CENTER")
st.write("Simulated sensor monitoring information.")

sensors = {
    "Environmental Sensor": random.choice(["ONLINE", "OFFLINE"]),
    "Temperature Sensor": random.choice(["ONLINE", "ONLINE", "MAINTENANCE"]),
    "System Monitor": "ONLINE"
}

for sensor, status in sensors.items():
    st.write(sensor)
    if status == "ONLINE":
        st.success(status)
    else:
        st.warning(status)