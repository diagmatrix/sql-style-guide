SELECT
    agent_id,
    count(id) AS total_tickets
FROM tickets
GROUP BY agent_id
ORDER BY agent_id;
