USE credit_risk_loan;

-- ==============================================
-- 1. Age Group Analysis
-- ==============================================

SELECT
    CASE
        WHEN person_age < 25 THEN 'Under 25'
        WHEN person_age BETWEEN 25 AND 34 THEN '25-34'
        WHEN person_age BETWEEN 35 AND 44 THEN '35-44'
        WHEN person_age BETWEEN 45 AND 54 THEN '45-54'
        ELSE '55+'
    END AS age_group,
    COUNT(*) AS total_applications,
    SUM(loan_status = 1) AS defaults,
    ROUND(AVG(loan_status) * 100, 2) AS default_rate_pct
FROM loan_risk_data
GROUP BY age_group
ORDER BY MIN(person_age);


-- ==============================================
-- 2. Income Group Analysis
-- ==============================================

SELECT
    CASE
        WHEN person_income < 30000 THEN 'Below 30K'
        WHEN person_income < 60000 THEN '30K-60K'
        WHEN person_income < 100000 THEN '60K-100K'
        ELSE '100K+'
    END AS income_group,
    COUNT(*) AS total_applications,
    SUM(loan_status = 1) AS defaults,
    ROUND(AVG(loan_status) * 100, 2) AS default_rate_pct
FROM loan_risk_data
GROUP BY income_group
ORDER BY MIN(person_income);


-- ==============================================
-- 3. Loan Amount Category Analysis
-- ==============================================

SELECT
    CASE
        WHEN loan_amnt < 5000 THEN 'Below 5K'
        WHEN loan_amnt < 10000 THEN '5K-10K'
        WHEN loan_amnt < 20000 THEN '10K-20K'
        ELSE '20K+'
    END AS loan_amount_group,
    COUNT(*) AS total_applications,
    SUM(loan_status = 1) AS defaults,
    ROUND(AVG(loan_status) * 100, 2) AS default_rate_pct
FROM loan_risk_data
GROUP BY loan_amount_group
ORDER BY MIN(loan_amnt);


-- ==============================================
-- 4. Historical Default Analysis
-- ==============================================

SELECT
    cb_person_default_on_file AS historical_default,
    COUNT(*) AS total_applications,
    SUM(loan_status = 1) AS defaults,
    ROUND(AVG(loan_status) * 100, 2) AS default_rate_pct
FROM loan_risk_data
GROUP BY cb_person_default_on_file
ORDER BY historical_default;