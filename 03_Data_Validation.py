
import os
import pandas as pd

PROJECT_PATH = r"C:\Users\MD Avesh\OneDrive\Desktop\Credit-Risk-Loan-Portfolio-Analysis"

DATA_PATH = os.path.join(
    PROJECT_PATH, "02_Excel_Power_Query", "credit_risk_cleaned.csv"
)

df = pd.read_csv(DATA_PATH)

print("DATA VALIDATION REPORT")
print("=" * 50)

# 1. Dataset dimensions
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

# 2. Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# 3. Duplicate records
print("\nDuplicate Records:", df.duplicated().sum())

# 4. Logical validation checks
checks = {
    "Invalid loan status": ~df["loan_status"].isin([0, 1]),
    "Invalid loan grade": ~df["loan_grade"].isin(list("ABCDEFG")),
    "Invalid historical default": ~df["cb_person_default_on_file"].isin(["Y", "N"]),
    "Loan amount <= 0": df["loan_amnt"] <= 0,
    "Borrower age < 18": df["person_age"] < 18,
    "Income <= 0": df["person_income"] <= 0,
    "Employment length < 0": df["person_emp_length"] < 0,
    "Interest rate <= 0": df["loan_int_rate"] <= 0,
    "Loan-to-income outside 0-1": ~df["loan_percent_income"].between(0, 1)
}

print("\nLOGICAL VALIDATION")
for name, condition in checks.items():
    print(f"{name}: {condition.sum()}")

# 5. Extreme-value review (not automatic deletion)
print("\nEXTREME VALUES")
print("Borrower age > 100:", (df["person_age"] > 100).sum())
print("Employment length > 60:", (df["person_emp_length"] > 60).sum())

print("\nDATA VALIDATION COMPLETED SUCCESSFULLY.")
