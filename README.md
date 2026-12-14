# 🏦 Banking AML Analytics
### Intelligent Transaction Monitoring, Suspicious Activity Detection & Customer Risk Intelligence

<p align="center">

**Turning financial transaction data into actionable intelligence.**

</p>

---

## 🚀 Overview

Money laundering is a major financial crime that allows illicit funds to enter the legitimate financial system through complex financial transactions.

Financial institutions must continuously monitor transactions, identify unusual patterns, assess customer risk and investigate potentially suspicious activities.

**Banking AML Analytics** is an end-to-end financial crime analytics project designed to explore how data analytics, statistical techniques and machine learning can support Anti-Money Laundering (AML) operations.

The system aims to analyze banking transactions, identify potentially suspicious financial activities, develop customer risk profiles and provide actionable insights through an interactive web-based investigation dashboard.

Using the IBM Transactions for Anti-Money Laundering dataset, this project combines data engineering, exploratory data analysis, SQL, machine learning, explainable AI and interactive visualization into one integrated analytical solution.

> **Our objective:** Transform millions of financial transaction records into meaningful risk intelligence that can support AML investigation and decision-making.

---

## 🎯 Project Objectives

The project focuses on the following objectives:

- **Transaction Monitoring:** Analyze large volumes of financial transactions to understand payment behaviour and identify unusual activity.
- **Suspicious Activity Detection:** Develop analytical and machine learning approaches to identify transactions associated with money laundering patterns.
- **Customer Risk Profiling:** Evaluate account-level transaction behaviour and develop risk indicators.
- **Financial Pattern Analysis:** Investigate transaction frequency, transaction amounts, payment methods and sender-receiver relationships.
- **Explainable AI:** Understand the factors contributing to model predictions using SHAP.
- **Interactive Investigation:** Develop a Flask-based application to explore flagged transactions and customer risk information.
- **Business Intelligence:** Build Power BI dashboards to communicate financial crime trends and analytical findings.

---

## 📊 Dataset

**Primary Dataset:** IBM Transactions for Anti-Money Laundering (AML)

