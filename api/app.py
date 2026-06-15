from fastapi import FastAPI
from api.schema import LoanPredictionRequest

import joblib
import pandas as pd
from src.feature_engineering.features import (
    engineer_features
)
from src.model_inference.predict import (
    predict_loan
)
from src.utils.config import (
    MODEL_PATH
)
# Create app
app = FastAPI(
    title="CredLens AI",
    description="Loan Risk Prediction API",
    version="1.0"
)

# Load trained model
model = joblib.load(
    MODEL_PATH
)


@app.get("/")
def home():

    return {
        "message":
        "CredLens AI API Running"
    }


@app.post("/predict")
def predict(
    request: LoanPredictionRequest
):

    # ------------------------
    # Business Validation
    # ------------------------

    total_income = (
        request.ApplicantIncome
        + request.CoapplicantIncome
    )

    if total_income <= 0:
        return {
            "error":
            "Total income "
            "must be positive."
        }

    if (
        request.LoanAmount
        > total_income * 10
    ):
        return {
            "error":
            "Requested loan "
            "amount seems unrealistic "
            "compared to income."
        }

    # Convert request to dict
    input_data = request.dict()

    # Prediction service
    result = predict_loan(
        input_data
    )

    return result