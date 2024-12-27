from abc import ABC

from pycasino.game.blackjack.cards import Deck
from .abstract_game import AbstractGame


class CardGame(AbstractGame, ABC):
    def __init__(self, deck: Deck):
        super().__init__()

        self.deck = deck

    def __iter__(self) -> list:
        cards = [str(card) for card in self.deck.cards]
        return iter(cards)
