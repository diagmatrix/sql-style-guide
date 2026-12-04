SELECT
    full_name,
    row_number() OVER (PARTITION BY department_id ORDER BY salary DESC) AS salary_rank
FROM employees;

SELECT
    ticker,
    avg(close_price) OVER (
        PARTITION BY ticker, exchange
        ORDER BY traded_on
        ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
    ) AS rolling_average_price
FROM stock_prices;
