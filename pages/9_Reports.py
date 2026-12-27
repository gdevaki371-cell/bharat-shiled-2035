import streamlit as st
import pandas as pd

st.title("📄 REPORT GENERATION")

data = pd.DataFrame({
    "Module": ["AI", "Sensors", "Weather", "Analytics"],
    "Status": ["Operational", "Operational", "Operational", "Operational"]
})

st.dataframe(data)
csv = data.to_csv(index=False)
st.download_button("Download System Report", csv, file_name="security_report.csv", mime="text/csv")