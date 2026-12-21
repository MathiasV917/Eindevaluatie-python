from dataclasses import dataclass

@dataclass
class Match:
    id: int | None
    game_id: int
    datum: str
    resultaat: str
    score: str
    notitie: str = ""

    def __str__(self) -> str:
        return f"{self.datum} | {self.resultaat:<4} | Score: {self.score:<8} | {self.notitie}"
