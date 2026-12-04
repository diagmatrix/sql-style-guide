WITH active_students AS (
    SELECT
        id,
        full_name
    FROM students
    WHERE
        is_active IS true
)

SELECT
    active_students.full_name,
    count(enrolments.course_id) AS total_courses
FROM active_students
INNER JOIN enrolments
    ON active_students.id = enrolments.student_id
GROUP BY active_students.full_name;
