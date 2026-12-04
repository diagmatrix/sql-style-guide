CREATE TABLE loans (
    member_id   INTEGER   NOT NULL,
    book_id     INTEGER   NOT NULL,
    borrowed_at TIMESTAMP NOT NULL,

    PRIMARY KEY (member_id, book_id),
    FOREIGN KEY (member_id) REFERENCES members (id)
);
