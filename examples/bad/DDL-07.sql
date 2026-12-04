CREATE VIEW active_employees AS
SELECT
    *
FROM employees
WHERE
    is_active IS true;
