/* A view that just mirrors the base table with no added value */
CREATE VIEW students_view AS
SELECT
    id,
    full_name,
    cohort,
    school_id,
    is_active
FROM students;
