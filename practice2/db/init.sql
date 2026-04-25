CREATE TABLE urls (
    id SERIAL PRIMARY KEY,
    url TEXT NOT NULL
);

CREATE TABLE results (
    id SERIAL PRIMARY KEY,
    url_id INT REFERENCES urls(id),
    status TEXT,
    checked_at TIMESTAMP
);
