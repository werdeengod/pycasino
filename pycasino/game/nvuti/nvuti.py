from random import randint

from pycasino.hash import HashGame
from pycasino.abstract import AbstractGame

from pycasino.game.result_game import ResultGame, TypeResultEnum
from pycasino.game.nvuti.exceptions import NvutiPercentError
from .type_number import TypeNumberEnum


class Nvuti(AbstractGame):
    def __init__(
            self,
            percent_win: int,
            type_number: TypeNumberEnum,
            random_number: int
    ):
        super().__init__()

        self.percent_win = percent_win
        self.type_number = type_number
        self.random_number = random_number
        self._game_hash = None

    def __iter__(self) -> list:
        number = [str(self.random_number)]
        return iter(number)

    @classmethod
    def create_game(cls, percent_win: int, type_number: TypeNumberEnum) -> 'HashGame':
        if percent_win < 1 or percent_win > 95:
            raise NvutiPercentError("1 < Percent win <= 95")

        random_number = randint(0, 999_999)

        nvuti_game = cls(
            percent_win=percent_win,
            type_number=type_number,
            random_number=random_number
        )

        hash_game = HashGame.create_hash(nvuti_game)
        nvuti_game._game_hash = hash_game.game_hash

        return hash_game

    def start_game(self, bet: int) -> 'ResultGame':
        HashGame.find_hash(self._game_hash).end_game()

        self.bet = bet
        multiplier_bet = round(100 / self.percent_win, 2)

        if self.type_number.value == 1:
            coordinates = (0, self.percent_win * 10_000)
        else:
            coordinates = ((999_999 - self.percent_win * 10_000), 999_999)

        low, high = coordinates
        if low <= self.random_number <= high:
            return ResultGame(
                type_result=TypeResultEnum.WIN,
                winning_bet=round(self.bet * multiplier_bet, 2)
            )

        return ResultGame(
            type_result=TypeResultEnum.LOSE,
            winning_bet=-self.bet
        )






