SELECT
    enrolments.participant_id,
    enrolments.created_at AS enrolment_created_at,
    courses.name          AS course_name,
    courses.created_at    AS course_created_at,
    courses.cohort
FROM enrolments
INNER JOIN courses
    ON enrolments.course_id = courses.id;
