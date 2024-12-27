from dataclasses import dataclass


@dataclass
class Fruit:
    emoji: str
    chance: int

    def __str__(self):
        return self.emoji
