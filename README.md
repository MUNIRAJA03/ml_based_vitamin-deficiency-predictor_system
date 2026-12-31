# 🩺 Vitamin Deficiency Prediction System

A Machine Learning-powered healthcare application that predicts common vitamin deficiencies and nutritional disorders based on a patient's demographic information, lifestyle, dietary intake, blood test results, and symptoms.

The project combines a **Decision Tree Classification model**, a **FastAPI backend**, and a **Streamlit frontend** to provide real-time disease prediction, prediction confidence, and personalized health recommendations.

> **Disclaimer:** This application is developed for educational and research purposes only. It should not be used as a substitute for professional medical advice or diagnosis.

---

# 📖 Project Overview

Vitamin deficiencies are among the most common nutritional disorders worldwide and can lead to serious health complications if left untreated. Early detection can help individuals improve their health through appropriate dietary and lifestyle modifications.

This project aims to build an intelligent prediction system capable of identifying nutritional deficiency diseases using Machine Learning.

After entering patient details, the application:

* Predicts the most probable nutritional deficiency.
* Displays the confidence score for every possible disease.
* Provides personalized food recommendations.
* Suggests suitable physical activities.
* Offers lifestyle improvement tips.

---

# 🎯 Objectives

* Build an end-to-end Machine Learning application.
* Perform complete data preprocessing and feature engineering.
* Compare multiple training approaches.
* Handle class imbalance using SMOTE.
* Optimize the model using GridSearchCV and RandomizedSearchCV.
* Deploy the trained model using FastAPI.
* Build a modern web interface using Streamlit.

---

# ✨ Features

## Machine Learning

* Multi-class disease classification
* Decision Tree Classifier
* Feature preprocessing pipeline
* Hyperparameter tuning
* Class imbalance handling using SMOTE
* Probability prediction using `predict_proba()`

## Backend

* FastAPI REST API
* Pydantic request validation
* Joblib model loading
* JSON API responses

## Frontend

* Interactive Streamlit interface
* Easy-to-use patient form
* Prediction confidence visualization
* Personalized recommendations
* Clean and responsive design

---

# 📂 Project Structure

```text
Vitamin-Deficiency-Prediction/
│
├── app.py                         # Streamlit Frontend
├── main.py                        # FastAPI Backend
├── disease_prediction_model.pkl   # Trained ML Model
├── notebook.ipynb                 # Model Training Notebook
├── requirements.txt
├── README.md
```

---

# 📊 Dataset Features

The model uses demographic information, nutritional intake, laboratory test results, and symptoms to make predictions.

## 👤 Patient Information

* Age
* Gender
* BMI

## 🏃 Lifestyle Information

* Smoking Status
* Alcohol Consumption
* Exercise Level
* Diet Type
* Sun Exposure
* Income Level
* Latitude Region

## 🥗 Daily Nutritional Intake

* Vitamin A (% RDA)
* Vitamin C (% RDA)
* Vitamin D (% RDA)
* Vitamin E (% RDA)
* Vitamin B12 (% RDA)
* Folate (% RDA)
* Calcium (% RDA)
* Iron (% RDA)

## 🩸 Blood Test Parameters

* Hemoglobin
* Serum Vitamin D
* Serum Vitamin B12
* Serum Folate

## 🤒 Symptoms

* Night Blindness
* Fatigue
* Bleeding Gums
* Bone Pain
* Muscle Weakness
* Numbness / Tingling
* Memory Problems
* Pale Skin

---

# 🎯 Target Classes

The model predicts one of the following diseases:

| Disease                   | Description                                        |
| ------------------------- | -------------------------------------------------- |
| 🩸 Anemia                 | Iron deficiency resulting in low hemoglobin levels |
| 👁️ Night Blindness       | Commonly associated with Vitamin A deficiency      |
| 🦴 Rickets / Osteomalacia | Vitamin D deficiency affecting bone health         |
| 🍊 Scurvy                 | Vitamin C deficiency                               |
| 💚 Healthy                | No nutritional deficiency detected                 |

---

# 🧠 Machine Learning Workflow

