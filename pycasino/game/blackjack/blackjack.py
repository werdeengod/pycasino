from pycasino.abstract import CardGame
from pycasino.hash import HashGame

from pycasino.game.blackjack.cards import Deck, Hand
from pycasino.game.result_game import ResultGame, TypeResultEnum

from .exceptions import GameError


class Blackjack(CardGame):
    _DECKS_COUNT = 5

    def __init__(
            self,
            *,
            deck: Deck,
            player_hand: Hand | list[Hand] | None = None,
            dealer_hand: Hand | None = None
    ):
        super().__init__(cards=deck.cards)

        self.deck = deck
        self.player_hand = player_hand
        self.dealer_hand = dealer_hand
        self._game_hash = None

        self._actual_hand_index = 0

    def _check_fullness_hands(self) -> bool:
        if not self.player_hand and not self.dealer_hand:
            raise GameError("Hands is not filled with cards. Use start_game() method")

    def _get_actual_hand(self) -> Hand:
        return self.player_hand[self._actual_hand_index] if isinstance(self.player_hand, list) else self.player_hand

    @classmethod
    def create_game(cls, decks_count: int | None = None) -> 'HashGame':
        decks_count = cls._DECKS_COUNT if not decks_count else decks_count
        deck = Deck(decks_count=decks_count)
        blackjack = cls(deck=deck)

        hash_game = HashGame.create_hash(blackjack)
        blackjack._game_hash = hash_game.game_hash

        return hash_game

    def start_game(self, bet: int) -> ResultGame | bool | None:
        self.bet = bet

        player_cards = list(filter(lambda x: x, self.deck.deal_hand()))
        dealer_cards = list(filter(lambda x: x, self.deck.deal_hand()))

        if len(player_cards) <= 1 or len(dealer_cards) <= 1:
            HashGame.find_hash(self._game_hash).end_game()
            return False

        self.player_hand = Hand(hand=player_cards)
        self.dealer_hand = Hand(
            hand=dealer_cards,
            hole_card=True
        )

        d_count = int(self.dealer_hand)
        p_count = int(self.player_hand)

        if p_count == 21 and d_count != 21:
            self.bet *= 1.5
            return self._get_result_game()

        elif d_count == 21 and p_count == 21:
            return self._get_result_game()

    def _get_result_game(self) -> list['ResultGame']:
        d_count = int(self.dealer_hand)

        def evaluate_result(p_count: int):
            if (d_count > 21 and p_count <= 21) or (d_count < p_count <= 21):
                return ResultGame(
                    type_result=TypeResultEnum.WIN,
                    winning_bet=self.bet
                )
            elif (p_count < d_count <= 21) or (p_count > 21 and d_count <= 21):
                return ResultGame(
                    type_result=TypeResultEnum.LOSE,
                    winning_bet=-self.bet
                )
            else:
                return ResultGame(
                    type_result=TypeResultEnum.DRAW,
                    winning_bet=0
                )

        if isinstance(self.player_hand, list):
            return [evaluate_result(int(hand)) for hand in self.player_hand]
        else:
            return [evaluate_result(int(self.player_hand))]

    def stand(self) -> list['ResultGame'] | None:
        self._check_fullness_hands()

        if isinstance(self.player_hand, list) and len(self.player_hand) - 1 != self._actual_hand_index:
            self._actual_hand_index += 1
            return

        if int(self._get_actual_hand()) < 21:
            self.dealer_hand.hole_card = False

            while int(self.dealer_hand) < 17:
                deal_card = self.deck.deal()
                self.dealer_hand.add_card(deal_card)

        return self._get_result_game()

    def double(self) -> list['ResultGame'] | None:
        self._check_fullness_hands()

        player_hand = self._get_actual_hand()
        if len(player_hand.hand) != 2:
            raise GameError("Method double() can only be used when the player has not hit() any cards")

        self.bet *= 2

        deal_card = self.deck.deal()
        player_hand.add_card(deal_card)

        return self.stand()

    def split(self) -> list['ResultGame'] | None:
        self._check_fullness_hands()

        self.player_hand = self.player_hand.split_hand()
        result_hand = []

        for hand in self.player_hand:
            deal_card = self.deck.deal()
            hand.add_card(deal_card)

            if int(hand) > 21:
                result_hand.append(self.stand())

            elif int(hand) == 21:
                result_hand.append(self.stand())

        if result_hand:
            return result_hand

    def hit(self) -> list['ResultGame'] | None:
        self._check_fullness_hands()

        deal_card = self.deck.deal()

        player_hand = self._get_actual_hand()
        player_hand.add_card(deal_card)

        if int(player_hand) > 21:
            return self.stand()

        elif int(player_hand) == 21:
            return self.stand()
