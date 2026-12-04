CREATE TABLE enrolments (
    student_id  INTEGER   NOT NULL,
    course_id   INTEGER   NOT NULL,
    enrolled_at TIMESTAMP NOT NULL,

    PRIMARY KEY (student_id, course_id)
);
