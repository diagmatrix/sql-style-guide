WITH track_counts AS (
    SELECT
        artist_id,
        count(*) AS total_tracks
    FROM tracks
    GROUP BY artist_id
)

SELECT
    artists.full_name,
    track_counts.total_tracks
FROM artists
INNER JOIN track_counts
    ON artists.id = track_counts.artist_id;
