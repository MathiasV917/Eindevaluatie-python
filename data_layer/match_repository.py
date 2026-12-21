import sqlite3
from data_layer.database import get_connection
from domain.match import Match


def add_match(match: Match) -> None:
    try:
        with get_connection() as conn:
            conn.execute(
                """
                INSERT INTO matches (game_id, date, result, score, note)
                VALUES (?, ?, ?, ?, ?)
                """,
                (match.game_id, match.date, match.result, match.score, match.note),
            )
            conn.commit()
    except sqlite3.Error as e:
        print(f"Error adding match: {e}")


def get_matches_by_game(game_id: int) -> list[Match]:
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT id, game_id, date, result, score, note
                FROM matches
                WHERE game_id = ?
                ORDER BY date DESC, id DESC
                """,
                (game_id,),
            )
            return [Match(*row) for row in cursor.fetchall()]
    except sqlite3.Error as e:
        print(f"Error fetching matches: {e}")
        return []


def get_report_data() -> list[tuple]:
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT m.date, g.name, g.current_rank, m.result, m.score, m.note
                FROM matches m
                JOIN games g ON m.game_id = g.id
                ORDER BY m.date DESC
            """)
            return cursor.fetchall()
    except sqlite3.Error as e:
        print(f"Error fetching report data: {e}")
        return []