**Source:** [Kaggle – IBM Transactions for Anti Money Laundering](https://www.kaggle.com/datasets/ealtman2019/ibm-transactions-for-anti-money-laundering-aml)

This project initially focuses on the **HI-Small transaction dataset**.

The dataset represents financial transactions between virtual banks, individuals and companies. It contains both legitimate and money-laundering-labelled transactions.

### Dataset characteristics

- Financial transfers between accounts.
- Different payment methods, including wire transfers, cheques and other payment formats.
- Transaction timestamps and monetary values.
- Sending and receiving bank information.
- Currency information.
- Ground-truth laundering labels.

### Important dataset disclosure

The IBM AML dataset is synthetically generated using a multi-agent virtual-world model. It does not contain anonymized real customer banking records or actual bank transactions.

It is used here as a research and benchmarking dataset for developing and evaluating AML analytical methods.

The dataset's underlying license is CDLA-Sharing-1.0. Please refer to the original dataset documentation before redistributing any data.

---

## 🧠 Core Analytical Modules

### 1. Exploratory Data Analysis (EDA)

Understand the financial transaction landscape through:

- Transaction volume analysis.
- Distribution of transaction amounts.
- Payment method analysis.
- Time-based transaction trends.
- Sender and receiver activity.
- Legitimate versus laundering transaction distribution.
- Class imbalance analysis.

### 2. SQL-Based Financial Analytics

Use SQL to investigate transaction behaviour and generate business insights.

Planned analytical queries include:

- High-value transaction identification.
- Frequently transacting accounts.
- Transaction frequency analysis.
- Account-wise transaction summaries.
- Payment method distribution.
- Daily and monthly transaction trends.
- Sender-receiver relationship analysis.

### 3. Suspicious Transaction Detection

Develop and evaluate machine learning models for identifying potentially suspicious transactions.

Candidate algorithms:

- Logistic Regression
- Decision Tree
- Random Forest
- XGBoost
- Isolation Forest

Model selection will be based on experimental results rather than assuming one algorithm is automatically superior.

### 4. Customer Risk Profiling

Develop an account-level analytical framework using transaction behaviour.

Potential risk indicators:

- Transaction frequency.
- Unusual transaction amounts.
- High-value transfers.
- Multiple counterparties.
- Transaction behaviour over time.
- Model-generated suspicious activity scores.

Accounts may be categorized into Low, Medium and High analytical risk categories using a documented scoring methodology.

These scores are intended to prioritize further review, not establish criminal activity.

### 5. Explainable Artificial Intelligence

Use SHAP (SHapley Additive exPlanations) to understand model behaviour.

This module aims to explain:

- Which features influence model predictions.
- Why a transaction receives a higher risk score.
- Which behavioural indicators contribute most to suspicious activity detection.
- How model predictions vary across different transactions.

### 6. Financial Crime Intelligence Dashboard

Develop an interactive dashboard using Flask, HTML, CSS and Bootstrap.

Planned dashboard features:

- Overall transaction monitoring overview.
- Suspicious transaction statistics.
- Account-level risk summaries.
- Transaction search and filtering.
- Flagged transaction investigation.
- Risk score visualization.
- Model prediction explanations.
- Downloadable analytical reports.

### 7. Business Intelligence & Reporting

Develop Power BI dashboards to communicate findings through:

- Transaction volume and value.
- Suspicious activity distribution.
- Payment method analysis.
- Account-level transaction behaviour.
- Time-based activity trends.
- Risk category distribution.
- Model performance indicators.

---

## 🏗️ System Architecture

```text
             IBM AML DATASET
                    |
                    v
          DATA INGESTION & VALIDATION
                    |
                    v
          DATA CLEANING & PROCESSING
                    |
                    v
         EXPLORATORY DATA ANALYSIS
                    |
                    v
             SQL ANALYTICS
                    |
                    v
          FEATURE ENGINEERING
                    |
                    v
        MACHINE LEARNING MODELS
                    |
                    v
        SUSPICIOUS ACTIVITY SCORING
                    |
                    v
           CUSTOMER RISK PROFILING
                    |
             +------+------+
             |             |
             v             v
        SHAP ANALYSIS   POWER BI
             |          DASHBOARD
             v
        FLASK WEB APPLICATION
             |
             v
      INVESTIGATION & REPORTING
```

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Database | SQLite, MySQL |
| Query Language | SQL |
| Machine Learning | Scikit-learn, XGBoost |
| Explainable AI | SHAP |
| Statistical Analysis | SciPy, NumPy |
| Backend Framework | Flask |
| Frontend | HTML, CSS, JavaScript, Bootstrap |
| Business Intelligence | Microsoft Power BI |
| Development Environment | VS Code |
| Version Control | Git, GitHub |

---

## 📂 Project Structure

```text
Banking-AML-Analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│
├── src/
│   ├── data_processing/
│   ├── analytics/
│   ├── models/
│   ├── risk_scoring/
│   └── visualization/
│
├── app/
│   ├── __init__.py
│   ├── routes.py
│   │
│   ├── templates/
│   │
│   └── static/
│       ├── css/
│       ├── js/
│       └── images/
│
├── reports/
│   ├── figures/
│   └── findings/
│
├── docs/
├── tests/
│
├── config.py
├── run.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.12+
- Visual Studio Code
- Git
- Microsoft Power BI Desktop (for dashboard development)

### 1. Clone the repository

```bash
git clone https://github.com/mandrita16/Banking-AML-Analytics.git

cd Banking-AML-Analytics
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### 5. Download the dataset

Download the HI-Small dataset from Kaggle:

https://www.kaggle.com/datasets/ealtman2019/ibm-transactions-for-anti-money-laundering-aml

Place the downloaded transaction CSV file inside:

```text
data/raw/
```

The raw dataset is excluded from Git tracking.

### 6. Run the application

Once the Flask application has been implemented:

```bash
python run.py
```

---

## 📈 Model Evaluation Strategy

Since money-laundering transactions represent a very small proportion of the overall dataset, class imbalance is an important consideration.

Model evaluation will prioritize:

| Metric | Purpose |
|---|---|
| Precision | Measure how many flagged transactions are actually labelled laundering |
| Recall | Measure how many labelled laundering transactions are detected |
| F1-Score | Balance precision and recall |
| PR-AUC | Evaluate performance under severe class imbalance |
| Confusion Matrix | Examine correct and incorrect classifications |
| ROC-AUC | Measure ranking performance across classification thresholds |

Accuracy alone will not be considered sufficient for evaluating AML models.

The project will also investigate false-positive rates and the potential impact of alert thresholds on investigation workload.

---

## 🔍 Expected Outcomes

The intended deliverables include:

1. A structured financial transaction analytics pipeline.
2. SQL-based banking transaction analysis.
3. An exploratory data analysis report.
4. Trained and evaluated suspicious transaction detection models.
5. An account-level risk scoring framework.
6. Explainable machine learning visualizations.
7. An interactive Flask-based AML investigation application.
8. Power BI financial crime analytics dashboards.
9. Documented analytical findings and recommendations.

Actual model performance and analytical findings will be reported after experimentation.

---

## 🔐 Responsible Use & Limitations

This project is intended for educational, research and portfolio purposes.

- The underlying dataset is synthetic.
- Model predictions are not proof of money laundering.
- Risk scores are analytical indicators, not regulatory determinations.
- Human investigation and contextual review remain essential.
- The project is not a production-ready banking compliance system.
- No real customer information or confidential banking records are used.

---

## 📚 References & Acknowledgements

**Dataset and research resources:**

- [IBM AML-Data Repository](https://github.com/IBM/AML-Data)
- [IBM Transactions for Anti-Money Laundering – Kaggle](https://www.kaggle.com/datasets/ealtman2019/ibm-transactions-for-anti-money-laundering-aml)
- [IBM Research – Realistic Synthetic Financial Transactions for Anti-Money Laundering Models](https://research.ibm.com/publications/realistic-synthetic-financial-transactions-for-anti-money-laundering-models)

Credit for the original dataset belongs to its creators and publishers.

---

## 👩‍💻 Author

**Mandrita Dasgupta**

Computer Science & Engineering

Interested in Data Analytics, Machine Learning, Financial Technology and Intelligent Risk Management.

GitHub: [mandrita16](https://github.com/mandrita16)

---

<p align="center">

**Banking AML Analytics**

*From Transaction Data to Financial Crime Intelligence.*

</p>

