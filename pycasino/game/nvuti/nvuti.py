from typing import Optional, Type
from random import randint
from enum import IntEnum

from pycasino.hash import HashGeneratorABC, HashMD5Generator
from pycasino.state import StateStore
from pycasino.game.abc import AbstractGame
from pycasino.game.types import ResultGame, TypeResultEnum

from .exceptions import NvutiPercentError, NvutiInitializeError


class NvutiTypeNumberEnum(IntEnum):
    LOW = 1
    HIGH = 2


class Nvuti(AbstractGame):
    def __init__(
            self,
            random_number: int,
            hash_string: str,
            percent_win: Optional[int],
            type_number: Optional['NvutiTypeNumberEnum']
    ):
        super().__init__(hash_string=hash_string)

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
            type_number: Optional['NvutiTypeNumberEnum'] = None,
            hash_generator: Optional[Type['HashGeneratorABC']] = None
    ) -> 'Nvuti':
        if not hash_generator:
            hash_generator = HashMD5Generator

        random_number = randint(0, 999_999)

        hash_response = hash_generator([str(random_number)]).create()
        StateStore.create(hash_response)

        return cls(
            random_number=random_number,
            hash_string=hash_response.hash_string,
            percent_win=percent_win,
            type_number=type_number
        )

    def update_game_data(
            self,
            *,
            type_number: Optional['NvutiTypeNumberEnum'] = None,
            percent_win: Optional[int] = None
    ) -> None:
        self.type_number = type_number
        self.percent_win = percent_win

    def start_game(self, bet: int) -> 'ResultGame':
        if not self.type_number or not self.percent_win:
            raise NvutiInitializeError

        self.bet = bet
        return self._get_result_game()

    @property
    def coordinates(self) -> list[int, int]:
        if self.type_number.value == 1:
            coordinates = [0, self.percent_win * 10_000]
        else:
            coordinates = [
                (999_999 - self.percent_win * 10_000),
                999_999
            ]

        return coordinates

    def _get_result_game(self) -> 'ResultGame':
        # Делаем сгенерированный хеш неактивным
        self.state.end_game()

        multiplier_bet = round(100 / self.percent_win, 2)

        low, high = self.coordinates
        if low <= self.random_number <= high:
            return ResultGame(
                type_result=TypeResultEnum.WIN,
                winning_bet=round(self.bet * multiplier_bet, 2)
            )

        return ResultGame(
            type_result=TypeResultEnum.LOSE,
            winning_bet=-self.bet
        )






