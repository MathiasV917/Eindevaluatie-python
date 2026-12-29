import csv
from datetime import date
from pathlib import Path
from settings import EXPORT_DIR
from data_layer import game_repository, match_repository
from domain.game import Game
from domain.match import Match


def get_all_games() -> list[Game]:
    return game_repository.get_all_games()


def register_game(name: str, genre: str, current_rank: str) -> None:
    game = Game(id=None, name=name, genre=genre, current_rank=current_rank)
    game_repository.add_game(game)


def change_rank(game_id: int, new_rank: str) -> bool:
    return game_repository.update_rank(game_id, new_rank)


def get_matches_by_game(game_id: int) -> list[Match]:
    return match_repository.get_matches_by_game(game_id)


def register_match(game_id: int, result: str, score: str, note: str) -> None:
    today = date.today().isoformat()
    match = Match(
        id=None,
        game_id=game_id,
        date=today,
        result=result,
        score=score,
        note=note,
    )
    match_repository.add_match(match)


def calculate_winrate(matches: list[Match]) -> float:
    if not matches:
        return 0.0
    wins = sum(1 for match in matches if match.result == "Win")
    return (wins / len(matches)) * 100


def export_matches_to_csv(filename: str = "matches_report.csv") -> str:
    rows = match_repository.get_report_data()
    Path(EXPORT_DIR).mkdir(parents=True, exist_ok=True)
    file_path = Path(EXPORT_DIR) / filename

    with open(file_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["Date", "Game", "Current Rank", "Result", "Score", "Note"])
        writer.writerows(rows)

    return str(file_path)

def remove_game(game_id: int) -> bool:
    return game_repository.delete_game(game_id)
