SELECT
    customers.full_name                   customer_name,
    coalesce(sum(transactions.amount), 0) total_amount
FROM customers
LEFT JOIN archived_transactions transactions
    ON customers.id = transactions.customer_id
GROUP BY customers.full_name;
