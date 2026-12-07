USE credit_risk_loan;

-- ==================================
-- 1. Import Verification
-- ==================================

SELECT COUNT(*) AS total_records
FROM loan_risk_data;

-- =====================================
-- 2. Database Structure Verification
-- =====================================

DESCRIBE loan_risk_data;

-- ===============================================
-- 3. Data Quality Validation: Missing Values
-- ===============================================

SELECT
    COUNT(*) AS total_records,
    SUM(person_age IS NULL) AS missing_person_age,
    SUM(person_income IS NULL) AS missing_person_income,
    SUM(person_home_ownership IS NULL) AS missing_home_ownership,
    SUM(person_emp_length IS NULL) AS missing_emp_length,
    SUM(loan_intent IS NULL) AS missing_loan_intent,
    SUM(loan_grade IS NULL) AS missing_loan_grade,
    SUM(loan_amnt IS NULL) AS missing_loan_amnt,
    SUM(loan_int_rate IS NULL) AS missing_interest_rate,
    SUM(loan_status IS NULL) AS missing_loan_status,
    SUM(loan_percent_income IS NULL) AS missing_loan_percent_income,
    SUM(cb_person_default_on_file IS NULL) AS missing_default_history,
    SUM(cb_person_cred_hist_length IS NULL) AS missing_credit_history
FROM loan_risk_data;

-- ==============================================
-- 4. Categorical & Logical Data Validation
-- ==============================================

SELECT
    SUM(loan_status NOT IN (0, 1)) AS invalid_loan_status,
    SUM(loan_grade NOT IN ('A','B','C','D','E','F','G')) AS invalid_loan_grade,
    SUM(cb_person_default_on_file NOT IN ('Y','N')) AS invalid_default_history,
    SUM(loan_amnt <= 0) AS invalid_loan_amount,
    SUM(person_age < 18) AS underage_borrowers,
    SUM(person_income <= 0) AS invalid_income,
    SUM(person_emp_length < 0) AS invalid_employment_length,
    SUM(loan_int_rate <= 0) AS invalid_interest_rate,
    SUM(loan_percent_income < 0 OR loan_percent_income > 1) AS invalid_loan_income_ratio
FROM loan_risk_data;