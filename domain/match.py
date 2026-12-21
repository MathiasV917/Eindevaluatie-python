from dataclasses import dataclass

@dataclass
class Match:
    id: int | None
    game_id: int
    date: str
    result: str
    score: str
    note: str = ""

    def __str__(self) -> str:
        return f"{self.date} | {self.result:<4} | Score: {self.score:<8} | {self.note}"
