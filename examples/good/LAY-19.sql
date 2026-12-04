SELECT
    endpoint,
    CASE WHEN is_cached IS true THEN 'Cached' END AS cache_label
FROM requests;
