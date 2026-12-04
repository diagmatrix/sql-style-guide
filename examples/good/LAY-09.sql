SELECT
    region,
    count(*)     AS total_sales,
    avg(amount)  AS average_amount,
    max(sold_at) AS last_sold_at
FROM sales
GROUP BY region;
