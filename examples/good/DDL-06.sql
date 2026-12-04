CREATE TABLE suppliers (
    id      INTEGER NOT NULL,
    email   TEXT    NOT NULL,
    website TEXT    NOT NULL,

    PRIMARY KEY (id),
    CONSTRAINT chk_suppliers_email_format   CHECK (email LIKE '%@%.%'),
    CONSTRAINT chk_suppliers_website_format CHECK (website LIKE 'https://%')
);
