SELECT
    agency_id,
    count(id) AS total_properties
FROM properties
GROUP BY agency_id
HAVING
    agency_id IS NOT NULL;
