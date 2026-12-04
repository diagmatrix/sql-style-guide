SELECT
    *
FROM orders
WHERE
    quantity BETWEEN 10 AND 50
    AND status IN ('shipped', 'pending', 'returned');
