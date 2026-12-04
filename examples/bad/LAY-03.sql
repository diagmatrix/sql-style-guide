SELECT name, sku, price
FROM products
WHERE price > 100;

SELECT count(*) AS total_products
FROM products
WHERE price > 100;
