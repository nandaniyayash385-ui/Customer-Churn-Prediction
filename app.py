import streamlit as st
import pandas as pd
import joblib


# Load Model and Features

model = joblib.load("models/Cleaned_Customer_Churn.pkl")
features = joblib.load("models/feature.pkl")

st.set_page_config(page_title="Customer Churn Prediction", page_icon="📊", layout="wide")

st.markdown("""
<style>
    div.stButton > button:first-child {
        background-color: #ff4b4b;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 10px 24px;
        font-size: 18px;
        font-weight: 600;
        transition: 0.3s;
        box-shadow: 0 4px 6px rgba(255, 75, 75, 0.2);
    }
    div.stButton > button:first-child:hover {
        background-color: #ff2a2a;
        box-shadow: 0 6px 10px rgba(255, 75, 75, 0.3);
        transform: translateY(-2px);
    }
</style>
""", unsafe_allow_html=True)

st.title("📊 Customer Churn Prediction Dashboard")
st.markdown("#### 💡 Empower your business by predicting customer retention!")
st.write("Please fill in the customer's information below to assess their churn risk.")

# User Inputs


st.markdown("---")
st.markdown("### 🧑‍🤝‍🧑 1. Customer Demographics")
col1, col2, col3, col4 = st.columns(4)
with col1:
    gender = st.selectbox("Gender", ["Female", "Male"])
with col2:
    senior = st.selectbox("Senior Citizen", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")
with col3:
    partner = st.selectbox("Partner", ["No", "Yes"])
with col4:
    dependents = st.selectbox("Dependents", ["No", "Yes"])

st.markdown("---")
st.markdown("### 🛠️ 2. Services Subscribed")
col5, col6, col7 = st.columns(3)
with col5:
    phone = st.selectbox("Phone Service", ["No", "Yes"])
    multiple = st.selectbox("Multiple Lines", ["No", "Yes", "No phone service"])
    internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
with col6:
    online_security = st.selectbox("Online Security", ["No", "Yes", "No internet service"])
    online_backup = st.selectbox("Online Backup", ["No", "Yes", "No internet service"])
    device = st.selectbox("Device Protection", ["No", "Yes", "No internet service"])
with col7:
    tech = st.selectbox("Tech Support", ["No", "Yes", "No internet service"])
    tv = st.selectbox("Streaming TV", ["No", "Yes", "No internet service"])
    movies = st.selectbox("Streaming Movies", ["No", "Yes", "No internet service"])

st.markdown("---")
st.markdown("### 💼 3. Account Information")
col8, col9, col10 = st.columns(3)
with col8:
    contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
    paperless = st.selectbox("Paperless Billing", ["No", "Yes"])
with col9:
    payment = st.selectbox("Payment Method", ["Bank transfer (automatic)", "Credit card (automatic)", "Electronic check", "Mailed check"])
    monthly = st.number_input("Monthly Charges ($)", min_value=0.0, value=50.0, step=1.0)
with col10:
    tenure = st.slider("Tenure (Months)", 0, 72, 12)


# Create Input DataFrame


input_df = pd.DataFrame(0, index=[0], columns=features)

input_df["SeniorCitizen"] = senior
input_df["tenure"] = tenure
input_df["MonthlyCharges"] = monthly

# Dummy Variables

if gender == "Male":
    input_df["gender_Male"] = 1

if partner == "Yes":
    input_df["Partner_Yes"] = 1

if dependents == "Yes":
    input_df["Dependents_Yes"] = 1

if phone == "Yes":
    input_df["PhoneService_Yes"] = 1

if multiple == "Yes":
    input_df["MultipleLines_Yes"] = 1
elif multiple == "No phone service":
    input_df["MultipleLines_No phone service"] = 1

if internet == "Fiber optic":
    input_df["InternetService_Fiber optic"] = 1
elif internet == "No":
    input_df["InternetService_No"] = 1

if online_security == "Yes":
    input_df["OnlineSecurity_Yes"] = 1
elif online_security == "No internet service":
    input_df["OnlineSecurity_No internet service"] = 1

if online_backup == "Yes":
    input_df["OnlineBackup_Yes"] = 1
elif online_backup == "No internet service":
    input_df["OnlineBackup_No internet service"] = 1

if device == "Yes":
    input_df["DeviceProtection_Yes"] = 1
elif device == "No internet service":
    input_df["DeviceProtection_No internet service"] = 1

if tech == "Yes":
    input_df["TechSupport_Yes"] = 1
elif tech == "No internet service":
    input_df["TechSupport_No internet service"] = 1

if tv == "Yes":
    input_df["StreamingTV_Yes"] = 1
elif tv == "No internet service":
    input_df["StreamingTV_No internet service"] = 1

if movies == "Yes":
    input_df["StreamingMovies_Yes"] = 1
elif movies == "No internet service":
    input_df["StreamingMovies_No internet service"] = 1

if contract == "One year":
    input_df["Contract_One year"] = 1
elif contract == "Two year":
    input_df["Contract_Two year"] = 1

if paperless == "Yes":
    input_df["PaperlessBilling_Yes"] = 1

if payment == "Credit card (automatic)":
    input_df["PaymentMethod_Credit card (automatic)"] = 1
elif payment == "Electronic check":
    input_df["PaymentMethod_Electronic check"] = 1
elif payment == "Mailed check":
    input_df["PaymentMethod_Mailed check"] = 1


# Prediction


st.markdown("---")
st.markdown("### 🚀 Predict Customer Churn")
st.markdown("<br>", unsafe_allow_html=True)

predict_col1, predict_col2, predict_col3 = st.columns([1, 2, 1])
with predict_col2:
    if st.button("🔮 Predict Churn Risk", use_container_width=True):

        prediction = model.predict(input_df)[0]
        probability = model.predict_proba(input_df)[0]

        st.markdown("<br>", unsafe_allow_html=True)
        if prediction == 1:
            st.error(f"⚠️ **High Risk!** This customer is likely to **Churn**. (Probability: {probability[1]*100:.2f}%)", icon="🚨")
        else:
            st.success(f"✅ **Safe!** This customer is likely to **Stay**. (Probability: {probability[0]*100:.2f}%)", icon="🛡️")
     