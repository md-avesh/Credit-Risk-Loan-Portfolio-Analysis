-- ===================================
-- -- 1. Database Creation
-- ===================================

CREATE DATABASE credit_risk_loan;

-- ====================================
-- 2. Select Database
-- ====================================

USE credit_risk_loan;

-- ======================================
-- -- 3. Create Main Table
-- ======================================

CREATE TABLE loan_risk_data (
    person_age INT,
    person_income BIGINT,
    person_home_ownership VARCHAR(20),
    person_emp_length DECIMAL(5,2),
    loan_intent VARCHAR(30),
    loan_grade VARCHAR(5),
    loan_amnt INT,
    loan_int_rate DECIMAL(5,2),
    loan_status TINYINT,
    loan_percent_income DECIMAL(6,4),
    cb_person_default_on_file CHAR(1),
    cb_person_cred_hist_length INT
);

