CREATE TABLE enrolments (
    id           INTEGER,
    final_grade  NUMERIC(4, 2),
    student_name VARCHAR,
    course_id    INTEGER,
    is_active    BOOLEAN,
    created_at   TIMESTAMP,

    PRIMARY KEY (id)
);
