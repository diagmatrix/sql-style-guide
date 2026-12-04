SELECT
    schools.address,
    schools.urn AS school_urn
FROM schools
WHERE
    schools.cohort > 2024;
