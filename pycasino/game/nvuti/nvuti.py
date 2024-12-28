from typing import Any

from pycasino.hash import HashGame
from pycasino.abstract import AbstractGame


class NvutiGame(AbstractGame):
    def __init__(self, number: int, percent: int):
        super().__init__()

    def __iter__(self) -> list:
        pass

    @classmethod
    def create_game(cls) -> 'HashGame':
        pass

    def start_game(self, bet: int) -> str:
        pass
