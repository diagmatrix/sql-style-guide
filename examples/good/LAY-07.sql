WITH active_customers AS (
    SELECT
        id,
        full_name
    FROM customers
    WHERE
        is_active IS true
),

recent_orders AS (
    SELECT
        customer_id,
        total_amount
    FROM orders
    WHERE
        created_at > DATE '2024-01-01'
)

SELECT
    active_customers.full_name,
    recent_orders.total_amount
FROM active_customers
INNER JOIN recent_orders
    ON active_customers.id = recent_orders.customer_id;
