import streamlit as st
import pickle
import pandas as pd

# Page config (keep at top)
st.set_page_config(page_title="Car Price Predictor", layout="wide")

# 🔥 CSS (clean & safe)
st.markdown("""
<style>

/* Center Title */
.main-title {
    text-align: center;
    font-size: 40px;
    font-weight: bold;
    color: black;
}

/* Subtitle */
.sub-title {
    text-align: center;
    font-size: 18px;
    color: gray;
}

/* Footer */
.footer-text {
    position: fixed;
    bottom: 10px;
    right: 20px;
    color: pink;
    font-size: 12px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# Title
st.markdown("<h1 style='text-align:center; color:dark blue;'>🚗 Car Price Prediction</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align:center;'>By Syed Mohammed Yousuf</h4>", unsafe_allow_html=True)

# Load model
model = pickle.load(open("model.pkl", "rb"))
columns = pickle.load(open("columns.pkl", "rb"))

# Layout
col1, col2 = st.columns(2)

with col1:
    st.subheader("🔧 Car Specifications")
    
    year = st.number_input("Manufacturing Year", 2000, 2026)
    engine = st.number_input("Engine Size (cc)", 800, 5000)
    mileage = st.number_input("Mileage (km)", 0, 300000)

with col2:
    st.subheader("⚙️ Car Details")
    
    brand = st.selectbox("Brand", ["Toyota","Honda","Ford","BMW","Audi"])
    fuel = st.selectbox("Fuel Type", ["Petrol","Diesel"])
    transmission = st.selectbox("Transmission", ["Manual","Automatic"])
    condition = st.selectbox("Condition", ["New","Used"])

st.markdown("---")

# Prepare input
input_dict = {
    "Engine Size": engine,
    "Mileage": mileage,
    "Car_Age": 2026 - year
}

input_df = pd.DataFrame([input_dict])

# Add missing columns
for col in columns:
    if col not in input_df.columns:
        input_df[col] = 0

# Encode categorical
for col in columns:
    if "Brand_" in col and brand in col:
        input_df[col] = 1
    if "Fuel Type_" in col and fuel in col:
        input_df[col] = 1
    if "Transmission_" in col and transmission in col:
        input_df[col] = 1
    if "Condition_" in col and condition in col:
        input_df[col] = 1

input_df = input_df[columns]

# Prediction
if st.button("🚀 Predict Price"):
    result = model.predict(input_df)

    st.markdown("## 💰 Predicted Price")
    st.success(f"₹ {round(result[0],2)}")

    st.markdown("---")

    st.subheader("📊 Input Summary")
    st.write({
        "Year": year,
        "Engine": engine,
        "Mileage": mileage,
        "Brand": brand,
        "Fuel": fuel,
        "Transmission": transmission,
        "Condition": condition
    })

# Footer (only once)
st.markdown("""
<div class="footer-text">
    SYED MOHAMMED YOUSUF
</div>
""", unsafe_allow_html=True)