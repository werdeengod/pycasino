from typing import Optional
from random import randint

from pycasino.hash import Hash, Storage

from pycasino.game.abc import AbstractGame
from pycasino.game.result_game import ResultGame, TypeResultEnum

from .exceptions import NvutiPercentError, NvutiInitializeError
from .type_number import TypeNumberEnum


class Nvuti(AbstractGame):
    def __init__(
            self,
            random_number: int,
            hash_game: str,
            percent_win: Optional[int],
            type_number: Optional['TypeNumberEnum']
    ):
        super().__init__(hash_game=hash_game)

        self.random_number = random_number
        self.percent_win = self._check_percent_win(percent_win)
        self.type_number = type_number

    @staticmethod
    def _check_percent_win(percent_win: Optional[int]):
        if percent_win and (percent_win < 1 or percent_win > 90):
            raise NvutiPercentError("1 < Percent win <= 90")

        return percent_win

    @classmethod
    def create_game(
            cls,
            percent_win: Optional[int] = None,
            type_number: Optional['TypeNumberEnum'] = None
    ) -> 'Storage[Nvuti]':
        random_number = randint(0, 999_999)

        data = [str(random_number)]
        hash_game = Hash.create_hash(data=data)

        nvuti_game = cls(
            random_number=random_number,
            hash_game=str(hash_game),
            percent_win=percent_win,
            type_number=type_number
        )

        hash_game.storage.load_game(nvuti_game)
        return hash_game.storage

    def update_game_data(
            self,
            *,
            type_number: Optional['TypeNumberEnum'] = None,
            percent_win: Optional[int] = None
    ) -> None:
        self.type_number = type_number
        self.percent_win = percent_win

    def start_game(self, bet: int) -> 'ResultGame':
        if not self.type_number or not self.percent_win:
            raise NvutiInitializeError

        self.bet = bet
        return self._get_result_game()

    def _get_result_game(self) -> 'ResultGame':
        # Делаем сгенерированный хеш неактивным
        self._hash.storage.end_game()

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






