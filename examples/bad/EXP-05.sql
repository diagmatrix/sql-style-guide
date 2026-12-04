SELECT
    *
FROM products
WHERE
    (is_available IS true)
    AND (price > 20)
    AND (category_id IN (3, 7));
