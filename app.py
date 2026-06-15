import streamlit as st
import pandas as pd
import joblib

# ---------------------------
# Load model & scaler & columns
# ---------------------------
model = joblib.load("employee_attrition_model.pkl")
scaler = joblib.load("scaler.pkl")
columns = joblib.load("columns.pkl")   # IMPORTANT

# ---------------------------
# Title
# ---------------------------
st.title("Employee Attrition Prediction App")

st.write("Predict whether an employee will leave or stay")

# ---------------------------
# USER INPUTS
# ---------------------------
age = st.number_input("Age", 18, 60, 30)
income = st.number_input("Monthly Income", 1000, 20000, 5000)
overtime = st.selectbox("OverTime", ["Yes", "No"])
job_level = st.number_input("Job Level", 1, 5, 1)
years_company = st.number_input("Years at Company", 0, 40, 3)

# ---------------------------
# BUTTON
# ---------------------------
if st.button("Predict"):

    # ---------------------------
    # Create empty dataframe
    # ---------------------------
    input_data = pd.DataFrame(columns=columns)
    input_data.loc[0] = 0

    # ---------------------------
    # Fill values
    # ---------------------------
    input_data["Age"] = age
    input_data["MonthlyIncome"] = income
    input_data["JobLevel"] = job_level
    input_data["YearsAtCompany"] = years_company

    # OverTime encoding (important)
    if "OverTime_Yes" in input_data.columns:
        input_data["OverTime_Yes"] = 1 if overtime == "Yes" else 0

    # ---------------------------
    # Scale
    # ---------------------------
    input_scaled = scaler.transform(input_data)

    # ---------------------------
    # Predict
    # ---------------------------
    prediction = model.predict(input_scaled)

    # ---------------------------
    # Output
    # ---------------------------
    if prediction[0] == 1:
        st.error("⚠ Employee is likely to LEAVE")
    else:
        st.success("✅ Employee will STAY")