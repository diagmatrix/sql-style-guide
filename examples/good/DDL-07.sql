CREATE VIEW active_employees AS
SELECT
    id,
    full_name,
    job_title,
    department_id
FROM employees
WHERE
    is_active IS true;
