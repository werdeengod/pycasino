from abc import ABC

from .abstract_game import AbstractGame


class CardGame(AbstractGame, ABC):
    def __init__(self, cards: list):
        super().__init__()

        self._cards = cards

    def __iter__(self) -> list:
        cards = [str(card) for card in self._cards]
        return iter(cards)
