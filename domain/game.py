from dataclasses import dataclass

@dataclass
class Game:
    id: int | None
    naam: str
    genre: str
    huidige_rank: str

    def __str__(self) -> str:
        return f"[{self.id}] {self.naam} ({self.genre}) - Rank: {self.huidige_rank}"
