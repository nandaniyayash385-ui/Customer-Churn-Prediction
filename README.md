# 📊 Customer Churn Prediction

A Machine Learning project that predicts whether a telecom customer is likely to **churn (leave the company)** or **stay**, using customer information.

---

## 🚀 Project Overview

This project uses customer data to predict churn by applying different Machine Learning algorithms and comparing their performance.

### ✨ Features

- 📂 Data Cleaning & Preprocessing
- 📊 Exploratory Data Analysis (EDA)
- 🔄 Feature Encoding
- 📏 Feature Scaling (Standard Scalling)
- 🤖 Model Training
- 📈 Model Evaluation
- 💾 Model Saving using Joblib
- 🌐 Streamlit Web Application

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Pandas | Data Manipulation |
| NumPy | Numerical Operations |
| Matplotlib | Data Visualization |
| Scikit-learn | Machine Learning |
| Joblib | Save & Load Model |
| Streamlit | Web Application |

---

## 🤖 Machine Learning Models

The following models were trained and compared:

- ✅ Logistic Regression
- 🌲 Random Forest Classifier
- 👥 K-Nearest Neighbors (KNN)

### 📈 Model Performance

| Model | Accuracy |
|--------|----------|
| Logistic Regression | **80%** ⭐ |
| Random Forest | 78% |
| KNN | 77% |

🏆 **Best Model:** Logistic Regression

---

## 📂 Dataset

**Dataset:** Telco Customer Churn Dataset

**Target Variable**

- **0** → Customer Will Stay
- **1** → Customer Will Churn

---

## 🔄 Data Preprocessing

The following preprocessing steps were performed:

- Removed Customer ID
- Converted `TotalCharges` to numeric values
- Filled missing values
- One-Hot Encoding using `pd.get_dummies()`
- Feature Scaling using `MinMaxScaler`
- Train-Test Split (80:20)

---

## 📁 Project Structure

```text
Customer-Churn-Prediction/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   ├── Customer_Churn_model.pkl
│   ├── scaler.pkl
│   └── features.pkl
│
├── notebook/
│   ├── cleaning_and_EDA.ipynb
│   └── Training_model.ipynb
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```



## 📊 Workflow

```text
Dataset
   │
   ▼
Data Cleaning
   │
   ▼
EDA
   │
   ▼
Feature Engineering
   │
   ▼
Train-Test Split
   │
   ▼
Model Training
   │
   ▼
Model Evaluation
   │
   ▼
Save Model (.pkl)
   │
   ▼
Streamlit App
```

---

## 🎯 Prediction

The application predicts whether a customer is:

- ✅ Likely to Stay
- ⚠️ Likely to Churn

based on customer information entered in the Streamlit application.



---

## 👨‍💻 Author

**Yash Ahir**

Machine Learning | Data Science

---

⭐ **If you found this project useful, don't forget to star the repository!**