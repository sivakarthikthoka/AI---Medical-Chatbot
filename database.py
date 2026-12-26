
import sqlite3

DATABASE = "chat_history.db"


def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():

    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            sender TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_message(session_id, sender, message):

    conn = get_connection()

    conn.execute("""
        INSERT INTO chat_history
        (session_id, sender, message)
        VALUES (?, ?, ?)
    """, (session_id, sender, message))

    conn.commit()
    conn.close()


def get_history(session_id):

    conn = get_connection()

    records = conn.execute("""
        SELECT id, sender, message, created_at
        FROM chat_history
        WHERE session_id = ?
        ORDER BY id ASC
    """, (session_id,)).fetchall()

    conn.close()

    return [dict(row) for row in records]


def clear_history(session_id):

    conn = get_connection()

    conn.execute("""
        DELETE FROM chat_history
        WHERE session_id = ?
    """, (session_id,))

    conn.commit()
    conn.close()
