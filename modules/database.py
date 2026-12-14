import sqlite3

DB_NAME = "textruss.db"


def init_database():
    """Создание базы данных и таблицы анализов."""

    connection = sqlite3.connect(DB_NAME)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            words INTEGER,
            sentences INTEGER,
            score REAL,
            level TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_analysis(text, result):
    """Сохранение результатов анализа."""

    connection = sqlite3.connect(DB_NAME)

    connection.execute("""
        INSERT INTO analyses
        (text, words, sentences, score, level)
        VALUES (?, ?, ?, ?, ?)
    """, (
        text,
        result["words"],
        result["sentences"],
        result["score"],
        result["level"]
    ))

    connection.commit()
    connection.close()


def get_history():
    """Получение истории анализов."""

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
    conn = sqlite3.connect("textruss.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM analyses")
    conn.commit()
    conn.close()
