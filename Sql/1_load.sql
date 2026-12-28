DROP TABLE IF EXISTS logins;
CREATE TABLE logins (
    login_time TIMESTAMP NOT NULL,
    username   TEXT NOT NULL,
    ip_address INET NOT NULL,
    city       TEXT NOT NULL,
    status     TEXT NOT NULL CHECK (status IN ('success','failed'))
);
\copy logins FROM 'data/logins_clean.csv' WITH (FORMAT csv, HEADER true)
