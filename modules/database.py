import sqlite3
from datetime import datetime

DB_NAME = "textruss.db"


def init_database():
    connection = sqlite3.connect(DB_NAME)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            words INTEGER NOT NULL,
            sentences INTEGER NOT NULL,
            score REAL NOT NULL,
            level TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    connection.commit()
    connection.close()


def save_analysis(text, result):
    connection = sqlite3.connect(DB_NAME)
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    connection.execute(
        """
        INSERT INTO analyses (text, words, sentences, score, level, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            text,
            result["words"],
            result["sentences"],
            result["score"],
            result["level"],
            created_at
        )
    )
    connection.commit()
    connection.close()


def get_history():
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.execute("""
        SELECT id, text, words, sentences,
               score, level, created_at
        FROM analyses
        ORDER BY id DESC
    """)
    history = cursor.fetchall()
    connection.close()
    return history


def clear_history():
    connection = sqlite3.connect(DB_NAME)
    connection.execute("DELETE FROM analyses")
    connection.commit()
    connection.close()
