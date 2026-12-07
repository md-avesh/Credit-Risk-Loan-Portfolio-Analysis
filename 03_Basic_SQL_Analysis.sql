USE credit_risk_loan;

-- =========================================
-- 1. Overall Portfolio KPIs
-- =========================================

SELECT
    COUNT(*) AS total_applications,
    SUM(loan_status = 0) AS non_defaulted_loans,
    SUM(loan_status = 1) AS defaulted_loans,

    ROUND(
        SUM(loan_status = 1) * 100.0 / COUNT(*), 2
    ) AS default_rate_pct,

    ROUND(
        SUM(loan_status = 0) * 100.0 / COUNT(*), 2
    ) AS non_default_rate_pct,

    ROUND(AVG(loan_amnt), 2) AS average_loan_amount,
    SUM(loan_amnt) AS total_loan_amount,
    ROUND(AVG(loan_int_rate), 2) AS average_interest_rate,

    ROUND(AVG(loan_percent_income) * 100, 2)
        AS average_loan_income_ratio_pct,

    ROUND(AVG(person_age), 2) AS average_borrower_age

FROM loan_risk_data;


-- =========================================
-- 2. Loan Grade-wise Default Analysis
-- =========================================

SELECT
    loan_grade,
    COUNT(*) AS total_applications,
    SUM(loan_status = 1) AS defaulted_loans,
    ROUND(AVG(loan_status) * 100, 2) AS default_rate_pct
FROM loan_risk_data
GROUP BY loan_grade
ORDER BY loan_grade;


-- =========================================
-- 3. Loan Purpose-wise Default Analysis
-- =========================================

SELECT
    loan_intent,
    COUNT(*) AS total_applications,
    SUM(loan_status = 1) AS defaulted_loans,
    ROUND(AVG(loan_status) * 100, 2) AS default_rate_pct
FROM loan_risk_data
GROUP BY loan_intent
ORDER BY default_rate_pct DESC;


-- =========================================
-- 4. Home Ownership-wise Default Analysis
-- =========================================

SELECT
    person_home_ownership,
    COUNT(*) AS total_applications,
    SUM(loan_status = 1) AS defaulted_loans,
    ROUND(AVG(loan_status) * 100, 2) AS default_rate_pct
FROM loan_risk_data
GROUP BY person_home_ownership
ORDER BY default_rate_pct DESC;