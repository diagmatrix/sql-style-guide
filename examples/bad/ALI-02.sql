SELECT
    team_name,
    count(*),
    avg(goals)
FROM matches
GROUP BY team_name;
