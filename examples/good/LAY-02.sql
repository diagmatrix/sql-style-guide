SELECT
    full_name,
    email
FROM employees
WHERE
    hire_year > 2020
GROUP BY full_name, email;
