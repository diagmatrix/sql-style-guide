SELECT
    name,         /* the product name */
    price         /* the product price */
FROM products     /* from the products table */
WHERE
    is_available IS true; /* only available products */

SELECT
    name,
    price,
    price / 1.21 AS net_price
FROM products
WHERE
    country_code = 'ES';
