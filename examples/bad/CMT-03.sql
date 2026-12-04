WITH eligible_students AS (
    SELECT
        student_id
    FROM enrolments
    WHERE
        completed_at IS NOT NULL
        AND grade >= 50
        AND course_id NOT IN (
            SELECT
                id
            FROM courses
            WHERE
                is_pilot IS true
        )
)

SELECT
    *
FROM eligible_students;
