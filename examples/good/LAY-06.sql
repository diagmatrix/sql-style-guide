WITH active_drivers AS (
    SELECT
        id,
        full_name
    FROM drivers
    WHERE
        is_active IS true
)

SELECT
    *
FROM active_drivers;
