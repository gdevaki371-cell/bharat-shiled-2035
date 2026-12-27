import streamlit as st
import numpy as np
from sklearn.ensemble import RandomForestClassifier

st.title("🤖 AI ML CLASSIFICATION MODEL")
st.write("Random Forest model trained on simulated sensor data.")

# Train model on simulated data
np.random.seed(42)
X = np.random.randint(0, 100, (500, 3))  # temperature, humidity, movement
y = np.where((X[:,0] > 35) | (X[:,2] > 70), 1, 0)  # 1 = REVIEW

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)
st.success(f"Model Accuracy (simulated): {model.score(X, y)*100:.1f}%")

st.subheader("Test the AI")
temp = st.slider("Temperature °C", 0, 50, 28)
humidity = st.slider("Humidity %", 0, 100, 55)
movement = st.slider("Movement Level", 0, 100, 20)

if st.button("🧠 Predict with AI"):
    pred = model.predict([[temp, humidity, movement]])[0]
    prob = model.predict_proba([[temp, humidity, movement]])[0]
    if pred == 1:
        st.error(f"⚠️ REVIEW REQUIRED - Confidence: {prob[1]*100:.1f}%")
    else:
        st.success(f"✅ NORMAL - Confidence: {prob[0]*100:.1f}%")
    st.progress(float(max(prob)))