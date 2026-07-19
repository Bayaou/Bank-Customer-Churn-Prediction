# 🏦 Bank Customer Churn Prediction

A Machine Learning web application that predicts whether a bank customer is likely to leave the bank (churn) based on customer information.

The project was developed using Python, Scikit-learn, XGBoost, and Streamlit and demonstrates a complete machine learning workflow from data preprocessing to model deployment.

---

## 📌 Project Overview

Customer churn is one of the biggest challenges faced by banks. Identifying customers who are likely to leave allows businesses to take preventive actions and improve customer retention.

This application predicts customer churn using customer demographics, financial information, and account activity.

---

## ✨ Features

- Interactive Streamlit web application
- Predict customer churn in real time
- Display churn probability
- Risk level indicator (Low / Medium / High)
- User-friendly interface
- Fast predictions using a trained XGBoost model

---

## 📊 Dataset

**Dataset:** Bank Customer Churn Prediction

The dataset contains customer information such as:

- Credit Score
- Geography
- Gender
- Age
- Tenure
- Balance
- Number of Products
- Credit Card Status
- Active Membership
- Estimated Salary
- Churn Status (Target)

Target Variable:

- **Exited**
    - 0 → Customer stays
    - 1 → Customer leaves

---

## 🧹 Data Preprocessing

The following preprocessing steps were performed:

- Removed unnecessary columns
- Checked missing values
- Removed duplicates
- Encoded categorical variables
- Correlation analysis
- Train-Test Split

---

## 🤖 Machine Learning Models

The following models were trained and evaluated:

- Logistic Regression
- Decision Tree
- Random Forest
- XGBoost

The final model selected for deployment was **XGBoost**.

---

## 📈 Model Evaluation

Evaluation metrics used:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC Score
- Confusion Matrix
- ROC Curve

### Model Comparison

| Model | Accuracy | Precision | Recall | F1 Score |
|--------|---------:|----------:|--------:|---------:|
| Logistic Regression | 0.808 | 0.589 | 0.187 | 0.284 |
| Decision Tree | 0.787 | 0.478 | 0.523 | 0.499 |
| Random Forest | **0.861** | **0.767** | 0.452 | 0.569 |
| **XGBoost** | 0.853 | 0.697 | **0.491** | **0.576** |

The XGBoost model achieved the best balance between Precision and Recall and was selected for deployment.

---

## 🚀 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Streamlit
- Matplotlib
- Seaborn
- Joblib

---

## 📂 Project Structure

```
Bank-Customer-Churn/
│
├── app.py
├── best_xgboost_model.pkl
├── requirements.txt
├── README.md
└── analysis.ipynb
```

---



## 🖥️ Application

The Streamlit application allows users to:

- Enter customer information
- Predict whether the customer will churn
- View churn probability
- Display customer risk level

---

## 📌 Future Improvements

- SHAP Explainability
- Feature Importance Dashboard
- Model Monitoring
- Better UI Design
- Cloud Deployment
- Hyperparameter Optimization

---

## 👨‍💻 Author

**Baya**

Master's Student in Intelligent Systems Engineering

Interested in:

- Artificial Intelligence
- Machine Learning
- Data Science
- Deep Learning

---

## ⭐ If you found this project useful, consider giving it a star!
