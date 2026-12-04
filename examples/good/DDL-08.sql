/* A view that encapsulates a meaningful, reusable definition */
CREATE VIEW active_students_with_school AS
SELECT
    students.id,
    students.full_name,
    students.cohort,
    schools.name AS school_name
FROM students
INNER JOIN schools
    ON students.school_id = schools.id
WHERE
    students.is_active IS true;
