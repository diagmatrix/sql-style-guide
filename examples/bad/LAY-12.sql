SELECT
    *
FROM properties
WHERE
    price > 200000 AND
    is_available IS true AND
    city IS NOT NULL;
