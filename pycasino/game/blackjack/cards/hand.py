from .card import Card
from pycasino.game.blackjack.exceptions import SplitHandError


class Hand:
    def __init__(self, hand: list[Card], hole_card: bool = False):
        self.hand = hand
        self.hole_card = hole_card

    def add_card(self, card: Card) -> None:
        if card.number == 11 and int(Hand(self.hand)) + card.number > 21:
            card.number = 1

        elif any([True for x in self.hand if x.number == 11]):
            if int(Hand(self.hand)) + card.number > 21:
                get_index_ace_card = next(
                    (
                        index for index, hand_card in enumerate(self.hand)
                        if hand_card.number == 11
                    )
                )

                self.hand[get_index_ace_card].number = 1

        self.hand.append(card)

    def split_hand(self) -> list['Hand']:
        card_one, card_two = self.hand[0], self.hand[1]

        if card_one.number == card_two.number and len(self.hand) == 2:
            return [
                Hand([card_one]),
                Hand([card_two])
            ]

        raise SplitHandError("Split hand is impossible")

    def __str__(self) -> str:
        if self.hole_card is True:
            return f"{self.hand[0]} ❓"

        return " ".join([str(card) for card in self.hand])

    def __int__(self) -> int:
        if self.hole_card is True:
            return self.hand[0].number

        return sum([card.number for card in self.hand])

