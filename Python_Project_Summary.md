# CREDIT RISK & LOAN PORTFOLIO ANALYSIS
## Python Project Summary

### 1. Project Overview

This project analyzes a loan portfolio dataset to understand borrower characteristics, loan distribution, and observed credit default patterns.

Python was used for data inspection, validation, exploratory data analysis (EDA), business insights, and data visualization.

### 2. Dataset Overview

- **Total Records:** 32,416
- **Total Columns:** 12
- **Missing Values:** 0
- **Duplicate Records:** 0
- **Target Variable:** `loan_status`
- **Non-Defaulted Status:** 0
- **Defaulted Status:** 1

### 3. Tools & Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

### 4. Data Inspection & Validation

The dataset was inspected for:
- Data types and structure
- Missing values
- Duplicate records
- Statistical summaries
- Categorical distributions
- Invalid and logically inconsistent values
- Extreme age and employment-length observations

All major logical validation checks passed.

Five records contained borrower ages above 100, and two records contained employment lengths above 60 years. These observations were retained and flagged for further investigation rather than automatically deleted.

### 5. Exploratory Data Analysis

The following areas were analyzed:

1. Overall Loan Portfolio
2. Loan Default Distribution
3. Credit Grade Analysis
4. Loan Purpose Analysis
5. Home Ownership Analysis
6. Borrower Age Group Analysis
7. Income Group Analysis
8. Loan Amount Analysis
9. Historical Default Analysis
10. Interest Rate Analysis
11. Loan-to-Income Analysis

The Python analysis results were cross-checked against the SQL analysis.

### 6. Key Portfolio Metrics

| Metric | Result |
|---|---:|
| Total Applications | 32,416 |
| Defaulted Loans | 7,089 |
| Non-Defaulted Loans | 25,327 |
| Default Rate | 21.87% |
| Non-Default Rate | 78.13% |
| Average Loan Amount | 9,593.85 |
| Total Loan Amount | 310,994,100.00 |
| Average Interest Rate | 11.01% |
| Average Loan-to-Income Ratio | 17.02% |

*Currency denomination is not specified in the source dataset.*

### 7. Key Business Insights

**Credit Grade**
- Grade G recorded the highest observed default rate at 98.44%.
- Grade A recorded the lowest at 9.96%.
- Grade G has only 64 applications, so its rate should be interpreted cautiously.

**Loan Purpose**
- Debt Consolidation recorded the highest default rate at 28.68%.
- Venture recorded the lowest at 14.85%.

**Home Ownership**
- RENT recorded a default rate of 31.61%.
- OWN recorded a default rate of 7.49%.

**Income Group**
- Below30K recorded the highest default rate at 47.20%.
- 100K+ recorded the lowest at 8.94%.

**Loan Amount**
- 20K+ recorded the highest default rate at 33.78%.

**Historical Default**
- Borrowers with a historical default record (Y) recorded a 37.87% current default rate.
- Borrowers without a historical default record (N) recorded an 18.43% rate.

**Interest Rate**
- The 16%+ category recorded a 63.32% default rate.

**Loan-to-Income**
- Above30% recorded the highest default rate at 70.44%.

### 8. Python Data Visualizations

A total of nine visualizations were created and saved in the `07_Visuals` folder.

1. Overall Loan Default Distribution
2. Credit Grade vs Default Rate
3. Loan Purpose vs Default Rate
4. Home Ownership vs Default Rate
5. Income Group vs Default Rate
6. Loan Amount vs Default Rate
7. Historical Default vs Default Rate
8. Interest Rate vs Default Rate
9. Loan-to-Income vs Default Rate

All nine visualization files were successfully verified.

### 9. Business Recommendations

Based on the observed portfolio patterns:

- Give additional attention to applications in higher-risk credit grade categories.
- Review borrower affordability and repayment capacity.
- Examine high loan-to-income segments carefully.
- Consider historical default records during credit risk assessment.
- Monitor higher interest rate and larger loan amount segments.
- Interpret smaller sample categories cautiously.

These observations describe associations in the available dataset. They do not establish causation or predict the default probability of an individual borrower.

### 10. Project Limitations

- The analysis is based on the available historical dataset.
- The dataset does not contain a complete loan repayment timeline.
- Loan recovery information is unavailable.
- Branch-level and geographical analysis is outside the dataset scope.
- No predictive machine learning model was developed in this Python phase.
- Extreme observations were retained rather than automatically removed.

### 11. Final Outcome

The Python phase successfully completed data inspection, validation, exploratory analysis, business insights, and nine visualizations.

The results were cross-checked with SQL analysis, providing consistent portfolio-level findings.

**Python Analysis Status: COMPLETED**