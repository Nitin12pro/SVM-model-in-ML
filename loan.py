import pandas as pd
import streamlit as st
import joblib
import numpy as np
from sklearn.preprocessing import StandardScaler


model=joblib.load(r"C:\Users\hp\Downloads\model (1).pkl")
scaler=joblib.load(r"C:\Users\hp\Downloads\scaler (1).pkl")

st.title("🏦 Loan Prediction System")


st.sidebar.header("Applicant Details")

Gender = st.sidebar.selectbox("Gender", ["Male", "Female"])
Married = st.sidebar.selectbox("Married", ["Yes", "No"])
Dependents = st.sidebar.selectbox("Dependents", [0, 1, 2, 3])
Education = st.sidebar.selectbox("Education", ["Graduate", "Not Graduate"])
Self_Employed = st.sidebar.selectbox("Self Employed", ["Yes", "No"])

ApplicantIncome = st.number_input("Applicant Income (Monthly)", min_value=1000)
CoapplicantIncome = st.number_input("Coapplicant Income", min_value=0)

LoanAmount = st.number_input("Loan Amount (₹)", min_value=10000)
Loan_Amount_Term = st.number_input("Loan Term (Months)", value=360)

Credit_History = st.sidebar.selectbox("Credit History", ["Good", "Bad"])
Property_Area = st.selectbox("Property Area", ["Rural", "Semiurban", "Urban"])



Gender = 1 if Gender == "Male" else 0
Married = 1 if Married == "Yes" else 0
Education = 1 if Education == "Graduate" else 0
Self_Employed = 1 if Self_Employed == "Yes" else 0
Credit_History = 1 if Credit_History == "Good" else 0

Property_Area = {"Rural":0, "Semiurban":1, "Urban":2}[Property_Area]

# Convert loan amount to thousands (dataset logic)
LoanAmount = LoanAmount / 1000




# prediction(" Predict Loan Status"):

# Prediction
if st.button(" Predict Loan Status"):

    input_data = np.array([[Gender, Married, Dependents, Education,
                            Self_Employed, ApplicantIncome,
                            CoapplicantIncome, LoanAmount,
                            Loan_Amount_Term, Credit_History,
                            Property_Area]])

    input_data = scaler.transform(input_data)
    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.success("✅ Loan Approved")
    else:
        st.error("❌ Loan Not Approved")

