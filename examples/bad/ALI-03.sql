SELECT
    s.name    AS school_name,
    sda.name  AS district_name,
    s.address AS school_address
FROM schools AS s
INNER JOIN school_district_areas AS sda
    ON s.district_code = sda.code;
