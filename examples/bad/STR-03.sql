WITH student_data AS (
    SELECT
        students.full_name,
        count(enrolments.course_id) AS total_courses,
        avg(assessments.score)      AS average_score,
        max(assessments.score)      AS top_score
    FROM students
    INNER JOIN enrolments
        ON students.id = enrolments.student_id
    INNER JOIN assessments
        ON enrolments.id = assessments.enrolment_id
    WHERE
        students.is_active IS true
    GROUP BY students.full_name
)

SELECT
    *
FROM student_data;
