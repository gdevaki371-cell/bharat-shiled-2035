import streamlit as st
import random

st.title("🚨 ALERT CENTER PRO")

if "alerts" not in st.session_state:
    st.session_state.alerts = [
        {"id": 1, "msg": "Unusual Simulated Activity - Rajasthan Sector", "priority": "HIGH", "status": "PENDING"},
        {"id": 2, "msg": "Environmental Change - Punjab Sector", "priority": "MEDIUM", "status": "PENDING"},
        {"id": 3, "msg": "Sensor Maintenance - Gujarat Sector", "priority": "LOW", "status": "PENDING"},
    ]

if st.button("➕ Generate New Alert"):
    new_id = len(st.session_state.alerts) + 1
    st.session_state.alerts.append({"id": new_id, "msg": "New Simulated Alert - Sector " + str(random.randint(1,8)), "priority": random.choice(["HIGH","MEDIUM","LOW"]), "status": "PENDING"})
    st.rerun()

for alert in st.session_state.alerts:
    if alert["priority"] == "HIGH" and alert["status"] == "PENDING":
        st.error(f"🔴 HIGH: {alert['msg']} | {alert['status']}")
    elif alert["priority"] == "MEDIUM":
        st.warning(f"🟠 MEDIUM: {alert['msg']} | {alert['status']}")
    else:
        st.info(f"🟢 LOW: {alert['msg']} | {alert['status']}")
    
    if alert["status"] == "PENDING":
        if st.button(f"✅ Acknowledge Alert {alert['id']}", key=alert["id"]):
            alert["status"] = "ACKNOWLEDGED"
            st.rerun()