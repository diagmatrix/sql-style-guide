SELECT
    school_id,
    cohort,
    count(student_id) AS total_students,
    avg(score)        AS average_score
FROM students
GROUP BY school_id, cohort;
