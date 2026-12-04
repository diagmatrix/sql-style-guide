SELECT
    *
FROM users
WHERE
    is_active IS true
    AND is_premium IS false;
