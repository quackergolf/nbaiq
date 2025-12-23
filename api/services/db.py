import sqlite3
import os

DB_PATH = os.getenv("NBA_DB_PATH", "data/db/nba_stats.db")

def get_connection():
    return sqlite3.connect(DB_PATH)

def fetch_all(query, params=()):
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(query, params)
        return cur.fetchall()
