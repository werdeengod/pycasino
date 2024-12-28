from dataclasses import dataclass


@dataclass(frozen=True)
class Symbol:
    id: int
    emoji: str
    chance: int
    multiplier_bet: int | None = None
    bonus: bool = False

    def __str__(self) -> str:
        return self.emoji

    def __hash__(self) -> int:
        return hash(self.id)

    def __eq__(self, other) -> bool:
        if isinstance(other, Symbol):
            return self.id == other.id

        return False
