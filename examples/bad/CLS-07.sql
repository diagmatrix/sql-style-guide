SELECT
    count(student_id) AS total_students,
    avg(score)        AS average_score,
    school_id,
    cohort
FROM students
GROUP BY school_id, cohort;
