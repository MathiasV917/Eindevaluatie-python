import sqlite3
from data_layer.database import get_connection
from domain.game import Game


def get_all_games() -> list[Game]:
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, name, genre, current_rank FROM games ORDER BY name")
            return [Game(*row) for row in cursor.fetchall()]
    except sqlite3.Error as e:
        print(f"Error fetching games: {e}")
        return []


def add_game(game: Game) -> None:
    try:
        with get_connection() as conn:
            conn.execute(
                "INSERT INTO games (name, genre, current_rank) VALUES (?, ?, ?)",
                (game.name, game.genre, game.current_rank),
            )
            conn.commit()
    except sqlite3.Error as e:
        print(f"Error adding game: {e}")


def update_rank(game_id: int, new_rank: str) -> bool:
    try:
        with get_connection() as conn:
            cursor = conn.execute(
                "UPDATE games SET current_rank = ? WHERE id = ?",
                (new_rank, game_id),
            )
            conn.commit()
            return cursor.rowcount > 0
    except sqlite3.Error as e:
        print(f"Error updating rank: {e}")
        return False


def delete_game(game_id: int) -> bool:
    try:
        with get_connection() as conn:
            conn.execute("DELETE FROM matches WHERE game_id = ?", (game_id,))
            cursor = conn.execute("DELETE FROM games WHERE id = ?", (game_id,))
            conn.commit()
            return cursor.rowcount > 0
    except sqlite3.Error as e:
        print(f"Error deleting game: {e}")
        return False
