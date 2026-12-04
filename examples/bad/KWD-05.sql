CREATE TABLE users (
    id         integer      PRIMARY KEY,
    email      varchar(255) NOT NULL,
    created_at timestamp    DEFAULT CURRENT_TIMESTAMP,
    is_active  boolean      NOT NULL
);
