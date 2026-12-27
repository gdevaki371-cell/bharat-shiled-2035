import streamlit as st
import pandas as pd
import time
from backend.simulator import generate_sensor_data
from backend.analytics import analyse_event

st.title("🔴 LIVE SIMULATION FEED")

if "live_events" not in st.session_state:
    st.session_state.live_events = []

live = st.toggle("▶ START LIVE FEED")

if st.button("Clear Feed"):
    st.session_state.live_events = []

if live:
    data = generate_sensor_data()
    data.update(analyse_event(data["event"]))
    st.session_state.live_events.append(data)
    st.success(f"New Event: {data['event']} | {data['priority']}")

if st.session_state.live_events:
    df = pd.DataFrame(st.session_state.live_events)
    st.metric("Total Live Events", len(df))
    st.dataframe(df.tail(10), use_container_width=True)
    st.line_chart(df[["temperature", "humidity"]])
else:
    st.info("Turn ON the live feed to start.")

if live:
    time.sleep(3)
    st.rerun()