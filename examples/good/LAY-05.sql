SELECT
    customers.full_name,
    products.name AS product_name
FROM customers
INNER JOIN orders
    ON customers.id = orders.customer_id
    AND customers.region_code = orders.region_code
INNER JOIN products
    ON orders.product_id = products.id;
