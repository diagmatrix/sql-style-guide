SELECT
    schools.name    AS school_name,
    districts.name  AS district_name,
    schools.address AS school_address
FROM schools
INNER JOIN school_district_areas AS districts
    ON schools.district_code = districts.code;
