SELECT
    count(
        CASE
            WHEN status = 'failed' THEN id
            ELSE NULL
        END
    ) AS failed_payments
FROM payments;
