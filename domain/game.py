from dataclasses import dataclass

@dataclass
class Game:
    id: int | None
    name: str
    genre: str
    current_rank: str

    def __str__(self) -> str:
        return f"[{self.id}] {self.name} ({self.genre}) - Rank: {self.current_rank}"
