SELECT
    customers.full_name,
    orders.total_amount
FROM customers
INNER JOIN orders
    ON customers.id = orders.customer_id;
