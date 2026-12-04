SELECT
    address,
    urn AS school_urn
FROM schools
WHERE
    cohort > 2024;
