SELECT
    count( * )         AS total_transactions,
    coalesce( fee, 0 ) AS fee
FROM transactions
WHERE
    currency IN ( 'EUR', 'USD' );
