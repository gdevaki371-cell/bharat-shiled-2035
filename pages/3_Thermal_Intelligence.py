import streamlit as st
import random

st.title("🌡️ THERMAL INTELLIGENCE")
st.write("Educational thermal data simulation.")

temperature = random.randint(20, 40)
st.metric("Simulated Temperature", f"{temperature} °C")

if temperature > 35:
    st.warning("Higher temperature reading. Check environmental conditions.")
else:
    st.success("Temperature within demonstration range.")