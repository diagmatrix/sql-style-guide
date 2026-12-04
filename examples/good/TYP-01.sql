CREATE TABLE invoices (
    id       INTEGER        NOT NULL,
    order_id INTEGER        NOT NULL,
    amount   NUMERIC(10, 2) NOT NULL,
    discount DECIMAL(5, 2)  NOT NULL,
    paid_at  TIMESTAMP      NOT NULL,

    PRIMARY KEY (id)
);
