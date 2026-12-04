SELECT
    name,
    sku,
    price
FROM products
WHERE
    price > 100
ORDER BY price, name;
