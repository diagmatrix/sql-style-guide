CREATE TABLE invoices (
    id       INTEGER   NOT NULL,
    order_id INTEGER   NOT NULL,
    amount   FLOAT     NOT NULL,
    discount REAL      NOT NULL,
    paid_at  TIMESTAMP NOT NULL,

    PRIMARY KEY (id)
);
