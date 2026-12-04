CREATE TABLE student_courses (
    id         INTEGER NOT NULL,
    student_id INTEGER NOT NULL,
    course_id  INTEGER NOT NULL,

    PRIMARY KEY (id),
    FOREIGN KEY (student_id) REFERENCES students (id),
    FOREIGN KEY (course_id) REFERENCES courses (id)
);

CREATE TABLE actor_films (
    id       INTEGER NOT NULL,
    actor_id INTEGER NOT NULL,
    film_id  INTEGER NOT NULL,

    PRIMARY KEY (id),
    FOREIGN KEY (actor_id) REFERENCES actors (id),
    FOREIGN KEY (film_id) REFERENCES films (id)
);
