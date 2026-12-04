
import sqlite3
from pathlib import Path

# データベースの保存場所
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "memory.db"


def init_db():
    """データベースを初期化する"""
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT NOT NULL
            )
        """)


def save_note(content):
    """記憶を保存する"""
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "INSERT INTO notes (content) VALUES (?)",
            (content,)
        )


def get_notes():
    """保存された記憶を取得する"""
    with sqlite3.connect(DB_PATH) as conn:
        return conn.execute(
            "SELECT id, content FROM notes ORDER BY id"
        ).fetchall()
