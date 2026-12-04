WITH active_students AS (
    SELECT
        id,
        full_name
    FROM students
    WHERE
        is_active IS true
),

student_course_counts AS (
    SELECT
        student_id,
        count(course_id) AS total_courses
    FROM enrolments
    GROUP BY student_id
)

SELECT
    active_students.full_name,
    student_course_counts.total_courses
FROM active_students
INNER JOIN student_course_counts
    ON active_students.id = student_course_counts.student_id;
