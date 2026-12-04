SELECT
    students.full_name,
    (
        assessments.exam_score * 0.5
        + assessments.coursework_score * 0.3
        + assessments.attendance_score * 0.15
        + assessments.participation_score * 0.05
    ) AS final_grade
FROM students
INNER JOIN assessments
    ON students.id = assessments.student_id;
