import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
import plotly.express as px

st.title("🚨 ANOMALY DETECTION")
st.write("Isolation Forest finds unusual sensor readings automatically.")

np.random.seed(1)
normal = np.random.normal(28, 3, (100, 2))
unusual = np.random.normal(45, 2, (10, 2))
data = np.vstack([normal, unusual])
df = pd.DataFrame(data, columns=["temperature", "humidity"])
df["humidity"] = df["humidity"] + 30

model = IsolationForest(contamination=0.1, random_state=42)
df["result"] = model.fit_predict(df[["temperature", "humidity"]])
df["status"] = df["result"].apply(lambda x: "ANOMALY" if x == -1 else "NORMAL")

st.metric("Anomalies Found", len(df[df["status"] == "ANOMALY"]))
fig = px.scatter(df, x="temperature", y="humidity", color="status",
                 color_discrete_map={"NORMAL": "green", "ANOMALY": "red"})
st.plotly_chart(fig, use_container_width=True)
st.dataframe(df[df["status"] == "ANOMALY"], use_container_width=True)