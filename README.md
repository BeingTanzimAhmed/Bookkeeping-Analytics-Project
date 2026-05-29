# Bookkeeping Analytics Project

## Overview

This project is a financial and bookkeeping analytics system built using:

* Python
* MySQL
* pandas
* NumPy
* matplotlib

The project demonstrates an end-to-end analytics workflow including:

* data cleaning,
* null value handling,
* SQL database integration,
* financial analysis,
* aggregation,
* and visualization.

---

# Features

* Financial transaction data analysis
* Null value handling
* Duplicate removal
* MySQL database connectivity
* SQL querying using pandas
* Monthly financial trend analysis
* Category-wise financial analysis
* Expense distribution visualization
* Data preprocessing and transformation

---

# Tech Stack

| Technology | Purpose              |
| ---------- | -------------------- |
| Python     | Core programming     |
| pandas     | Data analysis        |
| NumPy      | Numerical operations |
| matplotlib | Data visualization   |
| MySQL      | Database storage     |
| openpyxl   | Excel file handling  |

---

# Project Workflow

```text
Excel Dataset
    ↓
MySQL Database
    ↓
SQL Queries
    ↓
pandas Data Analysis
    ↓
Data Cleaning & Aggregation
    ↓
matplotlib Visualizations
```

---

# Visualizations

## Monthly Financial Trend

![Monthly Financial Trend](images/monthly_financial_trend.png)

---

## Category-wise Financial Analysis

![Category Analysis](images/total_amount_by_category.png)

---

## Expense Distribution Analysis

![Expense Distribution](images/expense_distribution.png)

---

# Database Schema

```sql
CREATE TABLE transactions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    Date DATE,
    Summary VARCHAR(300),
    Category VARCHAR(100),
    Amount FLOAT
);
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/BeingTanzimAhmed/Bookkeeping-Analytics-Project.git
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Project

```bash
python Project.py
```

---

# Libraries Used

```text
pandas
numpy
matplotlib
mysql-connector-python
openpyxl
```

---

# Future Improvements

* Power BI Dashboard Integration
* Automated Financial Reporting
* Streamlit Dashboard
* Advanced Financial KPIs
* Data Automation Pipelines
* Predictive Financial Analytics

---

# Learning Outcomes

This project helped in understanding:

* Data Cleaning
* SQL Integration
* Database Connectivity
* Financial Analytics
* Data Visualization
* Python Automation Workflow
* Exploratory Data Analysis
* Analytics Pipeline Development

---

# Author

Tanzim Ahmed

GitHub:
https://github.com/BeingTanzimAhmed
