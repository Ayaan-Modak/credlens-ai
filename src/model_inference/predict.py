import os
import sys
import joblib
import pandas as pd
from src.utils.logger import logger
from src.utils.config import (
    MODEL_PATH
)
# Project root
project_root = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../.."
    )
)

sys.path.append(project_root)

from src.feature_engineering.features import (
    engineer_features
)



model = joblib.load(
    MODEL_PATH
)
logger.info(
    "Model loaded successfully."
)
def predict_loan(
    input_data: dict
):

    try:

        logger.info(
            f"Prediction request: "
            f"{input_data}"
        )

        df = pd.DataFrame(
            [input_data]
        )

        df = engineer_features(df)

        prediction = (
            model.predict(df)[0]
        )

        probability = (
            model.predict_proba(df)
            [0][1]
        )

        logger.info(
            f"Prediction success: "
            f"{prediction}, "
            f"probability={probability}"
        )

        return {
            "prediction":
            "Approved"
            if prediction == 1
            else "Rejected",

            "approval_probability":
            round(
                float(probability),
                3
            )
        }

    except Exception as e:

        logger.error(
            f"Prediction failed: {e}"
        )

        raise e