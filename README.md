# Employee Attrition Prediction System

## Project Overview

Employee attrition is a major challenge for organizations as it increases recruitment costs, training expenses, and productivity loss. This project aims to predict employee attrition using Machine Learning techniques and identify the key factors that influence employees to leave the company.

The goal of this project is to help HR departments proactively identify employees at risk of leaving and take preventive actions to improve employee retention.

---

## Business Problem

Employee turnover can have a significant financial and operational impact on organizations.

This project answers the following business questions:

- Which employees are most likely to leave the company?
- What factors contribute to employee attrition?
- How can HR teams reduce employee turnover?
- Which departments require the most retention efforts?

---

## Dataset

Dataset Used:

IBM HR Analytics Employee Attrition Dataset

The dataset contains employee-related information such as:

- Age
- Department
- Job Role
- Monthly Income
- Job Satisfaction
- Work-Life Balance
- Overtime
- Years at Company
- Performance Rating
- And other HR-related features

Target Variable:

- Attrition = Yes (Employee Left)
- Attrition = No (Employee Stayed)

---

## Project Workflow

### 1. Data Understanding

- Dataset exploration
- Data type analysis
- Missing value analysis
- Duplicate value checking

### 2. Exploratory Data Analysis (EDA)

Performed detailed EDA to identify trends and patterns related to employee attrition.

Key analyses included:

- Attrition distribution
- Salary analysis
- Overtime analysis
- Department-wise attrition
- Job satisfaction analysis
- Employee demographics analysis

### 3. Feature Engineering

Created additional features to improve model performance, including:

- Income Per Year
- Experience Ratio
- Promotion Gap

### 4. Data Preprocessing

- Encoding categorical variables
- Feature scaling using StandardScaler
- Train-Test Split
- Class imbalance handling

### 5. Model Building

Implemented and compared multiple Machine Learning models:

- Logistic Regression
- Random Forest Classifier

### 6. Model Evaluation

Evaluation Metrics:

- Accuracy Score
- Precision
- Recall
- F1 Score
- ROC-AUC Score
- Confusion Matrix

---

## Key Business Insights

### Salary Impact

Employees who left the company had significantly lower average monthly income compared to employees who stayed.

### Overtime Impact

Employees working overtime showed a much higher attrition rate than employees who did not work overtime.

### Department Analysis

The Sales department experienced the highest employee attrition rate among all departments.

### Retention Factors

Job satisfaction, compensation, and work-life balance were identified as important factors influencing employee retention.

---

## Model Performance

### Logistic Regression (Balanced)

- Accuracy: 76%
- ROC-AUC Score: 0.803
- Recall for Attrition Class: 64%

The final model successfully identified employees at risk of leaving and demonstrated strong predictive performance for HR decision-making.

---

## Business Recommendations

Based on the analysis, organizations should:

- Reduce excessive overtime workloads
- Improve compensation strategies for low-income employees
- Increase employee engagement programs
- Focus retention efforts on high-risk departments
- Monitor employees with low job satisfaction levels

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-Learn
- Joblib
- Jupyter Notebook

---

## Project Structure

```text
Employee-Attrition-Prediction/
│
├── data/
├── notebooks/
├── models/
├── images/
├── README.md
├── requirements.txt
└── app.py
```

---

## Future Improvements

- Deploy using Streamlit
- Hyperparameter tuning
- Advanced ensemble models
- Real-time employee risk dashboard
- Explainable AI (SHAP Analysis)

---

## Author

Jamshaid Aslam

BS Data Science Student

Machine Learning & Data Analytics Enthusiast