-- Brute force: 10+ failures on one account from one IP within an hour
\copy (SELECT username, ip_address, date_trunc('hour', login_time) AS hour, COUNT(*) AS failures FROM logins WHERE status='failed' GROUP BY 1,2,3 HAVING COUNT(*) >= 10 ORDER BY failures DESC) TO 'outputs/brute_force.csv' CSV HEADER

-- Password spraying: one IP failing on 10+ different accounts in a day
\copy (SELECT ip_address, login_time::date AS day, COUNT(DISTINCT username) AS accounts_tried FROM logins WHERE status='failed' GROUP BY 1,2 HAVING COUNT(DISTINCT username) >= 10 ORDER BY accounts_tried DESC) TO 'outputs/password_spraying.csv' CSV HEADER

-- Successful night logins (00:00-05:00) from an IP the user never used in the daytime
\copy (SELECT l.username, l.ip_address, COUNT(*) AS night_logins, MIN(l.login_time) AS first_seen, MAX(l.login_time) AS last_seen FROM logins l WHERE l.status='success' AND EXTRACT(HOUR FROM l.login_time) < 5 AND NOT EXISTS (SELECT 1 FROM logins d WHERE d.username=l.username AND d.ip_address=l.ip_address AND EXTRACT(HOUR FROM d.login_time) BETWEEN 8 AND 19) GROUP BY 1,2 ORDER BY night_logins DESC) TO 'outputs/unusual_night_logins.csv' CSV HEADER
