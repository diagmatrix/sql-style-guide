SELECT
    full_name,
    is_active
FROM users
WHERE
    is_active = 1
    AND is_verified = 0;
