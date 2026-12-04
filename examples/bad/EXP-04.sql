SELECT
    *
FROM orders
WHERE
    country_code <> 'ES'
    AND status <> 'cancelled';
