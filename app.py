import streamlit as st
import pickle
import pandas as pd

# Load model & columns
model = pickle.load(open("model.pkl", "rb"))
columns = pickle.load(open("columns.pkl", "rb"))

# Page config
st.set_page_config(page_title="Car Price Predictor", layout="wide")

st.markdown("""
<style>

/* FULL APP BACKGROUND */
[data-testid="stAppViewContainer"] {
    background-color: #ADD8E6;
}

/* TITLE */
.title {
    color: black !important;
    font-size: 40px;
    font-weight: bold;
}

/* ALL TEXT */
[data-testid="stMarkdownContainer"], label, span, div {
    color: white !important;
}

/* INPUT BOX TEXT */
input, textarea {
    color: black !important;
}

/* BUTTON */
button {
    background-color: black !important;
    color: white !important;
}

/* FOOTER NAME */
.footer-text {
    position: fixed;
    bottom: 10px;
    right: 20px;
    color: pink !important;
    font-size: 12px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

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

# Encode categorical values
for col in columns:
    if "Brand_" in col and brand in col:
        input_df[col] = 1
    if "Fuel Type_" in col and fuel in col:
        input_df[col] = 1
    if "Transmission_" in col and transmission in col:
        input_df[col] = 1
    if "Condition_" in col and condition in col:
        input_df[col] = 1

# Reorder columns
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

# ✅ Footer (correct way, no error)
st.markdown("""
<style>
.footer-text {
    position: fixed;
    bottom: 10px;
    right: 20px;
    color: gray;
    font-size: 12px;
}
</style>

<div class="footer-text">
    SYED MOHAMMED YOUSUF
</div>
""", unsafe_allow_html=True)