```text
Data Collection
        │
        ▼
Data Cleaning
        │
        ▼
Feature Engineering
        │
        ▼
Encoding & Preprocessing
        │
        ▼
Train-Test Split
        │
        ▼
Decision Tree Training
        │
        ▼
Model Evaluation
        │
        ▼
Hyperparameter Tuning
        │
        ▼
FastAPI Deployment
        │
        ▼
Streamlit Frontend
```

---

# ⚖️ Handling Class Imbalance

Some disease categories contained fewer samples than others.

To study the effect of class imbalance, two models were trained:

* Decision Tree without SMOTE
* Decision Tree with SMOTE

---

# 📈 Model Performance

## Without SMOTE

| Metric            |       Value |
| ----------------- | ----------: |
| Training Accuracy | **100.00%** |
| Testing Accuracy  |  **98.25%** |

### Classification Report

| Disease              | Precision | Recall | F1-Score |
| -------------------- | --------: | -----: | -------: |
| Anemia               |      0.98 |   0.99 |     0.98 |
| Healthy              |      0.99 |   0.98 |     0.99 |
| Night Blindness      |      0.89 |   1.00 |     0.94 |
| Rickets/Osteomalacia |      1.00 |   0.99 |     0.99 |
| Scurvy               |      0.89 |   0.84 |     0.86 |

---

## With SMOTE

| Metric            |       Value |
| ----------------- | ----------: |
| Training Accuracy | **100.00%** |
| Testing Accuracy  |  **97.50%** |

### Classification Report

| Disease              | Precision | Recall | F1-Score |
| -------------------- | --------: | -----: | -------: |
| Anemia               |      0.96 |   0.98 |     0.97 |
| Healthy              |      0.99 |   0.98 |     0.99 |
| Night Blindness      |      0.82 |   0.96 |     0.88 |
| Rickets/Osteomalacia |      0.99 |   0.96 |     0.97 |
| Scurvy               |      0.95 |   1.00 |     0.97 |

Although SMOTE improved recall for minority classes, the model trained without SMOTE achieved the highest overall testing accuracy and was therefore selected for deployment.

---

# 🔍 Hyperparameter Tuning

## GridSearchCV

### Best Parameters

```python
{
    "criterion": "gini",
    "max_depth": 2,
    "max_features": 10,
    "min_samples_split": 2,
    "splitter": "best"
}
```

**Cross Validation Score:** **97.12%**

---

## RandomizedSearchCV

### Best Parameters

```python
{
    "criterion": "entropy",
    "max_depth": 4,
    "max_features": 20,
    "min_samples_split": 2,
    "splitter": "best"
}
```

**Cross Validation Score:** **89.00%**

---

# 🏆 Final Model Selection

After comparing all experiments, the Decision Tree model trained without SMOTE was selected because it provided the best balance between accuracy, precision, and recall.

| Model                    |     Accuracy |
| ------------------------ | -----------: |
| Decision Tree            | **98.25%** ✅ |
| Decision Tree + SMOTE    |       97.50% |
| GridSearchCV Model       |       97.12% |
| RandomizedSearchCV Model |       89.00% |

---

# 🛠️ Technology Stack

### Programming Language

* Python

### Machine Learning

* Scikit-learn
* Pandas
* NumPy
* Joblib

### Backend

* FastAPI
* Uvicorn
* Pydantic

### Frontend

* Streamlit

### Development Tools

* Jupyter Notebook
* VS Code
* Git
* GitHub

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/munirajabommisetty-cmyk/Vitamin-Deficiency-Prediction.git
```

Move into the project directory

```bash
cd Vitamin-Deficiency-Prediction
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Project

## Start the FastAPI Backend

```bash
uvicorn pred_model_backend_fastapi:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000/predict
```

---

## Start the Streamlit Frontend

```bash
streamlit pred_model_frontend_streamlit.py
```

Frontend URL:

```text
http://localhost:8501
```

---

# 📡 API Endpoint

## POST `/predict`

Returns:

* Predicted disease

Example:

```json
{
  "prediction": "Anemia",
  }
```


# 🔮 Future Improvements

* User Authentication
* PDF Report Generation
* Cloud Deployment (AWS / Render / Azure)
* Docker Support
* Explainable AI (SHAP/LIME)
* Model Monitoring
* Electronic Health Record Integration
* Multilingual Support
* Mobile-Friendly Interface
* implementing in production level

---
