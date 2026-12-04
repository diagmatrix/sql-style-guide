SELECT
    full_name,
    /* ANSI SQL function */
    extract(YEAR FROM hired_at) AS hire_year
FROM employees;
