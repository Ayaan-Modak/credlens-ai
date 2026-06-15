import os
import sys
import warnings

warnings.filterwarnings("ignore")

# Add project root
project_root = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../.."
    )
)

sys.path.append(project_root)

import pandas as pd
import joblib
import mlflow
import mlflow.sklearn

from sklearn.model_selection import (
    train_test_split
)

from sklearn.pipeline import Pipeline

from sklearn.compose import (
    ColumnTransformer
)

from sklearn.impute import (
    SimpleImputer
)

from sklearn.preprocessing import (
    OneHotEncoder,
    StandardScaler
)

from sklearn.metrics import (
    accuracy_score,
    roc_auc_score
)

from xgboost import XGBClassifier

from src.feature_engineering.features import (
    engineer_features
)
from src.model_evaluation.evaluate import (
    evaluate_model
)
from src.utils.config import (
    TRAIN_DATA_PATH,
    MODEL_PATH,
    MLFLOW_URI
)
def train():

    print("Loading dataset...")

    df = pd.read_csv(
    TRAIN_DATA_PATH
    )

    

    print(
        f"Dataset shape: {df.shape}"
    )

    # Drop ID
    df.drop(
        columns=["Loan_ID"],
        inplace=True
    )

    # Feature engineering
    df = engineer_features(df)

    # Target encoding
    df["Loan_Status"] = (
        df["Loan_Status"]
        .map({
            "N": 0,
            "Y": 1
        })
    )

    X = df.drop(
        "Loan_Status",
        axis=1
    )

    y = df["Loan_Status"]

    # Split
    X_train, X_test, y_train, y_test = (
        train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42,
            stratify=y
        )
    )

    numeric_features = (
        X.select_dtypes(
            include=[
                "int64",
                "float64"
            ]
        ).columns
    )

    categorical_features = (
        X.select_dtypes(
            include=["object"]
        ).columns
    )

    numeric_transformer = Pipeline([
        (
            "imputer",
            SimpleImputer(
                strategy="median"
            )
        ),
        (
            "scaler",
            StandardScaler()
        )
    ])

    categorical_transformer = Pipeline([
        (
            "imputer",
            SimpleImputer(
                strategy="most_frequent"
            )
        ),
        (
            "encoder",
            OneHotEncoder(
                handle_unknown="ignore"
            )
        )
    ])

    preprocessor = (
        ColumnTransformer([
            (
                "num",
                numeric_transformer,
                numeric_features
            ),
            (
                "cat",
                categorical_transformer,
                categorical_features
            )
        ])
    )

    model = Pipeline([
        (
            "preprocessor",
            preprocessor
        ),
        (
            "classifier",
            XGBClassifier(
                n_estimators=200,
                learning_rate=0.05,
                max_depth=4,
                random_state=42
            )
        )
    ])

    print("Training model...")

    model.fit(
        X_train,
        y_train
    )

    predictions = model.predict(
        X_test
    )

    probabilities = (
        model.predict_proba(
            X_test
        )[:, 1]
    )

    metrics = evaluate_model(
    y_test,
    predictions,
    probabilities
    )

    accuracy = metrics[
    "accuracy"
    ]

    roc_auc = metrics[
    "roc_auc"
    ]

    print(
        f"Accuracy: "
        f"{accuracy:.4f}"
    )

    print(
        f"ROC-AUC: "
        f"{roc_auc:.4f}"
    )

    mlflow.set_tracking_uri(
    MLFLOW_URI
    )   

    with mlflow.start_run():

        mlflow.log_param(
            "model_type",
            "XGBoost"
        )

        mlflow.log_metric(
            "accuracy",
            accuracy
        )

        mlflow.log_metric(
            "roc_auc",
            roc_auc
        )

        mlflow.sklearn.log_model(
            model,
            "xgboost_model"
        )

    # Save model
    joblib.dump(
    model,
    MODEL_PATH
    )
    

    print(
        "Training Complete!"
    )


if __name__ == "__main__":
    train()