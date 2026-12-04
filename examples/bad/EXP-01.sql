SELECT
    *
FROM orders
WHERE
    quantity >= 10
    AND quantity <= 50
    AND (
        status = 'shipped'
        OR status = 'pending'
        OR status = 'returned'
    );
