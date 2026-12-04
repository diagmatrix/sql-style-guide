SELECT
    team_name,
    count(*)   AS total_matches,
    avg(goals) AS average_goals
FROM matches
GROUP BY team_name;
