# 🚀 CredLens AI — End-to-End MLOps Loan Approval Prediction System

## 📌 Overview

**CredLens AI** is an end-to-end **MLOps-based Loan Approval Prediction System** built to simulate a real-world financial risk assessment pipeline.

The project predicts whether a loan application is likely to be **approved or rejected** using applicant financial and demographic information.

Unlike a typical notebook-based ML project, this system is designed using **production-oriented MLOps principles**, including:

* Modular project architecture
* Data validation & preprocessing pipelines
* Model training and evaluation pipelines
* Experiment tracking using MLflow
* FastAPI backend for serving predictions
* Streamlit frontend for user interaction
* Dockerized deployment

---

## 🎯 Problem Statement

Financial institutions receive thousands of loan applications and must quickly evaluate applicant eligibility.

Manual loan evaluation can be:

* Time-consuming
* Inconsistent
* Error-prone

CredLens AI helps automate this process by leveraging **Machine Learning** to predict loan approval probability based on applicant information.

---

## 🧠 Model Performance

### Final Model: **XGBoost Classifier**

| Metric        | Score      |
| ------------- | ---------- |
| Accuracy      | **84.55%** |
| ROC-AUC Score | **84.37%** |

---

## 🏗️ System Architecture

```text
                Streamlit Frontend
                        │
                        ▼
                 FastAPI Backend
                        │
                        ▼
               Prediction Pipeline
                        │
                        ▼
             Feature Engineering
                        │
                        ▼
                 XGBoost Model
                        │
                        ▼
                  Prediction Output
```

---

## ⚙️ Tech Stack

### Machine Learning

* Python
* XGBoost
* Scikit-learn
* Pandas
* NumPy

### MLOps & Backend

* FastAPI
* MLflow
* Docker
* Logging System

### Frontend

* Streamlit

### Visualization

* Matplotlib
* Seaborn

---

## 📂 Project Structure

```text
credlens-ai/
│
├── api/
│   ├── app.py
│   └── schema.py
│
├── frontend/
│   └── app.py
│
├── src/
│   ├── data_ingestion/
│   ├── data_validation/
│   ├── feature_engineering/
│   ├── model_training/
│   ├── model_evaluation/
│   ├── model_inference/
│   └── utils/
│       ├── config.py
│       └── logger.py
│
├── data/
│   └── raw/
│
├── artifacts/
│
├── notebooks/
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ✨ Features

✅ End-to-End ML Pipeline
✅ Feature Engineering Pipeline
✅ Data Validation Layer
✅ Model Training Pipeline
✅ Model Evaluation Metrics
✅ FastAPI Prediction API
✅ Streamlit Interactive Frontend
✅ MLflow Experiment Tracking
✅ Dockerized Deployment
✅ Modular Production-Style Codebase

---

## 🧪 API Example

### Endpoint

```http
POST /predict
```

### Example Request

```json
{
  "Gender": "Male",
  "Married": "Yes",
  "Dependents": "1",
  "Education": "Graduate",
  "Self_Employed": "Yes",
  "ApplicantIncome": 5000,
  "CoapplicantIncome": 0,
  "LoanAmount": 120,
  "Loan_Amount_Term": 60,
  "Credit_History": 1,
  "Property_Area": "Urban"
}
```

### Example Response

```json
{
  "prediction": 1,
  "approval_probability": 0.84
}
```

---

## 🐳 Docker Setup

### Build Containers

```bash
docker compose build
```

### Run Application

```bash
docker compose up
```

### Access Application

**Frontend (Streamlit)**

```text
http://localhost:8501
```

**FastAPI Swagger Docs**

```text
http://localhost:8000/docs
```

---

## 📈 MLflow Experiment Tracking

Run MLflow UI:

```bash
mlflow ui
```

Open:

```text
http://localhost:5000
```

Track:

* Parameters
* Metrics
* Model versions
* Experiment runs

---

## 🔮 Future Improvements

* CI/CD Pipeline with GitHub Actions
* Cloud Deployment (AWS / Render)
* Model Monitoring
* Data Drift Detection
* SHAP Explainability
* Automated Retraining Pipeline
* Production Database Integration

---

## 👨‍💻 Author

**Ayaan Modak**

Built as an industry-oriented **MLOps + Machine Learning Engineering project**.
