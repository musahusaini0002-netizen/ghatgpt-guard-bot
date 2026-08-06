
import sqlite3
from datetime import datetime

DB_NAME = "bot.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def setup_database():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        user_id INTEGER PRIMARY KEY,
        username TEXT,
        first_name TEXT,
        join_date TEXT,
        ads_today INTEGER DEFAULT 0,
        total_ads INTEGER DEFAULT 0,
        verified INTEGER DEFAULT 0,
        is_admin INTEGER DEFAULT 0
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS settings(
        id INTEGER PRIMARY KEY,
        daily_limit INTEGER DEFAULT 2
    )
    """)

    cur.execute("INSERT OR IGNORE INTO settings(id,daily_limit) VALUES(1,2)")

    conn.commit()
    conn.close()


def add_user(user_id, username, first_name):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    INSERT OR IGNORE INTO users
    (user_id,username,first_name,join_date)
    VALUES(?,?,?,?)
    """, (
        user_id,
        username,
        first_name,
        datetime.utcnow().isoformat()
    ))

    conn.commit()
    conn.close()


def get_user(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM users WHERE user_id=?",
        (user_id,)
    )

    user = cur.fetchone()

    conn.close()

    return user


def increase_ads(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    UPDATE users
    SET
    ads_today=ads_today+1,
    total_ads=total_ads+1
    WHERE user_id=?
    """, (user_id,))

    conn.commit()
    conn.close()


def reset_daily_ads():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "UPDATE users SET ads_today=0"
    )

    conn.commit()
    conn.close()
