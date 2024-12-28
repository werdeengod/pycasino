from dataclasses import dataclass


@dataclass
class Symbol:
    uid: int
    emoji: str
    chance: int
    multiplier_bet: int | None = None

    def __str__(self):
        return self.emoji
