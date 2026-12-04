CREATE TABLE products (
    id    INTEGER NOT NULL,
    sku   TEXT    NOT NULL,
    price NUMERIC NOT NULL,

    PRIMARY KEY (id),
    CHECK (price > 0)
);
