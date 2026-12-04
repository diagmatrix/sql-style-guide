SELECT
    customers.full_name                   AS customer_name,
    coalesce(sum(transactions.amount), 0) AS total_amount
FROM customers
LEFT JOIN archived_transactions AS transactions
    ON customers.id = transactions.customer_id
GROUP BY customers.full_name;
