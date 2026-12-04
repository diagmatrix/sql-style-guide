SELECT
    *
FROM stores
JOIN employees
    ON stores.id = employees.store_id
WHERE
    employees.hire_year > 2020;
