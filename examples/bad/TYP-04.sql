SELECT
    *
FROM flights
WHERE
    departed_at > '01/09/2024'
    AND arrived_at < '31/07/2025 23:59:59';
