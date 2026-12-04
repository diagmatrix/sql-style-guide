SELECT
    customer_id,
    product_id
FROM orders
GROUP BY customer_id, product_id;
