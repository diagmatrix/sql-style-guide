CREATE TABLE projects (
    id        INTEGER NOT NULL,
    name      TEXT    NOT NULL,
    client_id INTEGER NOT NULL,

    PRIMARY KEY (id),
    FOREIGN KEY (client_id) REFERENCES clients (id)
);
