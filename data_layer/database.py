import sqlite3
from pathlib import Path
from settings import DB_PATH


def get_connection() -> sqlite3.Connection:
    Path(DB_PATH).parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def init_db() -> None:
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS games (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL UNIQUE,
                    genre TEXT NOT NULL,
                    current_rank TEXT NOT NULL
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS matches (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    game_id INTEGER NOT NULL,
                    date TEXT NOT NULL,
                    result TEXT NOT NULL CHECK(result IN ('Win', 'Loss', 'Draw')),
                    score TEXT NOT NULL,
                    note TEXT,
                    FOREIGN KEY (game_id) REFERENCES games(id)
                )
            """)
            conn.commit()
    except sqlite3.Error as e:
        print(f"Database error: {e}")