from dataclasses import dataclass


@dataclass
class Card:
    rank: int
    suit: str
    number: int

    def __str__(self) -> str:
        converter = {
            11: 'J',
            12: 'Q',
            13: 'K',
            14: 'A'
        }

        get_card_name = converter.get(self.rank, self.rank)
        return f"{get_card_name}{self.suit}"
