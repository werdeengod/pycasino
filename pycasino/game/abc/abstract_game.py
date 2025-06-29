from typing import TYPE_CHECKING, Any, Union
from abc import ABC, abstractmethod

from pycasino.hash import Hash

if TYPE_CHECKING:
    from pycasino.game.result_game import ResultGame


class AbstractGame(ABC):
    def __init__(self, hash_game: str):
        self.hash_game = hash_game
        self._hash = Hash(hash_game)
        self.bet = 0

    @classmethod
    @abstractmethod
    def create_game(cls, **kwargs: Any) -> 'Hash':
        pass

    @abstractmethod
    def start_game(self, **kwargs: Any) -> Union['ResultGame', list['ResultGame']]:
        pass

    @abstractmethod
    def _get_result_game(self, **kwargs: Any) -> Union['ResultGame', list['ResultGame']]:
        pass
