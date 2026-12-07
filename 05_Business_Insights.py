
import pandas as pd
import os

PROJECT_PATH = r"C:\Users\MD Avesh\OneDrive\Desktop\Credit-Risk-Loan-Portfolio-Analysis"

DATA_PATH = os.path.join(
    PROJECT_PATH,
    "02_Excel_Power_Query",
    "credit_risk_cleaned.csv"
)

df = pd.read_csv(DATA_PATH)

# 1. Overall Portfolio Insights

total_applications = len(df)
defaulted_loans = (df["loan_status"] == 1).sum()
non_defaulted_loans = (df["loan_status"] == 0).sum()

default_rate = defaulted_loans / total_applications * 100

print("OVERALL PORTFOLIO INSIGHTS")
print("=" * 60)
print(f"Total Applications: {total_applications:,}")
print(f"Defaulted Loans: {defaulted_loans:,}")
print(f"Non-Defaulted Loans: {non_defaulted_loans:,}")
print(f"Default Rate: {default_rate:.2f}%")

# 2. Credit Grade Insights

def print_segment_insights(column, title):
    result = df.groupby(column).agg(
        Total_Applications=("loan_status", "count"),
        Defaulted_Loans=("loan_status", "sum")
    )

    result["Non_Defaulted_Loans"] = (
        result["Total_Applications"] - result["Defaulted_Loans"]
    )

    result["Default_Rate"] = (
        result["Defaulted_Loans"] /
        result["Total_Applications"] * 100
    ).round(2)

    result = result.sort_values(
        by="Default_Rate",
        ascending=False
    )

    print(f"\n{title}")
    print("=" * 60)
    print(result)

print_segment_insights("loan_grade", "CREDIT GRADE INSIGHTS")
print_segment_insights("loan_intent", "LOAN PURPOSE INSIGHTS")
print_segment_insights(
    "person_home_ownership",
    "HOME OWNERSHIP INSIGHTS"
)
print_segment_insights(
    "cb_person_default_on_file",
    "HISTORICAL DEFAULT INSIGHTS"
)

# 3. Income Group Insights

df["income_group"] = pd.cut(
    df["person_income"],
    bins=[0, 30000, 60000, 100000, float("inf")],
    labels=["Below30K", "30-60K", "60-100K", "100K+"],
    right=False
)

print_segment_insights("income_group", "INCOME GROUP INSIGHTS")

# 4. Loan Amount Insights

df["loan_amount_group"] = pd.cut(
    df["loan_amnt"],
    bins=[0, 5000, 10000, 20000, float("inf")],
    labels=["Below5K", "5-10K", "10-20K", "20K+"],
    right=False
)

print_segment_insights(
    "loan_amount_group",
    "LOAN AMOUNT INSIGHTS"
)

# 5. Interest Rate Insights

df["interest_rate_group"] = pd.cut(
    df["loan_int_rate"],
    bins=[0, 8, 12, 16, float("inf")],
    labels=["Below8%", "8-12%", "12-16%", "16%+"],
    right=False
)

print_segment_insights(
    "interest_rate_group",
    "INTEREST RATE INSIGHTS"
)

# 6. Loan-to-Income Insights

df["loan_income_group"] = pd.cut(
    df["loan_percent_income"],
    bins=[0, 0.10, 0.20, 0.30, float("inf")],
    labels=["0-10%", "10-20%", "20-30%", "Above30%"],
    right=True,
    include_lowest=True
)

print_segment_insights(
    "loan_income_group",
    "LOAN-TO-INCOME INSIGHTS"
)

print("\nBUSINESS INSIGHTS ANALYSIS COMPLETED SUCCESSFULLY.")
