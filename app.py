import streamlit as st
import pandas as pd
import joblib
import os
# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Telecom Churn Predictor",
    page_icon="📡",
    layout="wide"
)
# ---------------- CUSTOM DESIGN ----------------
st.markdown("""
<style>

.stApp {
    background-color: #0E1726;
    color: #F1F5F9;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #F8FAFC !important;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background-color: #1E293B !important;
    padding: 20px !important;
    border-radius: 12px !important;
    border: 1px solid #3B506B !important;
}

/* Metric labels */
div[data-testid="stMetricLabel"] p {
    color: #E2E8F0 !important;
    font-size: 16px !important;
}

/* Metric values */
div[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-size: 32px !important;
    font-weight: bold !important;
}

/* All normal text */
.stMarkdown, .stText, p, label {
    color: #E2E8F0 !important;
}

/* Button */
div.stButton > button {
    width: 100%;
    border-radius: 10px;
    height: 3em;
    font-weight: bold;
}

/* Progress bar */
div[data-testid="stProgress"] > div > div > div {
    background-color: #38BDF8 !important;
}

</style>
""", unsafe_allow_html=True)

# ---------------- LOAD MODEL ----------------
model_path = os.path.join("..", "models", "best_churn_model.pkl")
model = joblib.load(model_path)

# ---------------- HEADER ----------------
st.title("📡 Telecom Customer Churn Predictor")
st.markdown(
    "Predict customer churn using a trained machine-learning model."
)

st.divider()

# ---------------- CUSTOMER INFORMATION ----------------
st.subheader("👤 Customer Profile")

col1, col2, col3 = st.columns(3)

with col1:
    gender = st.selectbox("Gender", ["Female", "Male"])
    senior_citizen = st.selectbox("Senior Citizen", [0, 1])
    partner = st.selectbox("Has Partner", ["Yes", "No"])
    dependents = st.selectbox("Has Dependents", ["Yes", "No"])

with col2:
    tenure = st.number_input(
        "Tenure (months)", 0, 72, 12
    )
    phone_service = st.selectbox("Phone Service", ["Yes", "No"])
    multiple_lines = st.selectbox(
        "Multiple Lines", ["Yes", "No", "No phone service"]
    )

with col3:
    contract = st.selectbox(
        "Contract Type",
        ["Month-to-month", "One year", "Two year"]
    )
    paperless_billing = st.selectbox(
        "Paperless Billing", ["Yes", "No"]
    )
    payment_method = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )

st.divider()

# ---------------- SERVICES ----------------
st.subheader("🌐 Internet & Services")

col1, col2, col3 = st.columns(3)

with col1:
    internet_service = st.selectbox(
        "Internet Service", ["DSL", "Fiber optic", "No"]
    )
    online_security = st.selectbox(
        "Online Security", ["Yes", "No", "No internet service"]
    )
    online_backup = st.selectbox(
        "Online Backup", ["Yes", "No", "No internet service"]
    )

with col2:
    device_protection = st.selectbox(
        "Device Protection", ["Yes", "No", "No internet service"]
    )
    tech_support = st.selectbox(
        "Tech Support", ["Yes", "No", "No internet service"]
    )

with col3:
    streaming_tv = st.selectbox(
        "Streaming TV", ["Yes", "No", "No internet service"]
    )
    streaming_movies = st.selectbox(
        "Streaming Movies", ["Yes", "No", "No internet service"]
    )

st.divider()

# ---------------- BILLING ----------------
st.subheader("💳 Billing Information")

col1, col2 = st.columns(2)

with col1:
    monthly_charges = st.number_input(
        "Monthly Charges", min_value=0.0, value=0.0
    )

with col2:
    total_charges = st.number_input(
        "Total Charges", min_value=0.0, value=0.0
    )

# ---------------- CREATE CUSTOMER DATA ----------------
customer_data = pd.DataFrame([{
    "gender": gender,
    "SeniorCitizen": senior_citizen,
    "Partner": partner,
    "Dependents": dependents,
    "tenure": tenure,
    "PhoneService": phone_service,
    "MultipleLines": multiple_lines,
    "InternetService": internet_service,
    "OnlineSecurity": online_security,
    "OnlineBackup": online_backup,
    "DeviceProtection": device_protection,
    "TechSupport": tech_support,
    "StreamingTV": streaming_tv,
    "StreamingMovies": streaming_movies,
    "Contract": contract,
    "PaperlessBilling": paperless_billing,
    "PaymentMethod": payment_method,
    "MonthlyCharges": monthly_charges,
    "TotalCharges": total_charges
}])

# ---------------- PREDICTION ----------------
st.divider()

st.subheader("🔍 Churn Analysis")

if st.button("🚀 Predict Customer Churn", type="primary"):

    prediction = model.predict(customer_data)[0]

    probabilities = model.predict_proba(customer_data)[0]
    classes = list(model.classes_)

    churn_probability = probabilities[classes.index(1)] * 100

    col1, col2 = st.columns(2)

    with col1:
        if prediction == 1:
            st.error("⚠️ Prediction: Likely to Churn")
        else:
            st.success("✅ Prediction: Likely to Stay")

    with col2:
        st.metric("Churn Probability", f"{churn_probability:.2f}%")

    st.progress(int(churn_probability))

    if churn_probability >= 70:
        st.markdown("""
        <div style="
            background-color: #7F1D1D;
            color: white;
            padding: 18px;
            border-radius: 12px;
            font-size: 20px;
            font-weight: bold;">
            🔴 High Estimated Churn Probability
        </div>
        """, unsafe_allow_html=True)

    elif churn_probability >= 40:
        st.markdown("""
        <div style="
            background-color: #92400E;
            color: white;
            padding: 18px;
            border-radius: 12px;
            font-size: 20px;
            font-weight: bold;">
            🟠 Moderate Estimated Churn Probability
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div style="
            background-color: #166534;
            color: white;
            padding: 18px;
            border-radius: 12px;
            font-size: 20px;
            font-weight: bold;">
            🟢 Low Estimated Churn Probability
        </div>
        """, unsafe_allow_html=True)
st.caption("Machine Learning | Telecom Customer Churn Prediction")
