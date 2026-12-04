SELECT
    enrolments.pid,
    enrolments.created_at,
    tbl_courses.course_name,
    tbl_courses.date_creation,
    tbl_courses.cohort
FROM enrolments
INNER JOIN tbl_courses
    ON enrolments.course_id = tbl_courses.course_id;
