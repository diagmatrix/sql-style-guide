SELECT
    *
FROM users
WHERE
    is_active
    AND NOT is_premium;
