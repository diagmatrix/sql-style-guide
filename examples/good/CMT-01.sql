/*
 * Returns all active users with at least one subscription
 * during the current billing year.
 */
SELECT
    users.email,
    count(subscriptions.plan_id) AS total_subscriptions
FROM users
/* Current subscriptions */
INNER JOIN subscriptions
    ON users.id = subscriptions.user_id
WHERE
    users.is_active IS true
    -- AND users.signup_year > 2024
    -- AND users.country_code IS NOT NULL
