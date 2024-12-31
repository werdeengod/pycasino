from random import randint

from pycasino.hash import HashGame
from pycasino.game.abc import AbstractGame

from pycasino.game.result_game import ResultGame, TypeResultEnum
from pycasino.game.nvuti.exceptions import NvutiPercentError
from .type_number import TypeNumberEnum


class Nvuti(AbstractGame):
    def __init__(
            self,
            percent_win: int,
            type_number: TypeNumberEnum,
            random_number: int,
            game_hash: str
    ):
        super().__init__()

        self.percent_win = percent_win
        self.type_number = type_number
        self.random_number = random_number
        self._game_hash = game_hash

    @classmethod
    def create_game(cls, percent_win: int, type_number: TypeNumberEnum) -> 'HashGame':
        if percent_win < 1 or percent_win > 95:
            raise NvutiPercentError("1 < Percent win <= 95")

        random_number = randint(0, 999_999)

        list_game = [str(random_number)]
        hash_game = HashGame.create_hash(list_game=list_game)

        nvuti_game = cls(
            percent_win=percent_win,
            type_number=type_number,
            random_number=random_number,
            game_hash=hash_game.game_hash
        )

        hash_game.load_game(nvuti_game)
        return hash_game

    def start_game(self, bet: int) -> 'ResultGame':
        self.bet = bet
        multiplier_bet = round(100 / self.percent_win, 2)

        if self.type_number.value == 1:
            coordinates = [0, self.percent_win * 10_000]
        else:
            coordinates = [
                (999_999 - self.percent_win * 10_000),
                999_999
            ]

        return self._get_result_game(
            multiplier_bet=multiplier_bet,
            coordinates=coordinates
        )

    def _get_result_game(self, coordinates: list[int], multiplier_bet: int) -> 'ResultGame':
        # Делаем сгенерированный хеш неактивным, чтобы игру можно было проверить после завершения
        HashGame.find_hash(self._game_hash).end_game()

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






