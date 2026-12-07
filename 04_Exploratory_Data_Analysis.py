
# CREDIT RISK & LOAN PORTFOLIO ANALYSIS
# Python Exploratory Data Analysis

import os
import pandas as pd
import numpy as np

PROJECT_PATH = r"C:\Users\MD Avesh\OneDrive\Desktop\Credit-Risk-Loan-Portfolio-Analysis"
DATA_PATH = os.path.join(PROJECT_PATH, "02_Excel_Power_Query", "credit_risk_cleaned.csv")

df = pd.read_csv(DATA_PATH)

# Overall Portfolio Analysis
overall_kpis = {
    "Total_Applications": len(df),
    "Non_Defaulted_Loans": (df["loan_status"] == 0).sum(),
    "Defaulted_Loans": (df["loan_status"] == 1).sum(),
    "Default_Rate": round(df["loan_status"].mean() * 100, 2),
    "Average_Loan_Amount": round(df["loan_amnt"].mean(), 2),
    "Total_Loan_Amount": df["loan_amnt"].sum(),
    "Average_Interest_Rate": round(df["loan_int_rate"].mean(), 2),
    "Average_Loan_Income_Ratio": round(df["loan_percent_income"].mean() * 100, 2),
    "Average_Age": round(df["person_age"].mean(), 2)
}

print("OVERALL PORTFOLIO ANALYSIS")
print(pd.Series(overall_kpis))

# Default Analysis
default_analysis = df["loan_status"].value_counts().sort_index()
print("\nDEFAULT ANALYSIS")
print(default_analysis)

# Credit Grade Analysis
grade_analysis = df.groupby("loan_grade").agg(
    Total_Applications=("loan_status", "count"),
    Defaulted_Loans=("loan_status", "sum")
)
grade_analysis["Default_Rate"] = (
    grade_analysis["Defaulted_Loans"] /
    grade_analysis["Total_Applications"] * 100
).round(2)
print("\nCREDIT GRADE ANALYSIS")
print(grade_analysis)

# Loan Purpose Analysis
purpose_analysis = df.groupby("loan_intent").agg(
    Total_Applications=("loan_status", "count"),
    Defaulted_Loans=("loan_status", "sum")
)
purpose_analysis["Default_Rate"] = (
    purpose_analysis["Defaulted_Loans"] /
    purpose_analysis["Total_Applications"] * 100
).round(2)
print("\nLOAN PURPOSE ANALYSIS")
print(purpose_analysis)

# Home Ownership Analysis
home_ownership_analysis = df.groupby("person_home_ownership").agg(
    Total_Applications=("loan_status", "count"),
    Defaulted_Loans=("loan_status", "sum")
)
home_ownership_analysis["Default_Rate"] = (
    home_ownership_analysis["Defaulted_Loans"] /
    home_ownership_analysis["Total_Applications"] * 100
).round(2)
print("\nHOME OWNERSHIP ANALYSIS")
print(home_ownership_analysis)

# Age Group Analysis
df["age_group"] = pd.cut(
    df["person_age"],
    bins=[0, 24, 34, 44, 54, float("inf")],
    labels=["Under25", "25-34", "35-44", "45-54", "55+"]
)

# Income Group Analysis
df["income_group"] = pd.cut(
    df["person_income"],
    bins=[0, 30000, 60000, 100000, float("inf")],
    labels=["Below30K", "30-60K", "60-100K", "100K+"],
    right=False
)

# Loan Amount Analysis
df["loan_amount_group"] = pd.cut(
    df["loan_amnt"],
    bins=[0, 5000, 10000, 20000, float("inf")],
    labels=["Below5K", "5-10K", "10-20K", "20K+"],
    right=False
)

# Historical Default Analysis
historical_default_analysis = df.groupby(
    "cb_person_default_on_file"
).agg(
    Total_Applications=("loan_status", "count"),
    Defaulted_Loans=("loan_status", "sum")
)

# Interest Rate Analysis
df["interest_rate_group"] = pd.cut(
    df["loan_int_rate"],
    bins=[0, 8, 12, 16, float("inf")],
    labels=["Below8%", "8-12%", "12-16%", "16%+"],
    right=False
)

# Loan-to-Income Analysis
df["loan_income_group"] = pd.cut(
    df["loan_percent_income"],
    bins=[0, 0.10, 0.20, 0.30, float("inf")],
    labels=["0-10%", "10-20%", "20-30%", "Above30%"],
    right=True,
    include_lowest=True
)

# Final EDA Validation
eda_validation = {
    "Overall Portfolio": len(df),
    "Default Analysis": len(df),
    "Credit Grade": df.groupby("loan_grade", observed=True).size().sum(),
    "Loan Purpose": df.groupby("loan_intent", observed=True).size().sum(),
    "Home Ownership": df.groupby("person_home_ownership", observed=True).size().sum(),
    "Age Group": df.groupby("age_group", observed=True).size().sum(),
    "Income Group": df.groupby("income_group", observed=True).size().sum(),
    "Loan Amount": df.groupby("loan_amount_group", observed=True).size().sum(),
    "Historical Default": df.groupby("cb_person_default_on_file", observed=True).size().sum(),
    "Interest Rate": df.groupby("interest_rate_group", observed=True).size().sum(),
    "Loan-to-Income": df.groupby("loan_income_group", observed=True).size().sum()
}

eda_validation_df = pd.DataFrame({
    "Analysis_Name": list(eda_validation.keys()),
    "Total_Applications": list(eda_validation.values())
})

eda_validation_df["Validation_Status"] = (
    eda_validation_df["Total_Applications"] == len(df)
).map({True: "PASS", False: "FAIL"})

print("\nFINAL EDA VALIDATION")
print(eda_validation_df.to_string(index=False))
