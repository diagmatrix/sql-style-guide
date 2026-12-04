WITH open_tickets AS (
    SELECT
        id,
        subject
    FROM tickets
    WHERE
        is_closed IS false
)

SELECT
    *
FROM open_tickets;
