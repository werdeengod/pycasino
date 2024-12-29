from typing import TYPE_CHECKING, Any
from abc import ABC, abstractmethod

if TYPE_CHECKING:
    from pycasino.hash import HashGame
    from pycasino.game.result_game import ResultGame


class AbstractGame(ABC):
    def __init__(self):
        self.bet = 0

    @abstractmethod
    def __iter__(self) -> list:
        pass

    @classmethod
    @abstractmethod
    def create_game(cls, **kwargs: Any) -> 'HashGame':
        pass

    @abstractmethod
    def start_game(self, bet: int) -> 'ResultGame':
        pass
