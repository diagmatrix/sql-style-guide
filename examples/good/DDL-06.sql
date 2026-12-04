CREATE TABLE suppliers (
    id         INTEGER NOT NULL,
    email      TEXT    NOT NULL,
    vat_number TEXT    NOT NULL,

    PRIMARY KEY (id),
    CONSTRAINT chk_suppliers_email_format      CHECK (email LIKE '%@%.%'),
    CONSTRAINT chk_suppliers_vat_number_format CHECK (vat_number SIMILAR TO '[A-Z]{2}[0-9]{9}')
);
