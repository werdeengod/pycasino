from random import shuffle
from .card import Card


class Deck:
    _SUITS = ('♥', '♦', '♣', '♠')

    def __init__(self, *, decks_count: int = 1):
        self._red_card_position = decks_count * 10
        self.cards = self.reshuffle_deck(decks_count)

    def reshuffle_deck(self, decks_count: int) -> list:
        cards = []

        for suit in self._SUITS:
            for _ in range(decks_count):
                for rank in range(2, 15):
                    number = rank

                    if 10 < rank < 14:
                        number = 10

                    elif rank == 14:
                        number = 11

                    card = Card(id=rank, suit=suit, number=number)
                    cards.append(card)

        shuffle(cards)
        return cards

    def deal(self) -> Card | None:
        if len(self.cards) > self._red_card_position:
            return self.cards.pop(0)

    def deal_hand(self) -> list:
        return [self.deal(), self.deal()]

    def __int__(self) -> int:
        return len(self.cards)

    def __str__(self) -> str:
        return [str(card) for card in self.cards]
