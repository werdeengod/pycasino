from dataclasses import dataclass


@dataclass(frozen=True)
class Symbol:
    uid: int
    emoji: str
    chance: int
    multiplier_bet: int | None = None

    def __str__(self):
        return self.emoji

    def __hash__(self):
        return hash(str(self.uid))

    def __eq__(self, other):
        if isinstance(other, Symbol):
            return self.uid == other.uid

        return False
