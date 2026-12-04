SELECT
    name,
    price,
    /* Spanish prices include 21% VAT: remove it to get the net price */
    price / 1.21 AS net_price
FROM products
WHERE
    country_code = 'ES';
