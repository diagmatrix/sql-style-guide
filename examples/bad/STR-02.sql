SELECT
    full_name,
    (
        SELECT
            count(*)
        FROM tracks
        WHERE
            tracks.artist_id = artists.id
    ) AS total_tracks
FROM artists;
