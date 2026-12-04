SELECT
    department_id,
    count(id) AS total_employees
FROM employees
WHERE
    hire_year > 2020
GROUP BY department_id;
