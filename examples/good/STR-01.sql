WITH customer_orders AS (
    SELECT
        customers.full_name,
        count(orders.id) AS total_orders
    FROM customers
    INNER JOIN orders
        ON customers.id = orders.customer_id
    WHERE
        customers.is_active IS true
    GROUP BY customers.full_name
)

SELECT
    full_name,
    total_orders
FROM customer_orders
WHERE
    total_orders > 3;
