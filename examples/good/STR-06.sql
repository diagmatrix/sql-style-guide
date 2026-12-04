SELECT
    drivers.full_name,
    deliveries.tracking_code
FROM drivers
INNER JOIN deliveries
    ON drivers.id = deliveries.driver_id
WHERE
    drivers.is_active IS true
    AND deliveries.delivered_at IS NOT NULL;
