import streamlit as st
import random

st.title("🌦️ WEATHER INTELLIGENCE")

weather = random.choice(["Sunny", "Rainy", "Foggy", "Windy"])
st.metric("Simulated Weather", weather)
st.write("Weather conditions can affect the interpretation of environmental sensor readings.")