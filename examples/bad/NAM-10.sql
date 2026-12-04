WITH tmp AS (
    SELECT
        id,
        full_name
    FROM students
    WHERE
        is_active IS true
),

d AS (
    SELECT
        student_id,
        count(course_id) AS total_courses
    FROM enrolments
    GROUP BY student_id
)

SELECT
    tmp.full_name,
    d.total_courses
FROM tmp
INNER JOIN d
    ON tmp.id = d.student_id;
