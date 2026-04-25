import time
import requests
import psycopg2
import os

DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "uptime")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASS = os.getenv("DB_PASS", "postgres")

def get_conn():
    return psycopg2.connect(
        host=DB_HOST, dbname=DB_NAME, user=DB_USER, password=DB_PASS
    )

while True:
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, url FROM urls")
    urls = cur.fetchall()
    for uid, url in urls:
        try:
            r = requests.get(url, timeout=5)
            status = "up" if r.status_code == 200 else "down"
        except Exception:
            status = "down"
        cur.execute(
            "INSERT INTO results (url_id, status, checked_at) VALUES (%s, %s, NOW())",
            (uid, status),
        )
        conn.commit()
        print(f"Checked {url} → {status}")   # 👈 log ra console
    cur.close()
    conn.close()
    time.sleep(30)
