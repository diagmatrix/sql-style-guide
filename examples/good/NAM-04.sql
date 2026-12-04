CREATE TABLE employees (
    id         INTEGER NOT NULL,
    first_name VARCHAR(100),
    last_name  VARCHAR(100),
    team_name  VARCHAR(100),

    PRIMARY KEY (id)
);

CREATE TABLE merge_requests (
    id               INTEGER NOT NULL,
    source_branch_id INTEGER NOT NULL,
    target_branch_id INTEGER NOT NULL,

    PRIMARY KEY (id)
);
