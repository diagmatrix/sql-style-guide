SELECT
    full_name,
    is_active
FROM users
WHERE
    is_active IS true
    AND is_verified IS false;
