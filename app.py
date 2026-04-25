import streamlit as st
import numpy as np
import joblib

# Load model
model = joblib.load("model/model.pkl")

st.set_page_config(page_title="Iris Predictor", layout="centered")

st.title("🌸 Smart Iris Flower Predictor")
st.write("Enter flower details below 👇")

# Inputs
sl = st.slider("Sepal Length", 4.0, 8.0)
sw = st.slider("Sepal Width", 2.0, 4.5)
pl = st.slider("Petal Length", 1.0, 7.0)
pw = st.slider("Petal Width", 0.1, 2.5)

if st.button("Predict 🚀"):
    data = np.array([[sl, sw, pl, pw]])
    result = model.predict(data)[0]

    st.success(f"🌼 Predicted Flower: {result}")