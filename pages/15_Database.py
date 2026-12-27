import sqlite3

def init_db():
    conn = sqlite3.connect("data/events.db")
    conn.execute("""CREATE TABLE IF NOT EXISTS events
        (id INTEGER PRIMARY KEY AUTOINCREMENT, timestamp TEXT, event TEXT, category TEXT, priority TEXT, temperature INTEGER)""")
    conn.commit()
    conn.close()

def save_event(data):
    init_db()
    conn = sqlite3.connect("data/events.db")
    conn.execute("INSERT INTO events (timestamp,event,category,priority,temperature) VALUES (?,?,?,?,?)",
                 (data["timestamp"], data["event"], data["category"], data["priority"], data["temperature"]))
    conn.commit()
    conn.close()

def get_events():
    init_db()
    conn = sqlite3.connect("data/events.db")
    rows = conn.execute("SELECT * FROM events ORDER BY id DESC").fetchall()
    conn.close()
    return rows

import streamlit as st
import pandas as pd
from datetime import datetime

st.title("🗄️ Database")
st.write("Saved events from SQLite database")

if st.button("Add Sample Event"):
    save_event({"timestamp": str(datetime.now()), "event": "Sensor Reading", "category": "NORMAL", "priority": "LOW","temperature":32.5,"humidity":60})
    st.success("Event saved!")

rows = get_events()
st.write(f"Total Records: {len(rows)}")
if rows:
    df = pd.DataFrame(rows, columns=["Timestamp", "Event", "Category", "Priority","Temperature","Humidity"])
    st.dataframe(df, width="stretch")
else:
    st.info("No data yet. Click Add Sample Event button.")