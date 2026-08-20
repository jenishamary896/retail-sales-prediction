import streamlit as st
import requests

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Retail Sales Predictor",
    page_icon="📊",
    layout="wide"
)

# ---------------- HEADER ----------------
st.markdown(
    "<h1 style='text-align:center;'>📊 Retail Sales Prediction Dashboard</h1>",
    unsafe_allow_html=True
)

st.markdown("---")

st.write(
    "This system predicts retail sales using machine learning models trained on historical sales data."
)

# ---------------- DASHBOARD METRICS ----------------
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Model Used", "Gradient Boosting")

with col2:
    st.metric("Dataset Records", "9994")

with col3:
    st.metric("Input Features", "7")

st.markdown("---")

# ---------------- SIDEBAR ----------------
st.sidebar.title("📋 Product Details")

postal_code = st.sidebar.number_input(
    "Postal Code",
    min_value=0
)

category = st.sidebar.selectbox(
    "Category",
    ["Furniture", "Office Supplies", "Technology"]
)

region = st.sidebar.selectbox(
    "Region",
    ["Central", "East", "South", "West"]
)

segment = st.sidebar.selectbox(
    "Segment",
    ["Consumer", "Corporate", "Home Office"]
)

ship_mode = st.sidebar.selectbox(
    "Ship Mode",
    ["First Class", "Second Class", "Standard Class"]
)

sub_category = st.sidebar.selectbox(
    "Sub-Category",
    ["Accessories", "Chairs", "Tables"]
)

state = st.sidebar.selectbox(
    "State",
    ["Alabama", "Texas", "California"]
)

# ---------------- TWO COLUMN SECTION ----------------
left_col, right_col = st.columns([1, 2])

with left_col:
    st.subheader("ℹ️ Model Information")

    st.info("""
Model: Gradient Boosting

Type: Regression

Purpose: Predict Retail Sales

Backend: FastAPI

Frontend: Streamlit
""")

with right_col:
    st.subheader("📈 Project Summary")

    st.success("✔ Model Training Completed")
    st.success("✔ FastAPI Backend Integrated")
    st.success("✔ Streamlit Frontend Integrated")
    st.success("✔ Real-Time Prediction Enabled")

st.markdown("---")

# ---------------- PREDICTION ----------------
if st.button("🚀 Predict Sales"):

    payload = {
        "Postal Code": postal_code,
        "Category": category,
        "Region": region,
        "Segment": segment,
        "Ship Mode": ship_mode,
        "Sub-Category": sub_category,
        "State": state
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json=payload
        )

        if response.status_code == 200:

            result = response.json()
            prediction = result["predicted_sales"]

            st.success("Prediction Completed!")

            st.metric(
                label="📌 Predicted Sales",
                value=f"₹ {prediction:.2f}"
            )

        else:
            st.error("API Error - Check Backend")

    except Exception as e:
        st.error(f"Connection Error: {e}")

# ---------------- RESET ----------------
if st.button("🔄 Reset"):
    st.rerun()

# ---------------- FOOTER ----------------
st.markdown("---")
st.caption(
    "Developed using Machine Learning, FastAPI and Streamlit"
)