USE credit_risk_loan;

-- =========================================
-- 1. CTE: Grade-wise Default Analysis
-- =========================================

WITH grade_analysis AS (
    SELECT
        loan_grade,
        COUNT(*) AS total_applications,
        SUM(loan_status = 1) AS defaults,
        ROUND(AVG(loan_status) * 100, 2) AS default_rate
    FROM loan_risk_data
    GROUP BY loan_grade
)
SELECT
    *,
    RANK() OVER (ORDER BY default_rate DESC) AS risk_rank
FROM grade_analysis
ORDER BY risk_rank;


-- =========================================
-- 2. Window Function: Grade-wise Comparison
-- =========================================

WITH grade_summary AS (
    SELECT
        loan_grade,
        COUNT(*) AS total_applications,
        SUM(loan_status = 1) AS defaulted_loans,
        ROUND(AVG(loan_status) * 100, 2) AS grade_default_rate
    FROM loan_risk_data
    GROUP BY loan_grade
)
SELECT
    loan_grade,
    total_applications,
    defaulted_loans,
    grade_default_rate,
    ROUND(
        SUM(defaulted_loans) OVER () * 100.0 /
        SUM(total_applications) OVER (), 2
    ) AS overall_default_rate
FROM grade_summary
ORDER BY loan_grade;


-- =========================================
-- 3. CTE + DENSE_RANK: Loan Purpose Risk Ranking
-- =========================================

WITH purpose_analysis AS (
    SELECT
        loan_intent,
        COUNT(*) AS applications,
        ROUND(AVG(loan_status) * 100, 2) AS default_rate
    FROM loan_risk_data
    GROUP BY loan_intent
)
SELECT
    *,
    DENSE_RANK() OVER (ORDER BY default_rate DESC) AS risk_rank
FROM purpose_analysis
ORDER BY risk_rank;