from random import randint

from pycasino.hash import HashGame
from pycasino.game.abc import AbstractGame

from pycasino.game.result_game import ResultGame, TypeResultEnum
from pycasino.game.nvuti.exceptions import NvutiPercentError
from .type_number import TypeNumberEnum


class Nvuti(AbstractGame):
    def __init__(self, random_number: int, game_hash: str):
        super().__init__()

        self.random_number = random_number
        self._game_hash = game_hash

        self.percent_win = 0
        self.type_number = None

    @classmethod
    def create_game(cls) -> 'HashGame':
        random_number = randint(0, 999_999)

        list_game = [str(random_number)]
        hash_game = HashGame.create_hash(list_game=list_game)

        nvuti_game = cls(
            random_number=random_number,
            game_hash=hash_game.game_hash
        )

        hash_game.load_game(nvuti_game)
        return hash_game

    def start_game(self, bet: int, percent_win: int, type_number: TypeNumberEnum) -> 'ResultGame':
        if percent_win < 1 or percent_win > 90:
            raise NvutiPercentError("1 < Percent win <= 90")

        self.bet = bet
        self.percent_win = percent_win
        self.type_number = type_number

        return self._get_result_game()

    def _get_result_game(self) -> 'ResultGame':
        # Делаем сгенерированный хеш неактивным, чтобы игру можно было проверить после завершения
        HashGame.find_hash(self._game_hash).end_game()

        multiplier_bet = round(100 / self.percent_win, 2)

        if self.type_number.value == 1:
            coordinates = [0, self.percent_win * 10_000]
        else:
            coordinates = [
                (999_999 - self.percent_win * 10_000),
                999_999
            ]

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






