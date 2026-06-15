import streamlit as st
import requests

# --------------------------------
# Page Config
# --------------------------------

st.set_page_config(
    page_title="CredLens AI",
    page_icon="🏦",
    layout="centered"
)

# --------------------------------
# Header
# --------------------------------

st.title("🏦 CredLens AI")
st.subheader(
    "AI-Powered Indian Loan Risk Predictor"
)

st.markdown(
    "Assess borrower approval probability "
    "using machine learning."
)

st.divider()

# --------------------------------
# Borrower Details
# --------------------------------

st.header("Borrower Details")

gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

married = st.selectbox(
    "Marital Status",
    ["Yes", "No"]
)

dependents = st.selectbox(
    "Dependents",
    ["0", "1", "2", "3+"]
)

education = st.selectbox(
    "Education",
    ["Graduate", "Not Graduate"]
)

self_employed = st.selectbox(
    "Self Employed",
    ["No", "Yes"]
)

applicant_income = st.number_input(
    "Applicant Income (₹)",
    min_value=0.0,
    value=5000.0
)

coapplicant_income = st.number_input(
    "Coapplicant Income (₹)",
    min_value=0.0,
    value=0.0
)

loan_amount = st.number_input(
    "Loan Amount",
    min_value=0.0,
    value=120.0
)

loan_term = st.number_input(
    "Loan Term (Months)",
    min_value=0.0,
    value=360.0
)

credit_history = st.selectbox(
    "Credit History",
    [1, 0]
)

property_area = st.selectbox(
    "Property Area",
    ["Urban", "Semiurban", "Rural"]
)

st.divider()

# --------------------------------
# Predict Button
# --------------------------------

if st.button("Predict Loan Approval"):

    payload = {
        "Gender": str(gender),
        "Married": str(married),
        "Dependents": str(dependents),
        "Education": str(education),
        "Self_Employed": str(self_employed),
        "ApplicantIncome": float(applicant_income),
        "CoapplicantIncome": float(coapplicant_income),
        "LoanAmount": float(loan_amount),
        "Loan_Amount_Term": float(loan_term),
        "Credit_History": float(credit_history),
        "Property_Area": str(property_area)
    }

    try:

        response = requests.post(
             "http://backend:8000/predict",
            json=payload
        )

        if response.status_code == 200:

            result = response.json()

            prediction = result.get(
                "prediction"
            )

            probability = result.get(
                "approval_probability",
                0
            )

            # Risk logic
            if probability >= 0.8:
                risk_level = "Low"
            elif probability >= 0.5:
                risk_level = "Medium"
            else:
                risk_level = "High"

            # Result Card
            st.header("Prediction Result")

            if prediction == "Approved":
                st.success(
                    f"✅ Loan Approved"
                )
            else:
                st.error(
                    f"❌ Loan Rejected"
                )

            st.metric(
                "Approval Probability",
                f"{probability:.1%}"
            )

            st.metric(
                "Risk Level",
                risk_level
            )

            # Recommendation
            st.subheader(
                "Recommendation"
            )

            if prediction == "Approved":
                st.info(
                    "Applicant appears "
                    "eligible for loan approval."
                )
            else:
                st.warning(
                    "Applicant may be "
                    "high risk for lending."
                )

            # Borrower Summary
            st.subheader(
                "Borrower Summary"
            )

            total_income = (
                applicant_income
                + coapplicant_income
            )

            st.write(
                f"**Total Income:** "
                f"₹{total_income:,.0f}"
            )

            st.write(
                f"**Loan Amount:** "
                f"{loan_amount}"
            )

            st.write(
                f"**Credit History:** "
                f"{credit_history}"
            )

        else:
            st.error(
                f"API Error: "
                f"{response.status_code}"
            )

    except Exception as e:

        st.error(
            "Could not connect "
            "to backend API."
        )

        st.exception(e)