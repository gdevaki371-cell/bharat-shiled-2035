import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 DATA ANALYTICS")

sample = pd.DataFrame({
    "Category": ["Normal", "Environmental", "Maintenance", "Review Required"],
    "Events": [30, 15, 10, 5]
})

fig = px.bar(sample, x="Category", y="Events", title="Sample Event Statistics")
st.plotly_chart(fig, use_container_width=True)