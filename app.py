import streamlit as st
import pandas as pd
import joblib

# -----------------------------
# Load Model and Features
# -----------------------------
model = joblib.load("models/Cleaned_Customer_Churn.pkl")
features = joblib.load("models/feature.pkl")

st.set_page_config(page_title="Customer Churn Prediction", page_icon="📊")

st.title("📊 Customer Churn Prediction")
st.write("Enter customer information to predict whether the customer is likely to churn.")

# -----------------------------
# User Inputs
# -----------------------------

senior = st.selectbox("Senior Citizen", [0, 1])

tenure = st.slider("Tenure (Months)", 0, 72, 12)

monthly = st.number_input("Monthly Charges", min_value=0.0, value=50.0)

gender = st.selectbox("Gender", ["Female", "Male"])

partner = st.selectbox("Partner", ["No", "Yes"])

dependents = st.selectbox("Dependents", ["No", "Yes"])

phone = st.selectbox("Phone Service", ["No", "Yes"])

multiple = st.selectbox(
    "Multiple Lines",
    ["No", "Yes", "No phone service"]
)

internet = st.selectbox(
    "Internet Service",
    ["DSL", "Fiber optic", "No"]
)

online_security = st.selectbox(
    "Online Security",
    ["No", "Yes", "No internet service"]
)

online_backup = st.selectbox(
    "Online Backup",
    ["No", "Yes", "No internet service"]
)

device = st.selectbox(
    "Device Protection",
    ["No", "Yes", "No internet service"]
)

tech = st.selectbox(
    "Tech Support",
    ["No", "Yes", "No internet service"]
)

tv = st.selectbox(
    "Streaming TV",
    ["No", "Yes", "No internet service"]
)

movies = st.selectbox(
    "Streaming Movies",
    ["No", "Yes", "No internet service"]
)

contract = st.selectbox(
    "Contract",
    ["Month-to-month", "One year", "Two year"]
)

paperless = st.selectbox(
    "Paperless Billing",
    ["No", "Yes"]
)

payment = st.selectbox(
    "Payment Method",
    [
        "Bank transfer (automatic)",
        "Credit card (automatic)",
        "Electronic check",
        "Mailed check"
    ]
)

# -----------------------------
# Create Input DataFrame
# -----------------------------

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

# -----------------------------
# Prediction
# -----------------------------

if st.button("Predict"):

    prediction = model.predict(input_df)[0]

    probability = model.predict_proba(input_df)[0]

    if prediction == 1:
        st.error("⚠️ Customer is likely to Churn")
        st.write(f"Probability of Churn: **{probability[1]*100:.2f}%**")
    else:
        st.success("✅ Customer is likely to Stay")
        st.write(f"Probability of Staying: **{probability[0]*100:.2f}%**")