from pathlib import Path


# Project root
PROJECT_ROOT = Path(
    __file__
).resolve().parents[2]

# Data paths
DATA_DIR = (
    PROJECT_ROOT
    / "data"
)

RAW_DATA_DIR = (
    DATA_DIR
    / "raw"
)

TRAIN_DATA_PATH = (
    RAW_DATA_DIR
    / "train_u6lujuX_CVtuZ9i.csv"
)

TEST_DATA_PATH = (
    RAW_DATA_DIR
    / "test_Y3wMUE5_7gLdaTN.csv"
)

# Artifact paths
ARTIFACTS_DIR = (
    PROJECT_ROOT
    / "artifacts"
)

MODEL_PATH = (
    ARTIFACTS_DIR
    / "xgb_model.pkl"
)

# Logs
LOG_DIR = (
    PROJECT_ROOT
    / "logs"
)

LOG_FILE = (
    LOG_DIR
    / "project.log"
)

# MLflow
MLFLOW_URI = (
    "sqlite:///mlflow.db"
)