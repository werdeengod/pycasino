from dataclasses import dataclass


@dataclass
class Symbol:
    emoji: str
    chance: int

    def __str__(self):
        return self.emoji
