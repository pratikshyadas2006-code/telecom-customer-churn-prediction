Telecom Customer Churn Prediction

Project Overview

This project uses Machine Learning to predict whether a telecom customer is likely to leave a telecom service (customer churn).

It analyzes customer demographics, service usage, contract details and billing information to identify customers who may be at risk of leaving.

The project includes Exploratory Data Analysis (EDA), data preprocessing, machine learning model comparison and an interactive web application built using Streamlit.

Objectives

- Analyze telecom customer churn patterns.
- Perform data cleaning and preprocessing.
- Explore customer behavior through visualizations.
- Train and compare multiple machine learning models.
- Predict customer churn using customer information.
- Develop an interactive web application for churn prediction.

Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook
- Streamlit
- Joblib

Dataset

Dataset: IBM Telco Customer Churn Dataset

- Total records: 7,043 customers
- Target variable: "Churn"
- Prediction classes: Yes (customer churned) and No (customer stayed)

The dataset contains customer information such as tenure, contract type, internet services, payment method, monthly charges and total charges.

Machine Learning Models

Three machine learning algorithms were trained and evaluated:

1. Logistic Regression
2. Gradient Boosting
3. Random Forest

Model Performance

Model| Accuracy| Precision| Recall| F1-Score| ROC-AUC
Logistic Regression| 73.81%| 50.43%| 78.34%| 61.36%| 84.13%
Gradient Boosting| 80.62%| 67.35%| 52.41%| 58.95%| 84.34%
Random Forest| 78.28%| 61.81%| 47.59%| 53.78%| 82.20%

Key Findings:

- Logistic Regression achieved the highest recall and F1-score.
- Gradient Boosting achieved the highest accuracy and ROC-AUC.

Visualizations

The project includes:

- Customer churn distribution
- Churn by contract type
- Churn by internet service
- Churn by payment method
- Churn by tenure
- Monthly charges vs. churn
- Correlation heatmap
- Confusion matrix
- ROC curve
- Feature importance
- Model comparison by F1-score
- Model comparison by ROC-AUC

Streamlit Web Application

An interactive web application allows users to enter customer information and receive a churn prediction.

Application Features:

- Customer profile input
- Internet and service selection
- Billing information input
- Customer churn prediction
- Estimated churn probability

Project Structure

Telecom_Customer_Churn_Prediction/
│
├── dataset/
├── notebooks/
├── models/
│   └── best_churn_model.pkl
│
├── reports/
│   ├── screenshots/
│   ├── model_comparison.csv
│   └── visualizations/
│
├── app/
│   └── app.py
│
├── requirements.txt
├── .gitignore
└── README.md

Installation and Setup

1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate to the project directory

cd Telecom_Customer_Churn_Prediction

3. Install dependencies

pip install -r requirements.txt

Running the Application

Navigate to the application folder:

cd app

Run the Streamlit application:

streamlit run app.py

The application will open in your default web browser.

Conclusion

This project demonstrates how Machine Learning can be used to analyze telecom customer behavior and estimate churn risk.

By identifying customers with a higher estimated likelihood of leaving, telecom providers can better understand churn patterns and develop customer retention strategies.

---

Project: Telecom Customer Churn Prediction
Domain: Machine Learning / Data Analytics