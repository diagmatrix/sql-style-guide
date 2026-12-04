SELECT
    full_name,
    /* Specific to PostgreSQL */
    date_part('year', hired_at) AS hire_year
FROM employees;
