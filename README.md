
**E-Commerce Fraud Detection System**.

You can copy-paste this into your GitHub project.

---

# E-Commerce Fraud Detection using Machine Learning

## Project Overview

The rapid growth of e-commerce platforms has increased the number of online transactions, which also raises the risk of fraudulent activities such as unauthorized payments, identity theft, and fake purchases. Traditional fraud detection systems rely on fixed rules and manual monitoring, which are not effective against modern fraud techniques.

This project implements a **Machine Learning-based Fraud Detection System** that analyzes transaction behavior and predicts whether a transaction is **Legitimate** or **Fraudulent** using a trained classification model.

The application includes a **Streamlit web interface** that allows users to input transaction details and instantly check fraud risk.

---

## Objectives

* Detect fraudulent transactions automatically using ML
* Reduce financial loss caused by fraud
* Provide real-time transaction risk prediction
* Improve e-commerce platform security

---

## System Workflow

1. Generate or collect transaction dataset
2. Preprocess transaction data
3. Train machine learning model (Random Forest)
4. Accept user transaction input through web interface
5. Predict fraud status in real time

---

## Features Used for Prediction

The system analyzes transaction behavior using the following features:

* Transaction Amount
* Login Attempts
* Location Change
* Device Change

Unusual behavior such as high transaction amounts, multiple login attempts, and sudden device/location changes increases fraud probability.

---

## Technology Stack

* Python
* Scikit-learn
* Pandas
* Streamlit
* Machine Learning (Random Forest)

---

## Installation

Install dependencies:

```bash
pip install streamlit pandas scikit-learn
```

---

## Running the Application

Run:

```bash
streamlit run app.py
```

Open browser:

```
http://localhost:8501
```

---

## Example Testing

| Amount | Login Attempts | Location Change | Device Change | Result     |
| ------ | -------------- | --------------- | ------------- | ---------- |
| 1200   | 1              | 0               | 0             | Legitimate |
| 15000  | 6              | 1               | 1             | Fraudulent |

---

## Theory Behind the Model

Fraud detection is treated as a **binary classification problem**, where each transaction is classified as either legitimate or fraudulent.
A **Random Forest Machine Learning algorithm** is used because it:

* Handles non-linear transaction patterns
* Works well with behavioral fraud features
* Provides high prediction accuracy
* Reduces overfitting compared to single decision trees

The model learns patterns from historical transaction data and applies these learned patterns to new transactions to predict fraud risk.

---

## Code Overview

The system performs the following steps:

1. Generate sample transaction dataset
2. Train Random Forest classifier
3. Build Streamlit interface for input
4. Predict fraud based on entered values
5. Display result in web dashboard

---

## Conclusion

The proposed E-Commerce Fraud Detection System demonstrates how machine learning can be used to identify suspicious transactions in real time. By analyzing transaction behavior patterns instead of relying on fixed rules, the system provides a scalable and adaptive solution to reduce fraud risks in online platforms.

---
