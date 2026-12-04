SELECT
    extract(YEAR FROM sold_at) AS sale_year,
    count(id)                  AS total_sales
FROM sales
GROUP BY sale_year;
