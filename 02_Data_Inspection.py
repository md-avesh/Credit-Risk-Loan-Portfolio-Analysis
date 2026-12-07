import os
import pandas as pd

PROJECT_PATH = r"C:\Users\MD Avesh\OneDrive\Desktop\Credit-Risk-Loan-Portfolio-Analysis"

DATA_PATH = os.path.join(
    PROJECT_PATH, "02_Excel_Power_Query", "credit_risk_cleaned.csv"
)

df = pd.read_csv(DATA_PATH)

print("DATASET INFORMATION")
print("=" * 50)
print("Dataset Shape:", df.shape)
print("\nColumn Information:")
df.info()

print("\nSTATISTICAL SUMMARY")
print(df.describe().round(2))

print("\nCATEGORICAL DISTRIBUTIONS")
for column in df.select_dtypes(include=["object", "str"]).columns:
    print(f"\n{column}")
    print(df[column].value_counts())

print("\nDATA INSPECTION COMPLETED SUCCESSFULLY.")
