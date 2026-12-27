import streamlit as st
import pandas as pd
import plotly.express as px
from backend.simulator import generate_sensor_data
from backend.analytics import analyse_event

st.set_page_config(page_title="BHARAT SHIELD 2035", page_icon="🛡️", layout="wide")

if "events" not in st.session_state:
    st.session_state.events = []

st.markdown("""
<style>
.stApp { background-color: #0B1F3A; color: white; }
h1, h2, h3, p, span, label { color: white !important; }
div[data-testid="stMetric"] { background-color: #1B3A5F; padding: 20px; border-radius: 12px; }
section[data-testid="stSidebar"] { background-color: #FFFFFF; }
section[data-testid="stSidebar"] * { color: #0B1F3A !important; font-weight: bold; }
div[data-testid="stAlertContainer"], .stAlert { background-color: #14532D !important; }
div[data-testid="stAlertContainer"] *, .stAlert * { color: white !important; background-color: transparent !important; }
</style>
""", unsafe_allow_html=True)

st.title("🛡️ BHARAT SHIELD 2035")
st.markdown("### AI-POWERED INTELLIGENT MONITORING PLATFORM")
st.caption("Advanced Technology Demonstration | Educational Prototype")
st.divider()
st.header("Welcome to the Future Security Command Center")
st.write("This platform demonstrates how Artificial Intelligence, simulated smart sensors, environmental intelligence and data analytics can work together to support intelligent security monitoring.")

if st.button("▶ START SIMULATION", use_container_width=True):
    data = generate_sensor_data()
    analysis = analyse_event(data["event"])
    data.update(analysis)
    st.session_state.events.append(data)
    st.success("New simulation event generated!")

st.divider()
events = st.session_state.events
total = len(events)
high = sum(1 for e in events if e["priority"] == "HIGH")
normal = sum(1 for e in events if e["priority"] == "LOW")
medium = sum(1 for e in events if e["priority"] == "MEDIUM")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Events", total)
c2.metric("High Priority", high)
c3.metric("Medium Priority", medium)
c4.metric("Low Priority", normal)
st.divider()

st.header("System Overview")
a, b, c = st.columns(3)
a.success("AI Module: ONLINE")
b.success("Sensor Simulator: ONLINE")
c.success("Analytics: ONLINE")
st.divider()

st.header("Environmental Intelligence")
if events:
    latest = events[-1]
    col1, col2, col3 = st.columns(3)
    col1.metric("Temperature", str(latest["temperature"]) + " °C")
    col2.metric("Humidity", str(latest["humidity"]) + "%")
    col3.metric("Weather", latest["environment"])
else:
    st.info("Start the simulation to view sample readings.")
st.divider()

st.header("Recent Monitoring Events")
if events:
    df = pd.DataFrame(events)
    st.dataframe(df, use_container_width=True)
    chart = px.pie(df, names="category", title="Event Classification")
    st.plotly_chart(chart, use_container_width=True)
else:
    st.info("No events available.")
st.divider()
st.markdown("<center><b>BHARAT SHIELD 2035</b><br>Smart Technology | AI | Data Intelligence<br>Educational Simulation Only</center>", unsafe_allow_html=True)