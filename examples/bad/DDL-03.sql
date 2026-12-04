CREATE TABLE loans (
    PRIMARY KEY (member_id, book_id),
    member_id   INTEGER   NOT NULL,
    book_id     INTEGER   NOT NULL,
    borrowed_at TIMESTAMP NOT NULL,
    FOREIGN KEY (member_id) REFERENCES members (id)
);
