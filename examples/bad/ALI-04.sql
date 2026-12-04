SELECT
    team_name,
    count(*)   AS total,
    avg(goals) AS goals_1
FROM matches
GROUP BY team_name;
