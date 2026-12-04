CREATE TABLE projects (
    id        INTEGER NOT NULL,
    name      TEXT    NOT NULL,
    client_id INTEGER NOT NULL,
    FOREIGN KEY (client_id) REFERENCES clients (id),
    PRIMARY KEY (id)
);
