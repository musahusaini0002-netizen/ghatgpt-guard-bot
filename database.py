import sqlite3

DB_NAME = "bot.db"

def connect():
    return sqlite3.connect(DB_NAME)

def setup_database():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY,
        username TEXT,
        join_date TEXT,
        ads_today INTEGER DEFAULT 0,
        total_ads INTEGER DEFAULT 0,
        verified INTEGER DEFAULT 0
    )
    """)

    conn.commit()
    conn.close()
