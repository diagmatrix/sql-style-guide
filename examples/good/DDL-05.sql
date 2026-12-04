CREATE TABLE discounts (
    id           INTEGER NOT NULL,
    product_id   INTEGER NOT NULL,
    percentage   NUMERIC NOT NULL,
    min_quantity INTEGER NOT NULL,

    PRIMARY KEY (id),
    CONSTRAINT chk_discounts_percentage_min   CHECK (percentage >= 0),
    CONSTRAINT chk_discounts_percentage_max   CHECK (percentage <= 100),
    CONSTRAINT chk_discounts_min_quantity_min CHECK (min_quantity > 0)
);
