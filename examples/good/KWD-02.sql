SELECT
    stores.city,
    employees.full_name
FROM stores
INNER JOIN employees
    ON stores.id = employees.store_id
WHERE
    employees.hire_year > 2020;
