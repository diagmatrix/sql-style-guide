CREATE TABLE discounts (
    id           INTEGER NOT NULL,
    product_id   INTEGER NOT NULL,
    percentage   NUMERIC NOT NULL,
    min_quantity INTEGER NOT NULL,

    PRIMARY KEY (id),
    CONSTRAINT chk_discount_values CHECK (percentage >= 0 AND percentage <= 100 AND min_quantity > 0)
);
