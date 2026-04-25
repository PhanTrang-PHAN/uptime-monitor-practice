from fastapi import FastAPI
import psycopg2
import os

app = FastAPI()

DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "uptime")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASS = os.getenv("DB_PASS", "postgres")

def get_conn():
    return psycopg2.connect(
        host=DB_HOST, dbname=DB_NAME, user=DB_USER, password=DB_PASS
    )

@app.post("/register")
def register_url(url: str):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO urls (url) VALUES (%s)", (url,))
    conn.commit()
    cur.close()
    conn.close()
    return {"status": "registered", "url": url}

@app.get("/metrics")
def metrics():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT u.url, r.status, r.checked_at
        FROM results r
        JOIN urls u ON r.url_id = u.id
        ORDER BY r.checked_at DESC
    """)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return {"results": rows}
@app.get("/status")
def get_latest_status():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT u.url, r.status, r.checked_at
        FROM urls u
        JOIN results r ON u.id = r.url_id
        WHERE r.checked_at = (
            SELECT MAX(checked_at)
            FROM results r2
            WHERE r2.url_id = u.id
        )
    """)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return {"latest_status": rows}
@app.get("/history")
def get_history(url_id: int):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT r.status, r.checked_at
        FROM results r
        WHERE r.url_id = %s
        ORDER BY r.checked_at DESC
    """, (url_id,))
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return {"history": rows}

