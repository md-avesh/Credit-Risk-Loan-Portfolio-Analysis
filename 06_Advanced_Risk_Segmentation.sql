USE credit_risk_loan;

-- =============================================
-- 1. Interest Rate Risk Analysis
-- =============================================

SELECT
    CASE
        WHEN loan_int_rate < 8 THEN 'Below 8%'
        WHEN loan_int_rate < 12 THEN '8%-12%'
        WHEN loan_int_rate < 16 THEN '12%-16%'
        ELSE '16%+'
    END AS interest_rate_group,
    COUNT(*) AS total_applications,
    SUM(loan_status = 1) AS defaults,
    ROUND(AVG(loan_status) * 100, 2) AS default_rate_pct
FROM loan_risk_data
GROUP BY interest_rate_group
ORDER BY MIN(loan_int_rate);


-- =============================================
-- 2. Loan-to-Income Risk Analysis
-- =============================================

SELECT
    CASE
        WHEN loan_percent_income <= 0.10 THEN '0%-10%'
        WHEN loan_percent_income <= 0.20 THEN '10%-20%'
        WHEN loan_percent_income <= 0.30 THEN '20%-30%'
        ELSE 'Above 30%'
    END AS loan_income_group,
    COUNT(*) AS total_applications,
    SUM(loan_status = 1) AS defaults,
    ROUND(AVG(loan_status) * 100, 2) AS default_rate_pct
FROM loan_risk_data
GROUP BY loan_income_group
ORDER BY MIN(loan_percent_income);


-- =============================================
-- 3. Top 10 Highest Loan-to-Income Risk Records
-- =============================================

SELECT
    person_age,
    person_income,
    loan_amnt,
    loan_int_rate,
    loan_percent_income,
    loan_grade,
    loan_status
FROM loan_risk_data
ORDER BY
    loan_percent_income DESC,
    loan_int_rate DESC
LIMIT 10;