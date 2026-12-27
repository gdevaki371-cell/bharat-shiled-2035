import streamlit as st
from PIL import Image, ImageDraw
import random

st.title("📷 CAMERA SIMULATION")
st.write("Upload an image. AI will draw a demo detection box.")

uploaded = st.file_uploader("Upload Image", type=["jpg", "png", "jpeg"])

if uploaded:
    img = Image.open(uploaded).convert("RGB")
    w, h = img.size
    draw = ImageDraw.Draw(img)
    # Demo detection box in center
    x1, y1, x2, y2 = w//4, h//4, w*3//4, h*3//4
    draw.rectangle([x1, y1, x2, y2], outline="red", width=5)
    draw.text((x1, y1-20), "SIMULATED OBJECT", fill="red")
    st.image(img, caption="AI Detection Demo", use_container_width=True)
    confidence = random.randint(78, 97)
    st.success(f"Object Detected (Simulated) - Confidence: {confidence}%")
    st.warning("Human verification required. Educational demo only.")
else:
    st.info("Upload any photo to test, or use your laptop camera below.")
    photo = st.camera_input("Take a photo")
    if photo:
        st.image(photo)
        st.success("Photo captured for simulation!")