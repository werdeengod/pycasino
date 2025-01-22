from typing import TYPE_CHECKING, Any, Union
from abc import ABC, abstractmethod

if TYPE_CHECKING:
    from pycasino.hash import HashGame
    from pycasino.game.result_game import ResultGame


class AbstractGame(ABC):
    def __init__(self):
        self.bet = 0

    @classmethod
    @abstractmethod
    def create_game(cls, **kwargs: Any) -> 'HashGame':
        pass

    @abstractmethod
    def start_game(self, **kwargs: Any) -> Union['ResultGame', list['ResultGame']]:
        pass

    @abstractmethod
    def _get_result_game(self, **kwargs: Any) -> Union['ResultGame', list['ResultGame']]:
        pass
