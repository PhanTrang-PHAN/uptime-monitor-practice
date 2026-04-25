from fastapi import FastAPI
from datetime import datetime
from fastapi import Query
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
def get_history(url_id: int, 
                from_time: str = Query(None), 
                to_time: str = Query(None)):
    conn = get_conn()
    cur = conn.cursor()

    query = """
        SELECT r.status, r.checked_at
        FROM results r
        WHERE r.url_id = %s
    """
    params = [url_id]

    if from_time:
        query += " AND r.checked_at >= %s"
        params.append(datetime.fromisoformat(from_time))
    if to_time:
        query += " AND r.checked_at <= %s"
        params.append(datetime.fromisoformat(to_time))

    query += " ORDER BY r.checked_at DESC"

    cur.execute(query, tuple(params))
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return {"history": rows}

#  thu hanh 3
@app.get("/summary")
def get_summary():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT u.url,
               SUM(CASE WHEN r.status = 'up' THEN 1 ELSE 0 END) AS up_count,
               SUM(CASE WHEN r.status = 'down' THEN 1 ELSE 0 END) AS down_count,
               COUNT(*) AS total_checks,
               ROUND(100.0 * SUM(CASE WHEN r.status = 'up' THEN 1 ELSE 0 END) / COUNT(*), 2) AS uptime_percent
        FROM urls u
        JOIN results r ON u.id = r.url_id
        GROUP BY u.url
    """)
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return {"summary": rows}

@app.get("/list")
def list_urls():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, url FROM urls")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return {"urls": rows}

@app.delete("/delete")
def delete_url(url_id: int):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM results WHERE url_id = %s", (url_id,))
    cur.execute("DELETE FROM urls WHERE id = %s", (url_id,))
    conn.commit()
    cur.close()
    conn.close()
    return {"status": "deleted", "url_id": url_id}