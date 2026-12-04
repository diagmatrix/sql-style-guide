SELECT
    full_name,
    salary * 1.05 AS raised_salary,
    bonus / 12    AS monthly_bonus
FROM employees
WHERE
    salary > 30000
    AND is_active IS true;
