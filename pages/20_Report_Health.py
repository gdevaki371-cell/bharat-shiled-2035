import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import random

st.title("📄 REPORT & SYSTEM HEALTH")

def gauge(title, value):
    fig = go.Figure(go.Indicator(mode="gauge+number", value=value, title={"text": title},
        gauge={"axis": {"range": [0, 100]}, "bar": {"color": "#55C7FF"}}))
    fig.update_layout(height=250)
    return fig

c1, c2, c3 = st.columns(3)
with c1: st.plotly_chart(gauge("CPU %", random.randint(30,70)), use_container_width=True)
with c2: st.plotly_chart(gauge("Sensor Health %", random.randint(85,99)), use_container_width=True)
with c3: st.plotly_chart(gauge("Battery %", random.randint(60,95)), use_container_width=True)

st.subheader("Download Full Report")
report = pd.DataFrame({
    "Module": ["AI ML Model","Live Map","Sensors","Anomaly Detection","Database","Alerts","Camera"],
    "Status": ["ONLINE"]*7,
    "Health %": [random.randint(88,99) for _ in range(7)]
})
st.dataframe(report, use_container_width=True)
csv = report.to_csv(index=False)
st.download_button("⬇️ Download Report CSV", csv, file_name="future_border_security_2035_report.csv", mime="text/csv")