from pycasino.game.abc import AbstractGame
from pycasino.hash import HashGame

from pycasino.game.blackjack.cards import Deck, Hand
from pycasino.game.result_game import ResultGame, TypeResultEnum

from .exceptions import BlackjackError


class Blackjack(AbstractGame):
    _DECKS_COUNT = 5

    def __init__(
            self,
            *,
            deck: Deck,
            game_hash: str,
            dealer_emoji: str = '👨🏻',
            player_emoji: str = '👤',
            player_hand: Hand | list[Hand] | None = None,
            dealer_hand: Hand | None = None
    ):
        super().__init__()

        self.deck = deck
        self._game_hash = game_hash

        self.player_hand = player_hand
        self.dealer_hand = dealer_hand

        self._dealer_emoji = dealer_emoji
        self._player_emoji = player_emoji

        self.total_bet = 0

        # Отслеживание актуальной руки в split
        self._actual_hand_index = 0

        # Завершенные руки в split. Значение bool - является ли рука проверенной
        self._end_split_hands: list[list[Hand, bool]] = []

    def _check_fullness_hands(self) -> bool:
        if not self.player_hand and not self.dealer_hand:
            raise BlackjackError("Hands is not filled with cards. Use start_game() method")

    def _get_actual_hand(self) -> Hand:
        return self.player_hand[self._actual_hand_index] if isinstance(self.player_hand, list) else self.player_hand

    def _clear(self):
        self._actual_hand_index = 0
        self._end_split_hands = []

    @classmethod
    def create_game(
            cls,
            decks_count: int | None = None,
            dealer_emoji: str = '👨🏻',
            player_emoji: str = '👤'
    ) -> 'HashGame':
        decks_count = cls._DECKS_COUNT if not decks_count else decks_count
        deck = Deck(decks_count=decks_count)

        list_game = [str(card) for card in deck.cards]
        hash_game = HashGame.create_hash(list_game)

        blackjack = cls(
            deck=deck,
            game_hash=hash_game.game_hash,
            dealer_emoji=dealer_emoji,
            player_emoji=player_emoji
        )

        hash_game.load_game(game=blackjack)
        return hash_game

    def start_game(self, bet: int) -> ResultGame | bool | None:
        # Чистим временные переменные одной игры
        self._clear()

        self.bet = bet
        self.total_bet = bet

        player_cards = list(filter(lambda x: x, self.deck.deal_hand()))
        dealer_cards = list(filter(lambda x: x, self.deck.deal_hand()))

        if len(player_cards) <= 1 or len(dealer_cards) <= 1:
            # Делаем сгенерированный хеш неактивным, чтобы игру можно было проверить после завершения
            HashGame.find_hash(self._game_hash).end_game()
            return False

        self.player_hand = Hand(hand=player_cards, emoji=self._player_emoji)
        self.dealer_hand = Hand(
            hand=dealer_cards,
            hole_card=True,
            emoji=self._dealer_emoji
        )

        d_count = int(self.dealer_hand) + self.dealer_hand.hand[1].number
        p_count = int(self.player_hand)

        if p_count == 21 and d_count != 21:
            self.bet *= 1.5
            return self.stand()

        elif d_count == 21 and p_count == 21:
            return self.stand()

    def _get_result_game(self) -> list['ResultGame']:
        d_count = int(self.dealer_hand)

        def evaluate_result(p_count: int, winning_bet: int):
            if (d_count > 21 and p_count <= 21) or (d_count < p_count <= 21):
                return ResultGame(
                    type_result=TypeResultEnum.WIN,
                    winning_bet=winning_bet
                )
            elif (p_count < d_count <= 21) or (p_count > 21 and d_count <= 21):
                return ResultGame(
                    type_result=TypeResultEnum.LOSE,
                    winning_bet=-winning_bet
                )
            else:
                return ResultGame(
                    type_result=TypeResultEnum.DRAW,
                    winning_bet=0
                )

        if isinstance(self.player_hand, list):
            evaluate_results = []

            # Получаем список завершенных рук с картами
            end_hands_list = [hand[0] for hand in self._end_split_hands]

            for hand in self.player_hand:
                if hand in end_hands_list:
                    index = end_hands_list.index(hand)

                    # Если у руки нет результата
                    if self._end_split_hands[index][1] is False:
                        bet = self.total_bet - self.bet
                        bet = bet * 1.5 if len(hand.hand) == 2 else bet

                        self._end_split_hands[index][1] = True
                        evaluate_results.append(evaluate_result(int(hand), bet))

            return evaluate_results
        else:
            return [evaluate_result(int(self.player_hand), self.total_bet)]

    def stand(self) -> list['ResultGame'] | None:
        # Проверяем полноту рук игрока и дилера
        self._check_fullness_hands()

        def fill_dealer_hand():
            self.dealer_hand.hole_card = False

            while int(self.dealer_hand) < 17:
                deal_card = self.deck.deal()
                self.dealer_hand.add_card(deal_card)

        # Если у игрока несколько рук (например, после split)
        if isinstance(self.player_hand, list):
            self._end_split_hands.append([self.player_hand[self._actual_hand_index], False])

            # Если законченные руки не совпадают с играющими, то продолжить игру
            if len(self.player_hand) != len(self._end_split_hands):

                # Если вторая рука с блэкджеком, то переходим на первую
                if self._actual_hand_index == 1:
                    self._actual_hand_index = 0

                else:
                    # Стандартная итерация рук
                    self._actual_hand_index += 1

                return

            fill_dealer_hand()

        # Если у игрока одна рука и сумма меньше или равно 21
        elif int(self.player_hand) <= 21:
            fill_dealer_hand()

        return self._get_result_game()

    def double(self) -> list['ResultGame'] | None:
        # Проверяем полноту рук игрока и дилера
        self._check_fullness_hands()

        player_hand = self._get_actual_hand()
        if len(player_hand.hand) != 2:
            raise BlackjackError("Method double() can only be used when the player has not hit() any cards")

        self.total_bet += self.bet

        deal_card = self.deck.deal()
        player_hand.add_card(deal_card)

        return self.stand()

    def split(self) -> list['ResultGame'] | None:
        # Проверяем полноту рук игрока и дилера
        self._check_fullness_hands()

        self.total_bet += self.bet

        # Делим руку на 2 части, создав в переменной список
        self.player_hand = self.player_hand.split_hand()
        result_hand = None

        for index, hand in enumerate(self.player_hand):
            deal_card = self.deck.deal()
            hand.add_card(deal_card)

            # Если у определенной руки выпадает блэкджек
            if int(hand) == 21:
                self._actual_hand_index = (len(self.player_hand) - 1) - index

                # Если у дилера может быть блэкджек, то результат игры еще не определен
                if int(self.dealer_hand) == 10 or int(self.dealer_hand) == 11:
                    return self.stand()

                self._end_split_hands.append([hand, False])
                result_hand = self._get_result_game()

        return result_hand

    def hit(self) -> list['ResultGame'] | None:
        # Проверяем полноту рук игрока и дилера
        self._check_fullness_hands()

        deal_card = self.deck.deal()

        player_hand = self._get_actual_hand()
        player_hand.add_card(deal_card)

        if int(player_hand) > 21:
            return self.stand()

        elif int(player_hand) == 21:
            return self.stand()
