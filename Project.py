import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from random import randint
from datetime import datetime, timedelta

# -----------------------------
# READ EXCEL FILE
# -----------------------------
df = pd.read_excel("SampleData.xlsm")

# -----------------------------
# CHECK NULL VALUES
# -----------------------------
print("Initial Null Values:")
print(df.isnull().sum())

# -----------------------------
# HANDLE NULL VALUES
# -----------------------------
df["Description"] = df["Description"].fillna("Unknown Description")
df["Amount"] = df["Amount"].fillna(0)
df["Category"] = df["Category"].fillna("Uncategorized")

# -----------------------------
# REMOVE DUPLICATES
# -----------------------------
df = df.drop_duplicates()

# -----------------------------
# CONVERT AMOUNT COLUMN
# -----------------------------
df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

# Remove invalid amounts
df = df.dropna(subset=["Amount"])

# -----------------------------
# GENERATE RANDOM DATES
# -----------------------------
start_date = datetime(2026, 1, 1)

df["Date"] = [
    start_date + timedelta(days=randint(0, 364))
    for _ in range(len(df))
]

# -----------------------------
# EXTRACT MONTH
# -----------------------------
df["Month"] = df["Date"].dt.month_name()

# Month number for proper sorting
df["Month_Number"] = df["Date"].dt.month

# -----------------------------
# DATA CLEANING COMPLETED
# -----------------------------
print("\nData Cleaning Completed")
print(df.isnull().sum())

# -----------------------------
# CATEGORY SUMMARY
# -----------------------------
summary = df.groupby("Category")["Amount"].sum()

print("\nSummary of Total Amount by Category:")
print(summary)

# -----------------------------
# TOP 10 TRANSACTIONS
# -----------------------------
top_transactions = df.nlargest(10, "Amount")

print("\nTop 10 Transactions:")
print(top_transactions)

# -----------------------------
# MONTHLY SUMMARY
# -----------------------------
monthly_summary = df.groupby(
    ["Month_Number", "Month"]
)["Amount"].sum().reset_index()

# Sort months properly
monthly_summary = monthly_summary.sort_values("Month_Number")

# -----------------------------
# LINE CHART
# -----------------------------
plt.figure(figsize=(12, 6))

plt.plot(
    monthly_summary["Month"],
    monthly_summary["Amount"],
    marker='o'
)

plt.title("Monthly Financial Trend")
plt.xlabel("Month")
plt.ylabel("Amount")

plt.grid(True)

plt.show()

# -----------------------------
# BAR CHART - CATEGORY ANALYSIS
# -----------------------------
plt.figure(figsize=(10, 5))

summary.plot(kind="bar")

plt.title("Total Amount by Category")
plt.xlabel("Category")
plt.ylabel("Amount")

plt.grid(True)

plt.show()

# -----------------------------
# PIE CHART - EXPENSE DISTRIBUTION
# -----------------------------
plt.figure(figsize=(8, 8))

summary.plot(kind="pie", autopct="%1.1f%%")

plt.title("Expense Distribution by Category")

plt.ylabel("")

plt.show()