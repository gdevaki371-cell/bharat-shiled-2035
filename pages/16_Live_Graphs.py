import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.title("📈 LIVE GRAPHS DASHBOARD")

hours = list(range(24))
df = pd.DataFrame({
    "Hour": hours,
    "Temperature": np.random.randint(20, 40, 24),
    "Humidity": np.random.randint(30, 90, 24),
    "Events": np.random.randint(0, 15, 24)
})

if st.button("🔄 Refresh Graphs"):
    st.rerun()

c1, c2, c3 = st.columns(3)
c1.metric("Avg Temperature", f"{df['Temperature'].mean():.1f} °C")
c2.metric("Avg Humidity", f"{df['Humidity'].mean():.1f} %")
c3.metric("Total Events Today", int(df["Events"].sum()))

st.plotly_chart(px.line(df, x="Hour", y="Temperature", title="Temperature (24 Hours)", markers=True), use_container_width=True)
st.plotly_chart(px.bar(df, x="Hour", y="Events", title="Events Per Hour"), use_container_width=True)
st.plotly_chart(px.area(df, x="Hour", y="Humidity", title="Humidity Trend"), use_container_width=True)