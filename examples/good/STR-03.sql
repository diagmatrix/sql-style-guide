WITH active_students AS (
    SELECT
        id,
        full_name
    FROM students
    WHERE
        is_active IS true
),

student_enrolments AS (
    SELECT
        active_students.full_name,
        enrolments.course_id,
        enrolments.id AS enrolment_id
    FROM active_students
    INNER JOIN enrolments
        ON active_students.id = enrolments.student_id
),

student_scores AS (
    SELECT
        student_enrolments.full_name,
        avg(assessments.score) AS average_score,
        max(assessments.score) AS top_score
    FROM student_enrolments
    INNER JOIN assessments
        ON student_enrolments.enrolment_id = assessments.enrolment_id
    GROUP BY student_enrolments.full_name
)

SELECT
    *
FROM student_scores;
