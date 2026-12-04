SELECT
    endpoint,
    CASE
        WHEN latency_ms >= 1000 THEN 'Slow'
        WHEN latency_ms >= 300 THEN 'Acceptable'
        ELSE 'Fast'
    END AS speed_label
FROM requests;
