SELECT
    student_id,
    course_id
FROM enrolments
WHERE
    status = 'active'
UNION
SELECT
    student_id,
    course_id
FROM archived_enrolments
WHERE
    status = 'active';
