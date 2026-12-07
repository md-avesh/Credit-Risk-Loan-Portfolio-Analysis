# Credit Risk & Loan Portfolio Analysis
## SQL Project Summary

## 1. Project Overview

This project analyzes a loan portfolio dataset to identify patterns
in borrower defaults and understand risk across different loan and
borrower segments.

SQL was used to validate the cleaned dataset, calculate portfolio
KPIs, perform segment-wise analysis, and identify higher-risk
segments.

## 2. Database Information

- Database Name: credit_risk_loan
- Main Table: loan_risk_data
- Database: MySQL
- Total Records: 32,416
- Total Columns: 12

## 3. Dataset Columns

1. person_age
2. person_income
3. person_home_ownership
4. person_emp_length
5. loan_intent
6. loan_grade
7. loan_amnt
8. loan_int_rate
9. loan_status
10. loan_percent_income
11. cb_person_default_on_file
12. cb_person_cred_hist_length

## 4. SQL Skills Applied

- Database and table creation
- Data import verification
- Data structure inspection
- NULL value validation
- Logical and categorical validation
- Aggregate functions
- GROUP BY and ORDER BY
- CASE statements
- Common Table Expressions (CTEs)
- RANK and DENSE_RANK
- Window functions
- Risk segmentation
- Top 10 record analysis

## 5. SQL Project Structure

| File | Description |
|---|---|
| 01_Database_and_Table_Setup.sql | Database and table creation |
| 02_Data_Quality_and_Validation.sql | Data quality checks |
| 03_Basic_SQL_Analysis.sql | Overall portfolio KPIs and basic segmentation |
| 04_Intermediate_SQL_Analysis.sql | Age, income, loan amount and historical default |
| 05_Advanced_SQL_Analysis.sql | CTE and window function analysis |
| 06_Advanced_Risk_Segmentation.sql | Interest rate and loan-to-income risk analysis |

## 6. Data Validation Results

- Total imported records: 32,416
- Missing values in cleaned data: 0
- Invalid loan status records: 0
- Invalid loan grade records: 0
- Invalid historical default categories: 0
- Invalid loan amount records: 0
- Invalid income records: 0
- Invalid employment length records: 0
- Invalid interest rate records: 0
- Invalid loan-to-income ratio records: 0

## 7. Overall Portfolio KPIs

| KPI | Result |
|---|---:|
| Total Applications | 32,416 |
| Non-Defaulted Loans | 25,327 |
| Defaulted Loans | 7,089 |
| Overall Default Rate | 21.87% |
| Non-Default Rate | 78.13% |
| Average Loan Amount | 9,593.85 |
| Total Loan Amount | 310,994,100 |
| Average Interest Rate | 11.01 |
| Average Loan-to-Income Ratio | 17.02% |
| Average Borrower Age | 27.75 years |

## 8. Key Business Findings

### Loan Grade Analysis

- Grade G recorded the highest default rate at 98.44%.
- Grade A recorded the lowest default rate at 9.96%.
- Default rates generally increased across higher-risk grades.

### Income Analysis

- Borrowers earning below 30K had a 47.20% default rate.
- Borrowers earning 100K or more had an 8.94% default rate.

### Historical Default Analysis

- Historical default Y group: 37.87%.
- Historical default N group: 18.43%.

### Interest Rate Risk Analysis

- Below 8%: 9.37%.
- 8%-12%: 16.84%.
- 12%-16%: 31.29%.
- 16%+: 63.32%.

### Loan-to-Income Risk Analysis

- 0%-10%: 11.75%.
- 10%-20%: 15.13%.
- 20%-30%: 22.02%.
- Above 30%: 70.44%.

### Loan Purpose Analysis

- Debt Consolidation: 28.68%.
- Medical: 26.76%.
- Home Improvement: 26.15%.
- Venture: 14.85%.

## 9. Business Recommendations

- Review higher-risk loan grades carefully.
- Consider borrower income and loan-to-income ratio during risk assessment.
- Include historical default information in borrower risk reviews.
- Monitor loans with higher interest rates.
- Use segment-level analysis to support risk monitoring and lending policy reviews.

## 10. Project Limitations

- Findings represent associations in the available dataset and do not establish causation.
- The dataset does not specify the currency denomination.
- Missing employment length and interest-rate values were replaced with their respective medians during data cleaning.
- Duplicate records were removed during data cleaning.
- The analysis is descriptive and does not constitute a predictive credit-scoring model.
- Top 10 records were selected by loan-to-income ratio, not predicted default probability.

## 11. Conclusion

SQL analysis identified meaningful differences in observed default rates
across loan grades, income groups, historical default status, interest
rate groups, loan purposes, and loan-to-income segments.

The findings can support further investigation, portfolio monitoring,
and informed lending policy reviews.

## 12. Tools Used

- MySQL
- MySQL Workbench
- SQL
- Excel
- Power Query