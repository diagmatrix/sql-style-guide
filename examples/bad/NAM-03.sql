CREATE TABLE "Enrolments" (
    id            INTEGER,
    1st_grade     NUMERIC(4, 2),
    student__name VARCHAR,
    course_id_    INTEGER,
    "Is Active"   BOOLEAN,
    createdat     TIMESTAMP,

    PRIMARY KEY (id)
);
