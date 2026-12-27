import streamlit as st
import pandas as pd
import plotly.express as px
import random

st.title("🗺️ LIVE COMMAND MAP")
st.write("Simulated sensor locations - Educational Prototype Only")

points = pd.DataFrame({
    "zone": ["Kashmir Sector", "Punjab Sector", "Rajasthan Sector", "Gujarat Sector", "Assam Sector", "Arunachal Sector", "Sikkim Sector", "Ladakh Sector"],
    "lat": [34.08, 31.15, 27.02, 23.22, 26.20, 28.21, 27.53, 34.15],
    "lon": [74.79, 75.34, 74.21, 72.63, 92.93, 94.72, 88.51, 77.57],
    "status": [random.choice(["NORMAL", "NORMAL", "REVIEW", "MAINTENANCE"]) for _ in range(8)],
    "temperature": [random.randint(5, 42) for _ in range(8)]
})

if st.button("🔄 Refresh Map"):
    st.rerun()

fig = px.scatter_map(points, lat="lat", lon="lon", color="status", hover_name="zone",
                     hover_data=["temperature", "status"], zoom=4, height=600,
                     color_discrete_map={"NORMAL": "green", "REVIEW": "red", "MAINTENANCE": "orange"})
fig.update_layout(map_style="open-street-map", margin={"r":0,"t":0,"l":0,"b":0})
st.plotly_chart(fig, use_container_width=True)

st.subheader("Sector Status")
st.dataframe(points, use_container_width=True)