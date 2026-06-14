import streamlit as st
import pickle

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

st.title("📊 Advertising Sales Prediction App")

st.write("Enter your advertising spend in actual amounts (₹ or $).")

# User inputs
tv = st.number_input("TV Advertising Spend", min_value=0.0, step=100.0)
radio = st.number_input("Radio Advertising Spend", min_value=0.0, step=100.0)
newspaper = st.number_input("Newspaper Advertising Spend", min_value=0.0, step=100.0)

# Prediction button
if st.button("Predict Sales"):
    # Scale inputs down to thousands (model was trained on thousands)
    tv_scaled = tv / 1000
    radio_scaled = radio / 1000
    newspaper_scaled = newspaper / 1000

    # Predict
    pred = model.predict([[tv_scaled, radio_scaled, newspaper_scaled]])

    # Scale output back to actual units
    st.success(f"📈 Predicted Sales: {int(pred[0] * 1000)} units")
