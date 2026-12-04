CREATE TABLE students (
    id         INTEGER      NOT NULL,
    full_name  VARCHAR(255) NOT NULL,
    cohort     INTEGER      NOT NULL,
    created_at TIMESTAMP    DEFAULT CURRENT_TIMESTAMP,

    PRIMARY KEY (id),
    CONSTRAINT chk_students_cohort_min          CHECK (cohort > 2000),
    CONSTRAINT chk_students_full_name_not_empty CHECK (full_name != '')
);
