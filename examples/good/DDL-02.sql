CREATE TABLE products (
    id    INTEGER NOT NULL,
    sku   TEXT    NOT NULL,
    price NUMERIC NOT NULL,

    PRIMARY KEY (id),
    CONSTRAINT chk_products_price_min CHECK (price > 0)
);
