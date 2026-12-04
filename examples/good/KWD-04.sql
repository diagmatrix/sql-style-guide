SELECT
    warehouse_id,
    count(*)                        AS total_shipments,
    string_agg(tracking_code, ', ') AS tracking_codes
FROM shipments
GROUP BY warehouse_id;
