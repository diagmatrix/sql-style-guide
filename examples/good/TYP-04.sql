SELECT
    *
FROM flights
WHERE
    departed_at > DATE '2024-09-01'
    AND arrived_at < TIMESTAMP '2025-07-31T23:59:59';
