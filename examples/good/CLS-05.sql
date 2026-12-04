SELECT
    agency_id,
    count(id) AS total_properties
FROM properties
WHERE
    agency_id IS NOT NULL
GROUP BY agency_id;
